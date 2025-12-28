# AI-Powered Shopify Analytics App

## Overview
This project maps natural language questions to ShopifyQL queries to provide actionable insights for store owners. It consists of a Rails API gateway and a Python AI service.

## Architecture
- **Rails API (`rails_app`)**: Handles authentication, logging, and proxying requests.
- **Python Service (`python_service`)**: Uses an Agent approach to interpret intent, generate ShopifyQL, and format responses.

## Setup Instructions

### Prerequisites
- Ruby 3.2+ & Rails 7.1+
- Python 3.10+
- Shopify Partner Account

### 1. Python Service
```bash
cd python_service
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate.ps1 on Windows
pip install -r requirements.txt
python -m uvicorn main:app --reload
```
Service runs on `http://localhost:8000`.

### 2. Rails API
**Note**: Ensure Ruby/Rails is installed.
```bash
cd rails_app
bundle install
rails s
```
API runs on `http://localhost:3000`.

## Agent Flow
1. **Intent Classification**: Determines if query is about Sales, Inventory, or Customers.
2. **ShopifyQL Generation**: Constructs a query string (Mocked for assignment).
3. **Execution**: Fetches data (Mocked).
4. **Reasoning**: Converts data rows into a business-friendly sentence.

## Sample Request
`POST /api/v1/questions`
```json
{
  "store_id": "test-store",
  "question": "Which products are low on stock?"
}
```

## Sample Response
```json
{
  "answer": "You have low stock for the following items: T-Shirt Blue (2 units). You should consider reordering soon.",
  "analysis_details": {
     "confidence": "high"
  }
}
```
