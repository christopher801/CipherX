# Changelog

All notable changes to the CipherX project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Batch file encryption support (planned)
- Drag and drop file upload (planned)
- Key file authentication (planned)
- Dark/light theme toggle (planned)
- Multi-language support (planned)

### Fixed
- None yet

### Changed
- None yet

### Security
- None yet

---

## [1.0.0] - 2026-03-27

### 🎉 Initial Release

This is the first stable release of CipherX, a professional encryption tool with modern GUI interface.

### Added

#### Core Features
- **Text Encryption/Decryption**
  - Secure encryption of text messages using Fernet (AES-256)
  - Password-based key generation with SHA-256
  - Support for any text length
  - Real-time encryption/decryption

- **File Encryption/Decryption**
  - Encrypt any file type (documents, images, videos, etc.)
  - Automatic file extension handling (`.enc` for encrypted files)
  - Preserves original file structure
  - Progress indicators for file operations

- **Password Management**
  - Password strength indicator with real-time feedback
  - Strength categories: Weak, Medium, Strong
  - Password visibility toggle (show/hide)
  - Empty password validation

- **GUI Interface**
  - Modern dark theme with `#0f172a` background
  - Responsive layout (600x500 base window, resizable)
  - Color-coded buttons:
    - 🟢 Green: Encryption operations
    - 🟠 Orange: Decryption operations
    - 🔵 Blue: Utility functions (copy)
    - 🟣 Purple: Save operations
    - ⚪ Gray: Clear operations
  - Scrolled text areas for input/output
  - Status bar with timestamped messages
  - Keyboard shortcuts (Ctrl+C, Ctrl+L)

#### Utility Functions
- **Clipboard Integration**
  - One-click copy to clipboard
  - Ctrl+C shortcut for copying
  - Success confirmation messages

- **File Operations**
  - Save output to file dialog
  - File picker for encryption/decryption
  - Automatic file type filtering

- **Logging System**
  - Comprehensive activity logging
  - Log files in `logs/` directory
  - Daily log rotation (`cipherx_YYYYMMDD.log`)
  - No sensitive data logged
  - Timestamp format: `YYYY-MM-DD HH:MM:SS`

#### Security Features
- **Encryption Standards**
  - AES-256 encryption via Fernet library
  - SHA-256 password hashing
  - Base64 encoding for key compatibility
  - No plain text password storage

- **Error Handling**
  - Input validation for empty fields
  - Wrong password detection with generic messages
  - File not found handling
  - Corrupted data detection
  - No sensitive information in error messages

- **Code Security**
  - Secure key derivation
  - Memory-safe operations
  - Exception handling without leakage
  - Input sanitization

#### Documentation
- Comprehensive README.md with:
  - Installation instructions
  - Usage guide
  - Security architecture explanation
  - Project structure
  - Testing instructions
  - License information
- Quick test script (`quick_test.py`)
- This changelog
- Contributing guidelines

### Technical Details

**Dependencies:**
- Python 3.7+
- cryptography >= 42.0.0
- tkinter (included with Python)
