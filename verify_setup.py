#!/usr/bin/env python3
"""
Verification script to check if the Sentiment Analyzer project is properly set up
"""

import os
import sys
import subprocess
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists and print status"""
    if os.path.exists(filepath):
        print(f"✓ {description} - FOUND")
        return True
    else:
        print(f"✗ {description} - MISSING")
        return False

def check_directory_exists(dirpath, description):
    """Check if a directory exists and print status"""
    if os.path.exists(dirpath) and os.path.isdir(dirpath):
        print(f"✓ {description} - FOUND")
        return True
    else:
        print(f"✗ {description} - MISSING")
        return False

def check_python_dependencies():
    """Check if required Python dependencies are available"""
    required_packages = [
        'fastapi',
        'uvicorn',
        'torch',
        'transformers',
        'pydantic',
        'pandas',
        'numpy',
        'multipart'
    ]
    
    print("\nChecking Python dependencies...")
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} - INSTALLED")
        except ImportError:
            print(f"✗ {package} - NOT INSTALLED")
            missing_packages.append(package)
    
    return len(missing_packages) == 0

def check_node_dependencies():
    """Check if Node.js dependencies are installed"""
    package_json_path = Path("frontend/package.json")
    node_modules_path = Path("frontend/node_modules")
    
    print("\nChecking Node.js setup...")
    
    if not check_file_exists(package_json_path, "package.json"):
        return False
    
    if check_directory_exists(node_modules_path, "node_modules"):
        print("✓ Node.js dependencies - INSTALLED")
        return True
    else:
        print("⚠ Node.js dependencies - NOT INSTALLED (run 'npm install' in frontend directory)")
        return False

def check_docker():
    """Check if Docker is available"""
    print("\nChecking Docker installation...")
    try:
        result = subprocess.run(["docker", "--version"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"✓ Docker - INSTALLED ({result.stdout.strip()})")
            return True
        else:
            print("✗ Docker - NOT INSTALLED")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("✗ Docker - NOT INSTALLED")
        return False

def main():
    """Main verification function"""
    print("AI-Powered Sentiment Analyzer - Setup Verification")
    print("=" * 50)
    
    # Check project structure
    print("Checking project structure...")
    checks = [
        ("Root directory", "."),
        ("Backend directory", "backend"),
        ("Frontend directory", "frontend"),
        ("Data directory", "data"),
        ("Backend main.py", "backend/app/main.py"),
        ("Frontend App.tsx", "frontend/src/App.tsx"),
        ("Frontend components", "frontend/src/components"),
        ("Requirements file", "backend/requirements.txt"),
        ("Package.json", "frontend/package.json"),
        ("Docker Compose", "docker-compose.yml")
    ]
    
    all_files_found = True
    for description, path in checks:
        if "." in path and not path.endswith("."):
            all_files_found &= check_file_exists(path, description)
        else:
            all_files_found &= check_directory_exists(path, description)
    
    # Check dependencies
    python_deps_ok = check_python_dependencies()
    node_deps_ok = check_node_dependencies()
    docker_ok = check_docker()
    
    # Summary
    print("\n" + "=" * 50)
    print("SETUP VERIFICATION SUMMARY")
    print("=" * 50)
    
    if all_files_found:
        print("✓ All required files and directories found")
    else:
        print("✗ Some required files or directories are missing")
    
    if python_deps_ok:
        print("✓ All required Python dependencies are installed")
    else:
        print("✗ Some Python dependencies are missing")
    
    if node_deps_ok:
        print("✓ Node.js dependencies are installed")
    else:
        print("⚠ Node.js dependencies need to be installed (not required for Docker)")
    
    if docker_ok:
        print("✓ Docker is installed")
    else:
        print("⚠ Docker is not installed (not required for manual setup)")
    
    print("\nNext steps:")
    if all_files_found and python_deps_ok:
        print("✓ You can run the backend with: cd backend && uvicorn app.main:app --reload")
    else:
        print("✗ Please install missing dependencies first")
    
    if node_deps_ok:
        print("✓ You can run the frontend with: cd frontend && npm start")
    else:
        print("⚠ Run 'cd frontend && npm install' to install frontend dependencies")
    
    if docker_ok:
        print("✓ You can run the complete application with: docker-compose up")
    else:
        print("⚠ Docker not found - install Docker for easiest setup")

if __name__ == "__main__":
    main()