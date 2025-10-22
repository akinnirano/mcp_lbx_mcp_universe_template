from alignerr_mcp import tool, prompt
from ..adapter import run_task

@tool
@prompt("Start the shift for staff {staff_id} at location ({lat}, {lon}).")
def start_shift(staff_id: int, lat: float, lon: float):
    return run_task("start_shift", {"staff_id": staff_id, "lat": lat, "lon": lon})

@tool
@prompt("End the shift for staff {staff_id}.")
def end_shift(staff_id: int):
    return run_task("end_shift", {"staff_id": staff_id})
