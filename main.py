"""
CipherX - Professional Encryption Tool
Entry point for the application
Author: Christopher (Cybersecurity Student & Web Developer)
"""

import sys
import os
from ui.app_ui import CipherXApp

def main():
    """Main entry point for the application"""
    try:
        app = CipherXApp()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()