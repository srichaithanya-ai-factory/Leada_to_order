from fastapi import FastAPI, Request

app = FastAPI(
    title="Lead-to-Order Webhooks"
)


@app.get("/")
def health_check():

    return {
        "status": "running"
    }


@app.post("/webhook/myoperator")
async def myoperator_webhook(
    request: Request
):

    payload = await request.json()

    print(
        "MyOperator webhook received:"
    )

    print(payload)

    # TODO:
    #
    # 1. Extract call ID
    # 2. Extract recording information
    # 3. Store event
    # 4. Trigger processing


    return {
        "status": "received"
    }


@app.post("/webhook/callyzer")
async def callyzer_webhook(
    request: Request
):

    payload = await request.json()

    print(
        "Callyzer webhook received:"
    )

    print(payload)

    # TODO:
    #
    # Process Callyzer event
    #

    return {
        "status": "received"
    }