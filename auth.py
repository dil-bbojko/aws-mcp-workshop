import requests

client_id     = ""
client_secret = ""
token_url     = "https://mcpserverworkshop.auth.us-east-1.amazoncognito.com/oauth2/token"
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
