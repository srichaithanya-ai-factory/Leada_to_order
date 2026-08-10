import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv(
    "MYOPERATOR_API_TOKEN"
)


def get_headers():

    if not TOKEN:
        raise ValueError(
            "MYOPERATOR_API_TOKEN is missing"
        )

    return {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json"
    }


def get_call_logs(
    start_date,
    end_date
):

    """
    Fetch MyOperator call logs.

    Replace the endpoint and request parameters
    with the exact Call API contract enabled
    for your organization's account.
    """

    url = "YOUR_MYOPERATOR_CALL_LOG_ENDPOINT"

    params = {
        "start_date": start_date,
        "end_date": end_date
    }

    response = requests.get(
        url,
        headers=get_headers(),
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_recording(
    recording_url,
    output_file
):

    response = requests.get(
        recording_url,
        timeout=60
    )

    response.raise_for_status()

    with open(
        output_file,
        "wb"
    ) as file:

        file.write(
            response.content
        )

    return output_file