# Makefile cho LLM CPU API
# Sử dụng: make <target>

.PHONY: help build up down logs test benchmark clean test-performance

# Mặc định
.DEFAULT_GOAL := help

help: ## Hiển thị help
	@echo "🚀 LLM CPU API - Makefile Commands"
	@echo "=================================="
	@echo ""
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

build: ## Build Docker image
	@echo "🔨 Building Docker image..."
	docker compose build

up: ## Khởi động API
	@echo "🚀 Khởi động API..."
	docker compose up -d

down: ## Dừng API
	@echo "🛑 Dừng API..."
	docker compose down

restart: down up ## Restart API

logs: ## Xem logs
	@echo "📋 Xem logs..."
	docker compose logs -f

status: ## Kiểm tra trạng thái
	@echo "📊 Trạng thái containers..."
	docker compose ps

health: ## Kiểm tra health check
	@echo "🏥 Health check..."
	@curl -s http://localhost:8000/healthz | jq '.' 2>/dev/null || echo "❌ API không hoạt động"

test: ## Test API
	@echo "🧪 Testing API..."
	@./test_api.sh

test-performance: ## Test hiệu suất với prompt phân tích đầu tư
	@echo "🏦 Testing hiệu suất với prompt phân tích đầu tư..."
	python3 test_performance.py

benchmark: ## Chạy benchmark
	@echo "📈 Running benchmark..."
	@python benchmark.py

clean: ## Dọn dẹp
	@echo "🧹 Dọn dẹp..."
	docker compose down --rmi all --volumes --remove-orphans
	docker system prune -f

prod: ## Khởi động production mode
	@echo "🚀 Khởi động production mode..."
	docker compose -f docker-compose.prod.yml up -d

prod-down: ## Dừng production mode
	@echo "🛑 Dừng production mode..."
	docker compose -f docker-compose.prod.yml down

shell: ## Vào shell của container
	@echo "🐚 Vào shell container..."
	docker compose exec llm bash

install-deps: ## Cài đặt dependencies cho development
	@echo "📦 Cài đặt dependencies..."
	pip install -r requirements.txt

dev: install-deps ## Cài đặt dependencies và chạy development mode
	@echo "🔧 Development mode..."
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
