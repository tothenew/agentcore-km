import os
from bedrock_agentcore_starter_toolkit import Runtime
from boto3.session import Session


runtime_client_id = <RUNTIME_CLIENT_ID>
runtime_cognito_discovery_url = <RUNTIME_COGNITO_DISCOVERY_URL>

boto_session = Session()
region = "ap-southeast-2"
print(f"Using AWS region: {region}")

required_files = [<MCP-Server-File>, 'requirements.txt']
for file in required_files:
    if not os.path.exists(file):
        raise FileNotFoundError(f"Required file {file} not found")
print("All required files found ✓")
agentcore_runtime = Runtime()

auth_config = {
    "customJWTAuthorizer": {
        "allowedClients": [
            runtime_client_id
        ],
        "discoveryUrl": runtime_cognito_discovery_url
    }
}

print("Configuring AgentCore Runtime...")
response = agentcore_runtime.configure(
    entrypoint="<MCP-Server-File>",
    auto_create_execution_role=True,
    requirements_file="requirements.txt",
    region=region,
    authorizer_configuration=auth_config,
    protocol="MCP",
    agent_name="ac_gateway_mcp_server",
    deployment_type="direct_code_deploy",
    s3_path= "<S3 PATH>",
    runtime_type= "PYTHON_3_11"
)
print("Configuration completed ✓")
print("Launching MCP server to AgentCore Runtime...")
print("This may take several minutes...")
launch_result = agentcore_runtime.launch()

agent_arn = launch_result.agent_arn
agent_id = launch_result.agent_id

encoded_arn = agent_arn.replace(':', '%3A').replace('/', '%2F')

agent_url = f'https://bedrock-agentcore.{region}.amazonaws.com/runtimes/{encoded_arn}/invocations?qualifier=DEFAULT'
print("Launch completed ✓")
print(f"Agent URL: {agent_url}")
print(f"Agent ARN: {agent_arn}")
print(f"Agent ID: {agent_id}")
