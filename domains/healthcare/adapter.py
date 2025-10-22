import requests

BASE_URL = "http://127.0.0.1:8000"

TASK_ENDPOINTS = {
    "assign_staff_to_request": "/assign_staff",
    "start_shift": "/start_shift",
    "end_shift": "/end_shift",
    "submit_timesheet": "/submit_timesheet",
    "process_payroll": "/process_payroll",
    "verify_compliance": "/verify_compliance",
    "today_visits": "/today_visits",
    "complete_visit": "/complete_visit",
}

def run_task(task_name: str, input_data: dict):
    endpoint = TASK_ENDPOINTS.get(task_name)
    if not endpoint:
        raise ValueError(f"Unknown task: {task_name}")
    url = f"{BASE_URL}{endpoint}"
    if endpoint.startswith("/verify") or endpoint.startswith("/today"):
        response = requests.get(url, params=input_data)
    else:
        response = requests.post(url, json=input_data)
    try:
        return response.json()
    except Exception:
        return {"status": "error", "detail": response.text}
