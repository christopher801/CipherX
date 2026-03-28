# CipherX 🔐

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Security](https://img.shields.io/badge/security-AES%20256-red.svg)](https://cryptography.io/)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)]()

</div>

<p align="center">
  <strong>Professional-Grade Encryption Tool with Modern GUI Interface</strong><br>
  Secure your sensitive data with military-grade AES-256 encryption
</p>

---

## 📋 Table of Contents

- [About The Project](#-about-the-project)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Usage Guide](#-usage-guide)
- [Security Architecture](#-security-architecture)
- [Project Structure](#-project-structure)
- [Testing](#-testing)
- [Contributing](#-contributing)
- [License](#-license)
- [Disclaimer](#-disclaimer)
- [Contact](#-contact)

---

## 🎯 About The Project

**CipherX** is a professional cybersecurity application that provides robust encryption and decryption capabilities for both text and files. Built with security best practices in mind, it uses industry-standard AES-256 encryption via the Fernet library to ensure your data remains confidential.

### Why CipherX?
- **No data collection** - Everything happens locally on your machine
- **Open source** - Full transparency, audit the code yourself
- **Professional grade** - Same encryption standards used by governments and enterprises
- **User friendly** - Modern GUI that doesn't compromise on security

---

## ✨ Features

### Core Features
- 🔒 **Text Encryption/Decryption** - Secure any text message with a password
- 📁 **File Encryption/Decryption** - Encrypt any file type (images, documents, videos)
- 🔐 **Password-Based Key Generation** - SHA-256 hashing with base64 encoding for Fernet keys
- 🎨 **Modern Dark Theme GUI** - Professional interface with responsive design
- 📂 **File Picker** - Easy file selection for encryption/decryption operations
- 📊 **Status Messages** - Real-time feedback on all operations

### Advanced Features
- 💪 **Password Strength Indicator** - Real-time password strength analysis (Weak/Medium/Strong)
- 📋 **Copy to Clipboard** - Quick output copying with Ctrl+C shortcut
- 💾 **Save Output** - Save encrypted/decrypted text to files
- 📝 **Activity Logging** - Comprehensive logging system in `logs/` directory
- ⌨️ **Keyboard Shortcuts** - Ctrl+C (copy), Ctrl+L (clear fields)
- 🧹 **Clear Fields** - One-click cleanup of all input fields

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.7+** | Core programming language |
| **Cryptography (Fernet)** | AES-128-CBC encryption in CBC mode |
| **hashlib** | SHA-256 for password hashing |
| **Tkinter** | Modern GUI framework |

---

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step-by-Step Installation

```bash
# 1. Clone the repository
git clone https://github.com/christopher801/CipherX.git
cd CipherX

# 2. Create virtual environment (recommended)
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install cryptography

# 5. Run the application
python main.py