module Api
  module V1
    class QuestionsController < ApplicationController
      
      
      def create
        store_id = params[:store_id]
        question_text = params[:question]
        
        if store_id.blank? || question_text.blank?
          render json: { error: "Missing store_id or question" }, status: :unprocessable_entity
          return
        end

        token = "mock_token_from_db" 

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
