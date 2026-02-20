import boto3

REGION='ap-southeast-2'
gatewayID = <GATEWAYID>
agent_url = <AGENT_URL>
cognito_provider_arn = <COGNITO_PROVIDER_ARN>
runtimeScopeString = 'sample-agentcore-runtime-id/invoke'

gateway_client = boto3.client('bedrock-agentcore-control', region_name=REGION)

create_gateway_target_response = gateway_client.create_gateway_target(
    name='mcp-server-target',
    gatewayIdentifier=gatewayID,
    targetConfiguration={
        'mcp': {
            'mcpServer': {
                'endpoint': agent_url
            }
        }
    },
    credentialProviderConfigurations=[
        {
            'credentialProviderType': 'OAUTH',
            'credentialProvider': {
                'oauthCredentialProvider': {
                    'providerArn': cognito_provider_arn,
                    'scopes': [
                        runtimeScopeString
                    ]
                }
            }
        },
    ]
)
print(create_gateway_target_response)
