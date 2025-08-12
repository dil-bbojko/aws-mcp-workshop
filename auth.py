import requests
from stack_names import cognito_domain_prefix

client_id     = ""
client_secret = ""
token_url     = f"https://{cognito_domain_prefix}.auth.us-east-1.amazoncognito.com/oauth2/token"
scope         = ""

resp = requests.post(
    token_url,
    data={
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret,
        "scope": scope,
    },
    headers={"Content-Type": "application/x-www-form-urlencoded"},
)
print(resp.json())
