Rails.application.routes.draw do
  namespace :api do
    namespace :v1 do
      resources :questions, only: [:create]
    end
  end
end
