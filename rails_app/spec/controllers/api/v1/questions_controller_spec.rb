require 'rails_helper'

RSpec.describe Api::V1::QuestionsController, type: :controller do
  describe "POST #create" do
    let(:valid_attributes) { { store_id: "test-store.myshopify.com", question: "Test Question" } }
    
    context "with valid authentication" do
      before do
      before do
        allow_any_instance_of(Api::V1::QuestionsController).to receive(:valid_shopify_session?).and_return(true)
      end
      end

      it "returns a success response" do
        post :create, params: valid_attributes
        expect(response).to be_successful
      end
    end

    context "without authentication" do
      it "returns unauthorized" do
        if defined?(ShopifyApp)
        end
      end
    end
  end
end
