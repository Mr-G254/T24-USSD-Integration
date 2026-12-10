from fastapi import FastAPI,Form
from fastapi.responses import PlainTextResponse


app = FastAPI()

@app.post('/',response_class=PlainTextResponse)
async def initializeUSSD(
    sessionId: str = Form(...),
    serviceCode: str = Form(...),
    phoneNumber: str = Form(...),
    networkCode: str = Form(default=""),
    text: str = Form(default=""),
):
    response = ""

    if text == "":
        response = "CON STRAJ USSD Test Project\n 1. Get all customer accounts\n 2. Create current account"

    elif text == "1":
        response = "CON Enter customer id the get all accounts"

    else:
        response = "END Invalid input"

    print("Running")
    return response
