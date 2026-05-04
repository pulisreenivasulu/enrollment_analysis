#!/usr/bin/env python
"""
Production Deployment Script for Panel Data Enrollment Analysis System
Hosts the Streamlit application for external access

Usage:
    python deploy_production.py [--host 0.0.0.0] [--port 8501] [--debug]

For production on cloud platforms (AWS, Heroku, Azure, Google Cloud):
    streamlit run app_dashboard.py --server.headless true --server.port $PORT --server.address 0.0.0.0
"""

import subprocess
import sys
import argparse
import os

def deploy_production(host='0.0.0.0', port=8501, debug=False):
    """
    Deploy the Streamlit application for production
    
    Args:
        host (str): Host address (0.0.0.0 for external access)
        port (int): Port number
        debug (bool): Enable debug logging
    """
    
    # Ensure we're in the right directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Build streamlit command
    cmd = [
        sys.executable,
        '-m', 'streamlit', 'run',
        'app_dashboard.py',
        '--server.headless', 'true',
        '--server.port', str(port),
        '--server.address', host,
        '--server.enableCORS', 'true',
        '--client.showErrorDetails', 'true',
    ]
    
    if debug:
        cmd.extend(['--logger.level', 'debug'])
        print(f"🚀 Starting application in DEBUG mode...")
    else:
        print(f"🚀 Starting application in PRODUCTION mode...")
    
    print(f"📍 Host: {host}")
    print(f"📍 Port: {port}")
    print(f"🌐 Access at: http://{host}:{port}")
    print("-" * 50)
    
    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
        sys.exit(0)
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='Deploy Panel Data Enrollment Analysis System for production'
    )
    parser.add_argument(
        '--host',
        type=str,
        default='0.0.0.0',
        help='Host address (default: 0.0.0.0 for external access)'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=8501,
        help='Port number (default: 8501)'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug logging'
    )
    
    args = parser.parse_args()
    
    deploy_production(
        host=args.host,
        port=args.port,
        debug=args.debug
    )
