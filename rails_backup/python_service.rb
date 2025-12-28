require 'faraday'
require 'json'

class PythonService
  BASE_URL = ENV.fetch('PYTHON_SERVICE_URL', 'http://localhost:8000')

  def self.analyze(store_id, question, access_token)
    conn = Faraday.new(url: BASE_URL) do |f|
      f.request :json
      f.response :json
      f.adapter Faraday.default_adapter
    end

    response = conn.post('/analyze') do |req|
      req.body = {
        store_id: store_id,
        question: question,
        access_token: access_token
      }
    end
    
    response
  rescue Faraday::Error => e
    # Log error
    Struct.new(:success?, :body).new(false, { error: e.message })
  end
end
