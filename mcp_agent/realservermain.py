import os
import yaml
import logging
import json
import requests
from mcp.server.fastmcp import FastMCP

# ----------------------------
# Logging setup
# ----------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("healthcare-mcp")

# ----------------------------
# Load Healthcare Domain
# ----------------------------
domain_path = "domains/healthcare"
if not os.path.exists(domain_path):
    logger.error(f"Domain not found at {domain_path}")
    exit(1)

# Initialize FastMCP agent
agent = FastMCP("Healthcare Agent")
agent.tools = {}  # manual registry for callable tools

# ----------------------------
# Helper: Create a tool calling the backend server
# ----------------------------
def make_tool(name, desc):
    @agent.tool(name=name, description=desc)
    def func(**kwargs):
        logger.info(f"Running tool: {name} with input: {kwargs}")

        # Map tool names to backend endpoints
        url_map = {
            "assign_staff_to_request": "http://localhost:8000/assign_staff",
            "start_shift": "http://localhost:8000/start_shift",
            "end_shift": "http://localhost:8000/end_shift",
            "manage_timesheet": "http://localhost:8000/manage_timesheet",
            "process_payroll": "http://localhost:8000/process_payroll",
            "verify_compliance": "http://localhost:8000/verify_compliance",
            "today_visits": "http://localhost:8000/today_visits",
            "complete_visit": "http://localhost:8000/complete_visit",
        }

        if name not in url_map:
            raise Exception(f"No server URL mapped for tool '{name}'")

        try:
            response = requests.post(url_map[name], json=kwargs, timeout=5)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Server call failed for {name}: {e}")
            return {"status": "error", "error": str(e)}

    return func

# ----------------------------
# Register all tools from domain
# ----------------------------
for tool_file in os.listdir(domain_path):
    if tool_file.endswith(".yaml") or tool_file.endswith(".yml"):
        tool_path = os.path.join(domain_path, tool_file)
        with open(tool_path, "r") as f:
            spec = yaml.safe_load(f)
            tool_name = spec["name"]
            description = spec.get("description", "No description")

            tool_func = make_tool(tool_name, description)
            agent.tools[tool_name] = tool_func

# ----------------------------
# Discover all benchmark YAMLs
# ----------------------------
benchmark_dir = "benchmarks/healthcare"
if not os.path.exists(benchmark_dir):
    logger.error(f"Benchmark folder not found at {benchmark_dir}")
    exit(1)

benchmarks = [
    os.path.join(benchmark_dir, f)
    for f in os.listdir(benchmark_dir)
    if f.endswith(".yaml") or f.endswith(".yml")
]

if not benchmarks:
    logger.error("No benchmark files found in 'benchmarks/healthcare/' folder!")
    exit(1)

# ----------------------------
# Run Benchmarks
# ----------------------------
summary_report = []

for benchmark_file in benchmarks:
    logger.info(f"\n=== Running benchmark: {benchmark_file} ===")

    with open(benchmark_file, "r") as f:
        benchmark_yaml = list(yaml.safe_load_all(f))

    agent_config = benchmark_yaml[1]["spec"]
    benchmark_spec = benchmark_yaml[2]["spec"]

    benchmark_results = {"benchmark": os.path.basename(benchmark_file), "tasks": []}

    for task in benchmark_spec["tasks"]:
        task_name = task["name"]
        task_input = task.get("input", {})
        expected_output = task.get("expected_output", {})

        logger.info(f"Running task: {task_name} | input: {task_input}")

        try:
            if task_name not in agent.tools:
                raise Exception(f"Tool '{task_name}' not found in domain")

            # Execute the tool
            result = agent.tools[task_name](**task_input)

            # Optional: normalize result to match benchmark expected_output
            # Example: server might return {"completed": True} but benchmark expects {"status": "visit_completed"}
            if task_name == "complete_visit" and "completed" in result:
                result = {"status": "visit_completed"} if result["completed"] else {"status": "failed"}

            # Compare result with expected output
            success = all(result.get(k) == v for k, v in expected_output.items())
            status = "✅ SUCCESS" if success else "❌ FAIL"

            logger.info(f"Result: {result} | Expected: {expected_output} | Status: {status}\n")

            benchmark_results["tasks"].append({
                "task": task_name,
                "input": task_input,
                "expected": expected_output,
                "result": result,
                "status": status
            })

        except Exception as e:
            logger.error(f"Task {task_name} failed with error: {e}\n")
            benchmark_results["tasks"].append({
                "task": task_name,
                "input": task_input,
                "expected": expected_output,
                "result": str(e),
                "status": "❌ ERROR"
            })

    summary_report.append(benchmark_results)

# ----------------------------
# Print Summary Report
# ----------------------------
logger.info("\n=== Benchmark Summary ===\n")
for benchmark in summary_report:
    logger.info(f"Benchmark: {benchmark['benchmark']}")
    for t in benchmark["tasks"]:
        logger.info(f"  {t['task']}: {t['status']}")
    logger.info("")

# ----------------------------
# Save Summary to JSON
# ----------------------------
with open("mcp_benchmark_summary.json", "w") as f:
    json.dump(summary_report, f, indent=2)

logger.info("All benchmarks completed. Summary saved to 'mcp_benchmark_summary.json'")
