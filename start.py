#!/usr/bin/env python3
"""
MediCare AI - Professional Medical Assistant
Startup Script
"""

import sys
import subprocess
import webbrowser
from pathlib import Path

def print_banner():
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║          🏥  MediCare AI - Professional Edition  🏥       ║
║                                                           ║
║     Your Comprehensive Medical Information Assistant      ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

✨ Features:
  • 500+ Diseases Database
  • 100+ Medicines Information
  • 12+ Language Support
  • Voice Recognition
  • AI Symptom Checker
  • Emergency Detection

📋 System Status:
""")

def check_dependencies():
    """Check if required packages are installed"""
    required = ['fastapi', 'uvicorn', 'pydantic']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"  ✅ {package} installed")
        except ImportError:
            missing.append(package)
            print(f"  ❌ {package} missing")
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("\n📦 Installing missing packages...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing)
        print("\n✅ All dependencies installed!")
    else:
        print("\n✅ All dependencies present!")
    
    return True

def start_server():
    """Start the FastAPI server"""
    print("\n🚀 Starting MediCare AI Server...\n")
    print("=" * 60)
    print("Server will start at: http://localhost:8000")
    print("API Documentation: http://localhost:8000/docs")
    print("=" * 60)
    print("\n💡 Tip: Open index.html in your browser to access the UI")
    print("🛑 Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([sys.executable, '-m', 'uvicorn', 'main:app', '--reload'])
    except KeyboardInterrupt:
        print("\n\n👋 MediCare AI server stopped. Thank you!")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        print("\n💡 Try manually: python -m uvicorn main:app --reload")

def main():
    print_banner()
    
    if check_dependencies():
        start_server()

if __name__ == "__main__":
    main()
