import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api1.callyzer.co/api/v2.2"

TOKEN = os.getenv("CALLYZER_API_TOKEN")


def headers():

    if not TOKEN:
        raise ValueError(
            "CALLYZER_API_TOKEN is missing"
        )

    return {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }


def get_call_logs(
    call_from=None,
    call_to=None,
    page_no=1,
    page_size=100
):

    url = f"{BASE_URL}/call-log/history"

    payload = {
        "page_no": page_no,
        "page_size": page_size,
        "call_method": "PhoneCall",
        "call_mode": "Voice"
    }

    if call_from:
        payload["call_from"] = call_from

    if call_to:
        payload["call_to"] = call_to

    response = requests.post(
        url,
        headers=headers(),
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_call_details(unique_ids):

    if not unique_ids:
        return []

    if len(unique_ids) > 20:
        raise ValueError(
            "Maximum 20 call IDs per request"
        )

    url = f"{BASE_URL}/call-log/get"

    payload = {
        "unique_ids": unique_ids
    }

    response = requests.post(
        url,
        headers=headers(),
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_recordings(unique_ids):

    result = get_call_details(unique_ids)

    data = result.get(
        "data",
        result
    )

    recordings = []

    for call in data:

        recording_url = call.get(
            "call_recording_url"
        )

        if recording_url:

            recordings.append({
                "call_id": call.get("id"),
                "employee": call.get("emp_name"),
                "employee_number": call.get(
                    "emp_number"
                ),
                "customer_name": call.get(
                    "client_name"
                ),
                "customer_number": call.get(
                    "client_number"
                ),
                "duration": call.get(
                    "duration"
                ),
                "call_type": call.get(
                    "call_type"
                ),
                "recording_url": recording_url
            })

    return recordings