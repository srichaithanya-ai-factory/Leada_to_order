from datetime import datetime

from airflow import DAG

from airflow.operators.python import (
    PythonOperator
)


def check_new_recordings():

    print(
        "Checking for new recordings..."
    )

    # TODO:
    #
    # Call Callyzer/MyOperator API
    #
    # Find recordings that haven't
    # already been processed.


def download_recordings():

    print(
        "Downloading recordings..."
    )

    # TODO:
    #
    # Download audio files into:
    #
    # recordings/incoming/


def speech_to_text():

    print(
        "Converting audio to transcript..."
    )

    # TODO:
    #
    # Call speech_to_text.transcriber
    #
    # Save transcript


def extract_lead():

    print(
        "Extracting lead information..."
    )

    # TODO:
    #
    # Send transcript to AI
    #
    # Receive structured JSON


def save_lead():

    print(
        "Saving lead to Sales DB..."
    )

    # TODO:
    #
    # Insert lead into Sales DB


def mark_processed():

    print(
        "Marking recording as processed..."
    )


with DAG(

    dag_id="call_recording_pipeline",

    start_date=datetime(
        2026,
        8,
        1
    ),

    schedule="@hourly",

    catchup=False,

    tags=[
        "myoperator",
        "callyzer",
        "recording",
        "lead"
    ]

) as dag:

    check = PythonOperator(

        task_id="check_new_recordings",

        python_callable=
        check_new_recordings
    )

    download = PythonOperator(

        task_id="download_recordings",

        python_callable=
        download_recordings
    )

    transcribe = PythonOperator(

        task_id="speech_to_text",

        python_callable=
        speech_to_text
    )

    extract = PythonOperator(

        task_id="extract_lead",

        python_callable=
        extract_lead
    )

    save = PythonOperator(

        task_id="save_lead",

        python_callable=
        save_lead
    )

    processed = PythonOperator(

        task_id="mark_processed",

        python_callable=
        mark_processed
    )


    check >> download >> transcribe >> extract >> save >> processed