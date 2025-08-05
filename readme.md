# Overview
This is a blueprint for creating a simple, secure MCP server on AWS with the following stack:

![alt text](architecture.png "Architecture")

**API Gateway**

This component exposes the MCP server to the internet and handles the authorization of API calls.

**Lambda**

This component works as a serverless MCP server, using the "AWS Lambda Web Adapter" that is an extension of AWS Lambda that allows it to work as a HTTP server.

**Cognito**

This component is responsible for the issuance and rotation of JWT tokens that allow clients to access the MCP server by authenticating with the API gateway and the Lambda.

# Authentication
Authentication of clients to access MCP server functionality is done at two layers: API Gateway and Lambda. These two layers require the same JWT tokens for authentication. Authentication at the API Gateway level was implemented to avoid the overloading of AWS Lambda functions with invalid requests.

# Installation
## Requirements
To be able to setup your own MCP server using this library, you will need the following software installed:
- Python 3.10
- An AWS account you can access locally and the permissions to deploy the services mentioned in Overview, and also access this AWS account in the AWS console

## Installation process
### Dependencies
1. If you do not have python 3.10 installed, install it using brew: `brew install python@3.10`
2. Create a new virtual environment in the repository using `python -m venv .venv`
3. Activate the new virtual environment using `source .venv/bin/activate`
4. Install project dependencies using `pip install -r requirements.txt`

### Create MCP server
1. From terminal run `cd aws-vault exec <aws-account-profile-name>; cdk deploy` (you can use different AWS authentication method as well)
2. To be able to call the MCP server, you need to:
   1. Retrieve an authorization token from the Cognito AWS service (which handles token issuance and rotation). To get your access token for the MCP server, first retrieve the Client ID and Client secret from the AWS console Cognito service, in the `us-east-1` region from within `MCPServerWorkshopPool` for the `MCPServerWorkshopClient` (found in App clients). Then, place these credentials into the `auth.py` file within this repository, and run using `python auth.py`. This should print out your access token to the MCP server.
   2. Place the `Cognito User pool ID` in the environment variables of the Lambda function under the name `USER_POOL_ID`. You can do this in the AWS console by searching for the `MCPServerWorkshopLambda` created. This is necessary, so the Lambda function knows where to find the public key for the authentication. Without placing this environment variable, the function will fail to run.
3. To test the online MCP server, run MCP inspector using `npx @modelcontextprotocol/inspector`. Pass the URL of the MCP server (printed in the console) and your retreived authentication token from step 4 in under Authorization/Bearer token.
4.  After connecting to the MCP server, you can test how different tools of the MCP server work.
