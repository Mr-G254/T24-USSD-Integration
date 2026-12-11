import requests

class T24Api:
    baseURL = "http://localhost:8080/irf-test-web/api/v1.0.0"

    def getAllCustomerAccounts(custID: str) -> list[str]:
        accs = requests.get(f"{T24Api.baseURL}/party/account/type?customer={custID}")

        if accs.status_code == 200:
            print(accs.json)
            print("")
        else:
            return["An error occurred"]
