import os
import json

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)


def extract_lead(
    transcript
):

    prompt = f"""
Extract lead information from this
customer call transcript.

Return ONLY valid JSON.

Required fields:

customer_name
phone
email
company
product_interest
requirement
location
lead_status

Transcript:

{transcript}
"""

    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    text = response.output_text

    return json.loads(text)