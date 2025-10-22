from alignerr_mcp import tool, prompt
from ..adapter import run_task

@tool
@prompt("Verify compliance for all staff and patient visits.")
def verify_compliance():
    return run_task("verify_compliance", {})
