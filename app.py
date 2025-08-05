import aws_cdk as cdk
from mcp_server_stack import McpServerStack

app = cdk.App()
McpServerStack(app, "WorkShopMcpServerStack", env=cdk.Environment(
    region="us-east-1"
))

app.synth()
