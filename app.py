import aws_cdk as cdk

from mcp_server_stack import McpServerStack
from stack_names import stack_prefix

app = cdk.App()
McpServerStack(app, f"{stack_prefix}WorkShopMcpServerStack", env=cdk.Environment(
    region="us-east-1"
))

app.synth()
