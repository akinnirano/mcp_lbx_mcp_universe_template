from alignerr_mcp import tool, prompt
from ..adapter import run_task

@tool
@prompt("List all patient visits scheduled for today.")
def list_today_visits():
    return run_task("today_visits", {})

@tool
@prompt("Mark the visit {visit_id} as complete.")
def complete_visit(visit_id: int):
    return run_task("complete_visit", {"visit_id": visit_id})
