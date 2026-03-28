"""
Password hashing and key generation functionality
Uses SHA-256 and base64 encoding for Fernet key derivation
"""

import hashlib
import base64


def generate_key(password):
    """
    Generate a Fernet-compatible key from a password
    
    Args:
        password (str): User password
        
    Returns:
        bytes: Fernet-compatible key (base64 encoded)
    """
    # Convert password to bytes and hash with SHA-256
    password_bytes = password.encode('utf-8')
    sha256_hash = hashlib.sha256(password_bytes).digest()
    
    # Fernet requires base64 encoded 32-byte key
    # SHA-256 gives us exactly 32 bytes, perfect for Fernet
    fernet_key = base64.urlsafe_b64encode(sha256_hash)
    
    return fernet_key


def check_password_strength(password):
    """
    Check password strength and return metrics
    
    Args:
        password (str): Password to check
        
    Returns:
        dict: Dictionary with strength score and feedback
    """
    score = 0
    feedback = []
    
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")
    
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters")
    
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters")
    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers")
    
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        score += 1
    else:
        feedback.append("Add special characters")
    
    # Determine strength level
    if score <= 2:
        strength = "Weak"
        color = "#ef4444"  # Red
    elif score <= 4:
        strength = "Medium"
        color = "#f59e0b"  # Orange
    else:
        strength = "Strong"
        color = "#10b981"  # Green
    
    return {
        'score': score,
        'strength': strength,
        'color': color,
        'feedback': feedback
    }