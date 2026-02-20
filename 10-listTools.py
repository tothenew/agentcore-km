import requests
import json
import utils

gw_user_pool_id = <GW_POOL_ID>
gw_client_id = <GW_CLIENT_ID>
gw_client_secret = <GW_CLIENT_SECRET>
REGION = 'ap-southeast-2'
scopeString = "sample-agentcore-gateway-id/invoke"
gatewayURL = <GATEWAY_URL>

def search_tools(gateway_url, access_token, query):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {access_token}"
    }

    payload = {
        "jsonrpc": "2.0",
        "id": "search-tools-request",
        "method": "tools/call",
        "params": {
            "name": "x_amz_bedrock_agentcore_search",
            "arguments": {
                "query": query
            }
        }
    }

    response = requests.post(gateway_url, headers=headers, json=payload)
    return response.json()

# Example usage
token_response = utils.get_token(gw_user_pool_id, gw_client_id, gw_client_secret, scopeString, REGION)
access_token = token_response['access_token']
results = search_tools(gatewayURL, access_token, "orders")
print(json.dumps(results, indent=2))
