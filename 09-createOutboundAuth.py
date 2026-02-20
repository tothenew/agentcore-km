import boto3

REGION='ap-southeast-2'
runtime_cognito_discovery_url = <RUNTIME_COGNITO_DISCOVERY_URL>
runtime_client_id = <RUNTIME_CLIENT_ID>
runtime_client_secret = <RUNTIME_CLIENT_SECRET>
identity_client = boto3.client('bedrock-agentcore-control', region_name=REGION)

cognito_provider = identity_client.create_oauth2_credential_provider(
    name="ac-gateway-mcp-server-identity",
    credentialProviderVendor="CustomOauth2",
    oauth2ProviderConfigInput={
        'customOauth2ProviderConfig': {
            'oauthDiscovery': {
                'discoveryUrl': runtime_cognito_discovery_url,
            },
            'clientId': runtime_client_id,
            'clientSecret': runtime_client_secret
        }
    }
)
cognito_provider_arn = cognito_provider['credentialProviderArn']
print(cognito_provider_arn)
