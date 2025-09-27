#!/usr/bin/env python3
"""
Script khởi chạy nhanh cho demo Multi-Agent System.
"""

import subprocess
import sys
import os


def check_dependencies():
    """Kiểm tra dependencies."""
    print("🔍 Kiểm tra dependencies...")
    
    required_packages = ['numpy', 'matplotlib', 'seaborn', 'networkx']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Thiếu packages: {', '.join(missing_packages)}")
        print("📦 Chạy: pip install -r requirements.txt")
        return False
    
    print("✅ Tất cả dependencies đã sẵn sàng!")
    return True


def run_tests():
    """Chạy tests."""
    print("\n🧪 Chạy tests...")
    
    try:
        result = subprocess.run([sys.executable, 'test_demo.py'], 
                              capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print("✅ Tests passed!")
            return True
        else:
            print(f"❌ Tests failed: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Tests timeout!")
        return False
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False


def run_demo():
    """Chạy demo chính."""
    print("\n🚀 Khởi chạy demo...")
    
    try:
        subprocess.run([sys.executable, 'demo.py'])
    except KeyboardInterrupt:
        print("\n👋 Demo đã dừng!")
    except Exception as e:
        print(f"❌ Error running demo: {e}")


def main():
    """Hàm main."""
    print("="*60)
    print("🤖 MULTI-AGENT COLLABORATION DEMO")
    print("="*60)
    
    # Kiểm tra dependencies
    if not check_dependencies():
        return
    
    # Hỏi người dùng có muốn chạy tests không
    try:
        run_test = input("\n🧪 Chạy tests trước? (y/n): ").lower().strip()
        if run_test in ['y', 'yes', '']:
            if not run_tests():
                print("❌ Tests failed! Vẫn tiếp tục chạy demo...")
    except KeyboardInterrupt:
        print("\n👋 Tạm biệt!")
        return
    
    # Chạy demo
    run_demo()


if __name__ == "__main__":
    main()
