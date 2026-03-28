"""
Helper functions for CipherX application
"""

import tkinter as tk
from tkinter import messagebox
import logging
import os
from datetime import datetime


def copy_to_clipboard(root, text):
    """
    Copy text to clipboard
    
    Args:
        root: Tkinter root window
        text (str): Text to copy
    """
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()


def validate_input(text, min_length=1, max_length=None):
    """
    Validate input text
    
    Args:
        text (str): Text to validate
        min_length (int): Minimum allowed length
        max_length (int): Maximum allowed length
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not text:
        return False, "Input cannot be empty"
    
    if len(text) < min_length:
        return False, f"Input must be at least {min_length} characters"
    
    if max_length and len(text) > max_length:
        return False, f"Input cannot exceed {max_length} characters"
    
    return True, ""


def show_error(parent, title, message):
    """
    Show error message dialog
    
    Args:
        parent: Parent window
        title (str): Dialog title
        message (str): Error message
    """
    messagebox.showerror(title, message, parent=parent)


def show_info(parent, title, message):
    """
    Show info message dialog
    
    Args:
        parent: Parent window
        title (str): Dialog title
        message (str): Info message
    """
    messagebox.showinfo(title, message, parent=parent)


def setup_logger():
    """
    Setup logging for the application
    
    Returns:
        logging.Logger: Configured logger
    """
    # Create logs directory if it doesn't exist
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Configure logger
    logger = logging.getLogger("CipherX")
    logger.setLevel(logging.INFO)
    
    # File handler
    log_file = os.path.join(log_dir, f"cipherx_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Formatter
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


def get_file_size(file_path):
    """
    Get file size in human-readable format
    
    Args:
        file_path (str): Path to file
        
    Returns:
        str: Human-readable file size
    """
    if not os.path.exists(file_path):
        return "File not found"
    
    size = os.path.getsize(file_path)
    
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    
    return f"{size:.2f} TB"


def sanitize_filename(filename):
    """
    Sanitize filename by removing invalid characters
    
    Args:
        filename (str): Original filename
        
    Returns:
        str: Sanitized filename
    """
    # Remove invalid characters for Windows/Linux filenames
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    
    return filename