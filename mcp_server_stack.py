from pathlib import Path
from constructs import Construct
from aws_cdk import (
    Stack,
    Duration,
    aws_lambda as _lambda,
    aws_apigatewayv2 as apigwv2,
    aws_apigatewayv2_integrations as apigwv2_integrations,
    aws_cognito as cognito,
    CfnOutput,
)
from stack_names import cognito_domain_prefix, stack_prefix

class McpServerStack(Stack):
    '''MCP server stack with API Gateway, Lambda and Cognito'''

    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        # Lambda function that runs the MCP server
        mcp_lambda = _lambda.DockerImageFunction(
            self,
            f"{stack_prefix}MCPServerWorkshopLambda",
            code=_lambda.DockerImageCode.from_image_asset(
                directory=str(Path(__file__).parent / "aws_lambda"),
            ),
            memory_size=1024,
            timeout=Duration.seconds(90),
            architecture=_lambda.Architecture.ARM_64,
            environment={"PORT": "8120"},
        )

        # Lambda integration with API Gateway
        lambda_integration = apigwv2_integrations.HttpLambdaIntegration(
            "MCPServerWorkshopLambdaIntegration",
            mcp_lambda,
        )

        # API Gateway
        api = apigwv2.HttpApi(
            self,
            f"{stack_prefix}MCPServerWorkshopApi",
            default_integration=lambda_integration,
        )

        # Cognito user pool to generate JWT tokens for authentication
        pool = cognito.UserPool(self, "Pool", user_pool_name=f"{stack_prefix}MCPServerWorkshopPool")
        
        # ─ add a resource server & scope ───────────────────
        scope = cognito.ResourceServerScope(
            scope_name="read", scope_description="Read access"
        )
        
        resource_server = pool.add_resource_server(
            "M2MServer",
            identifier="api",
            scopes=[scope],
        )

        client = pool.add_client(
            "app-client",
            o_auth=cognito.OAuthSettings(
                flows=cognito.OAuthFlows(client_credentials=True),
                scopes=[cognito.OAuthScope.resource_server(resource_server, scope)],
            ),
            user_pool_client_name=f"{stack_prefix}MCPServerWorkshopClient",
            generate_secret=True,
        )

        domain = pool.add_domain(
            id=f'{stack_prefix}MCPServerWorkshopDomain',
            cognito_domain=cognito.CognitoDomainOptions(domain_prefix=cognito_domain_prefix)
        )

        CfnOutput(self, "McpEndpoint", value=api.url)
