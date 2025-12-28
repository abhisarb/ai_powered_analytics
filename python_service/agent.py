import re
from shopify_client import ShopifyClient

class AnalyticsAgent:
    def __init__(self, client: ShopifyClient):
        self.client = client

    def process_question(self, question: str):
        intent = self._classify_intent(question)
        shopify_ql = self._generate_shopify_ql(question, intent)
        
        raw_data = self._mock_execution(shopify_ql, intent)
        
        answer = self._generate_natural_language_response(question, raw_data)
        
        return {
            "intent": intent,
            "query": shopify_ql,
            "data": raw_data,
            "answer": answer
        }

    def _classify_intent(self, question: str):
        question = question.lower()
        if "inventory" in question or "stock" in question:
            return "inventory"
        elif "sales" in question or "selling" in question or "revenue" in question:
            return "sales"
        elif "customer" in question or "repeat" in question:
            return "customers"
        return "general"

    def _generate_shopify_ql(self, question: str, intent: str):
        # Heuristic generation for assignment purposes (Mocking LLM logic)
        if intent == "inventory":
            return "FROM inventory_items SHOW id, sku, inventory_level WHERE inventory_level < 10"
        elif intent == "sales":
            return "FROM sales SHOW product_title, net_sales BY product_title ORDER BY net_sales DESC SINCE -30d LIMIT 5"
        elif intent == "customers":
            return "FROM customers SHOW customer_name, total_spent BY customer_name ORDER BY total_spent DESC LIMIT 5"
        return "FROM products SHOW title LIMIT 5"

    def _mock_execution(self, query: str, intent: str):
        if intent == "inventory":
            return {
                "headers": ["Product", "Stock"],
                "rows": [["T-Shirt Blue", 2], ["Mug Red", 0], ["Hat", 5]]
            }
        elif intent == "sales":
            return {
                "headers": ["Product", "Sales"],
                "rows": [["Leather Wallet", 5000], ["Cool T-Shirt", 2300], ["Sneakers", 1200]]
            }
        elif intent == "customers":
            return {
                "headers": ["Customer", "Spent"],
                "rows": [["John Doe", 450], ["Jane Smith", 320]]
            }
        return {"headers": [], "rows": []}

    def _generate_natural_language_response(self, question: str, data: dict):
        rows = data.get("rows", [])
        if not rows:
            return "I couldn't find any data matching your request."
            
        if "inventory" in question.lower():
            items = ", ".join([f"{r[0]} ({r[1]} units)" for r in rows])
            return f"You have low stock for the following items: {items}. You should consider reordering soon."
            
        if "sales" in question.lower():
            top_item = rows[0]
            return f"Your top selling product recently is {top_item[0]} with sales of {top_item[1]}. The top 3 performers are looking strong."
            
        return "Here is the data found: " + str(rows)
