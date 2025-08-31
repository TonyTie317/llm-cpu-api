#!/usr/bin/env python3
"""
Script benchmark hiệu năng LLM CPU API
Sử dụng: python benchmark.py
"""

import requests
import time
import json
from typing import Dict, Any

BASE_URL = "http://localhost:8000"

def test_health() -> bool:
    """Kiểm tra API có hoạt động không"""
    try:
        response = requests.get(f"{BASE_URL}/healthz", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ API hoạt động - Model: {data.get('model_path')}, Threads: {data.get('threads')}")
            return True
        else:
            print(f"❌ API lỗi: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Không thể kết nối API: {e}")
        return False

def benchmark_generate(prompt: str, max_tokens: int = 256, runs: int = 3) -> Dict[str, Any]:
    """Benchmark endpoint generate"""
    print(f"\n🧪 Benchmark generate ({runs} lần):")
    print(f"Prompt: {prompt[:50]}...")
    
    total_time = 0
    total_tokens = 0
    results = []
    
    for i in range(runs):
        start_time = time.time()
        try:
            response = requests.post(
                f"{BASE_URL}/v1/generate",
                json={
                    "prompt": prompt,
                    "max_tokens": max_tokens,
                    "temperature": 0.7
                },
                timeout=60
            )
            end_time = time.time()
            
            if response.status_code == 200:
                data = response.json()
                duration = end_time - start_time
                tokens = data.get("usage", {}).get("completion_tokens", 0)
                
                results.append({
                    "run": i + 1,
                    "duration": duration,
                    "tokens": tokens,
                    "tokens_per_sec": tokens / duration if duration > 0 else 0
                })
                
                total_time += duration
                total_tokens += tokens
                
                print(f"  Run {i+1}: {duration:.2f}s, {tokens} tokens, {tokens/duration:.1f} tok/s")
            else:
                print(f"  Run {i+1}: Lỗi {response.status_code}")
                
        except Exception as e:
            print(f"  Run {i+1}: Exception {e}")
    
    if results:
        avg_time = total_time / len(results)
        avg_tokens = total_tokens / len(results)
        avg_tokens_per_sec = avg_tokens / avg_time if avg_time > 0 else 0
        
        print(f"\n📊 Kết quả trung bình:")
        print(f"  Thời gian: {avg_time:.2f}s")
        print(f"  Tokens: {avg_tokens:.1f}")
        print(f"  Tốc độ: {avg_tokens_per_sec:.1f} tokens/s")
        
        return {
            "avg_time": avg_time,
            "avg_tokens": avg_tokens,
            "avg_tokens_per_sec": avg_tokens_per_sec,
            "runs": results
        }
    
    return {}

def benchmark_chat(messages: list, max_tokens: int = 512, runs: int = 3) -> Dict[str, Any]:
    """Benchmark endpoint chat"""
    print(f"\n💬 Benchmark chat ({runs} lần):")
    print(f"Messages: {len(messages)} messages")
    
    total_time = 0
    total_tokens = 0
    results = []
    
    for i in range(runs):
        start_time = time.time()
        try:
            response = requests.post(
                f"{BASE_URL}/v1/chat/completions",
                json={
                    "messages": messages,
                    "max_tokens": max_tokens,
                    "temperature": 0.7
                },
                timeout=60
            )
            end_time = time.time()
            
            if response.status_code == 200:
                data = response.json()
                duration = end_time - start_time
                tokens = data.get("usage", {}).get("completion_tokens", 0)
                
                results.append({
                    "run": i + 1,
                    "duration": duration,
                    "tokens": tokens,
                    "tokens_per_sec": tokens / duration if duration > 0 else 0
                })
                
                total_time += duration
                total_tokens += tokens
                
                print(f"  Run {i+1}: {duration:.2f}s, {tokens} tokens, {tokens/duration:.1f} tok/s")
            else:
                print(f"  Run {i+1}: Lỗi {response.status_code}")
                
        except Exception as e:
            print(f"  Run {i+1}: Exception {e}")
    
    if results:
        avg_time = total_time / len(results)
        avg_tokens = total_tokens / len(results)
        avg_tokens_per_sec = avg_tokens / avg_time if avg_time > 0 else 0
        
        print(f"\n📊 Kết quả trung bình:")
        print(f"  Thời gian: {avg_time:.2f}s")
        print(f"  Tokens: {avg_tokens:.1f}")
        print(f"  Tốc độ: {avg_tokens_per_sec:.1f} tokens/s")
        
        return {
            "avg_time": avg_time,
            "avg_tokens": avg_tokens,
            "avg_tokens_per_sec": avg_tokens_per_sec,
            "runs": results
        }
    
    return {}

def main():
    """Main function"""
    print("🚀 LLM CPU API Benchmark Tool")
    print("=" * 40)
    
    # Kiểm tra API
    if not test_health():
        print("\n❌ Không thể tiếp tục benchmark. Hãy đảm bảo API đang chạy.")
        return
    
    # Test prompts
    test_prompts = [
        "Viết đoạn 5 câu về xu hướng ngành thép Việt Nam 2025.",
        "Giải thích ngắn gọn về blockchain và ứng dụng trong tài chính.",
        "Tóm tắt 3 điểm chính về biến đổi khí hậu và tác động kinh tế."
    ]
    
    test_messages = [
        {"role": "user", "content": "Dựa trên dữ liệu định lượng dưới đây, hãy viết báo cáo 500-600 tokens theo cấu trúc 3 phần: Tổng quan thị trường, Phân tích xu hướng, và Khuyến nghị đầu tư."}
    ]
    
    # Benchmark generate
    for prompt in test_prompts:
        benchmark_generate(prompt, max_tokens=256, runs=2)
    
    # Benchmark chat
    benchmark_chat(test_messages, max_tokens=600, runs=2)
    
    print("\n✅ Benchmark hoàn thành!")

if __name__ == "__main__":
    main()
