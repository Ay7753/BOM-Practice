import requests

def verify_recaptcha(token: str):
    secret_key = "6LeM064sAAAAANPENuJsaoYiBhNPay0ROgtlwPih"

    response = requests.post(
        "https://www.google.com/recaptcha/api/siteverify",
        data={
            "secret": secret_key,
            "response": token
        }
    )

    result = response.json()
    return result.get("success", False)