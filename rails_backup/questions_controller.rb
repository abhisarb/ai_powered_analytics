module Api
  module V1
    class QuestionsController < ApplicationController
      # Ensure request is authenticated via Shopify
      # include ShopifyApp::EnsureHasSession
      # skipping for simplicity in this manual mockup or assuming custom auth header
      
      def create
        store_id = params[:store_id]
        question_text = params[:question]
        
        # Validation
        if store_id.blank? || question_text.blank?
          render json: { error: "Missing store_id or question" }, status: :unprocessable_entity
          return
        end

        # Retrieve store token from local DB (mocked for now)
        # shop = Shop.find_by(shopify_domain: store_id)
        # token = shop.shopify_token 
        token = "mock_token_from_db" # Placeholder

        # Call Python Service
        response = PythonService.analyze(store_id, question_text, token)

        if response.success?
          render json: response.body, status: :ok
        else
          render json: { error: "AI Service Error" }, status: :bad_gateway
        end
      end
    end
  end
end
