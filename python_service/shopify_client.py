import requests
import json

class ShopifyClient:
    def __init__(self, shop_url: str, access_token: str):
        self.shop_url = shop_url.replace("https://", "").replace("/", "")
        self.access_token = access_token
        self.api_version = "2024-01" # Latest stable

    def execute_shopify_ql(self, query: str):
    def execute_shopify_ql(self, query: str):

        url = f"https://{self.shop_url}/admin/api/{self.api_version}/graphql.json"
        
        url = f"https://{self.shop_url}/admin/api/{self.api_version}/graphql.json"
        
        graphql_query = """
        query($query: String!) {
          shopifyqlQuery(query: $query) {
            __typename
            ... on TableResponse {
              headers
              rows
            }
            ... on HttpError {
              code
              message
            }
          }
        }
        """
        
        headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json"
        }
        
        response = requests.post(url, json={"query": graphql_query, "variables": {"query": query}}, headers=headers)
        return response.json()

    def get_products(self, limit=5):
        url = f"https://{self.shop_url}/admin/api/{self.api_version}/products.json?limit={limit}"
        headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json"
        }
        response = requests.get(url, headers=headers)
        return response.json()
