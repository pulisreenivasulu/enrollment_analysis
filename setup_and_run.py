#!/usr/bin/env python3
"""
Quick Setup Script for Panel Data Enrollment Analysis Project
Installs dependencies and runs the entire pipeline
"""

import subprocess
import sys
import os

def run_command(cmd, description):
    """Run a command and print output"""
    print(f"\n{'='*60}")
    print(f"📝 {description}")
    print(f"{'='*60}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"❌ Error running: {description}")
        return False
    print(f"✅ {description} completed successfully")
    return True

def main():
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   Panel Data Enrollment Analysis - Project Setup        ║
    ║   2006-2026 Forecast with Ensemble Models               ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Check if we're in the right directory
    if not os.path.exists('data/panel_data_clean.csv'):
        print("❌ Error: data/panel_data_clean.csv not found!")
        print("Please make sure you're in the project root directory.")
        sys.exit(1)
    
    # Step 1: Install dependencies
    print("\n🔧 Step 1: Installing Python dependencies...")
    if not run_command("pip install -r requirements.txt", "Install dependencies"):
        sys.exit(1)
    
    # Step 2: Run notebooks
    print("\n🔧 Step 2: Running analysis notebooks...")
    
    notebooks = [
        ("notebooks/01_EDA_and_Preprocessing.ipynb", "EDA and Data Preprocessing"),
        ("notebooks/02_Ensemble_Models_Training.ipynb", "Ensemble Model Training"),
        ("notebooks/03_2026_Predictions.ipynb", "2026 Predictions")
    ]
    
    for notebook, description in notebooks:
        if not run_command(f"jupyter nbconvert --to notebook --execute {notebook} --inplace", 
                          f"Run: {description}"):
            print(f"⚠️  Warning: {description} had issues, but continuing...")
    
    # Step 3: Launch dashboard
    print("\n🔧 Step 3: Launching Interactive Dashboard...")
    print("\n📊 Starting Streamlit app...")
    print("The dashboard will open in your default web browser.")
    print("Press Ctrl+C to stop the server.\n")
    
    run_command("streamlit run app_dashboard.py", "Launch Streamlit Dashboard")

if __name__ == "__main__":
    main()
