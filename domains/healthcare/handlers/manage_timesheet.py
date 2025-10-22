from alignerr_mcp import tool, prompt
from ..adapter import run_task

@tool
@prompt("Submit the timesheet for staff {staff_id}.")
def submit_timesheet(staff_id: int):
    return run_task("submit_timesheet", {"staff_id": staff_id})

@tool
@prompt("Process payroll for all staff members.")
def process_payroll():
    return run_task("process_payroll", {})
