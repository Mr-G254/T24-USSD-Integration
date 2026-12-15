from fastapi import FastAPI,Form
from fastapi.responses import PlainTextResponse
from T24Api import T24Api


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

    elif text.startswith("1*"):
        data = text.split("*")
        custNo = data[1]

        results : list[str] = T24Api.getAllCustomerAccounts(custNo) 

        if len(results) > 0:

            if results[0] == "An error occurred":
                response = "An error occurred"

            else:
                response = f"END Account(s) for Customer : {custNo}\n"

                for i in range(len(results)):
                    response += f"{i + 1}. {results[i]}\n"

        else:
            response = f"END No accounts found for customer : {custNo}"

    else:
        response = "END Invalid input"

    return response
