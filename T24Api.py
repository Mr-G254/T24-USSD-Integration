import requests

class T24Api:
    baseURL = "http://192.168.116.128:8080/irf-test-web/api/v1.0.0"

    def getAllCustomerAccounts(custID: str) -> list[str]:
        accs = requests.get(f"{T24Api.baseURL}/party/account/type?customer={custID}")

        if accs.status_code == 200:
            data = accs.json()
            accsData = data.get("body")

            accsList = []
            for i in range(len(accsData)):
                accsList.append(accsData[i]["id"])

            return accsList
        else:
            print(accs.text)
            return ["An error occurred"]
