from alignerr_mcp import tool, prompt, resources
from ..adapter import run_task

staff_data = resources.load("staff_data.json")  # example resource

@tool
@prompt("Assign the most suitable staff to the patient request with ID {request_id}.")
def assign_staff_to_request(request_id: int):
    available_staff = staff_data.get("available_staff", [])
    if not available_staff:
        return {"status": "no_staff_available"}
    # pick first available staff
    staff_id = available_staff[0]["id"]
    return run_task("assign_staff_to_request", {"request_id": request_id, "staff_id": staff_id})
