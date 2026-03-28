"""
Core encryption and decryption functionality
Uses Fernet (AES-based encryption) for secure cryptography
"""

import os
from cryptography.fernet import Fernet, InvalidToken
from core.hashing import generate_key


def encrypt_text(message, password):
    """
    Encrypt a text message using a password
    
    Args:
        message (str): The message to encrypt
        password (str): Password for encryption
        
    Returns:
        str: Encrypted message as base64 string
        
    Raises:
        ValueError: If message is empty
        Exception: If encryption fails
    """
    if not message:
        raise ValueError("Message cannot be empty")
    
    if not password:
        raise ValueError("Password cannot be empty")
    
    try:
        # Generate Fernet key from password
        key = generate_key(password)
        fernet = Fernet(key)
        
        # Encrypt the message
        encrypted = fernet.encrypt(message.encode('utf-8'))
        
        return encrypted.decode('utf-8')
    except Exception as e:
        raise Exception(f"Encryption failed: {str(e)}")


def decrypt_text(encrypted_message, password):
    """
    Decrypt a text message using a password
    
    Args:
        encrypted_message (str): The encrypted message (base64 string)
        password (str): Password for decryption
        
    Returns:
        str: Decrypted message
        
    Raises:
        ValueError: If inputs are invalid
        InvalidToken: If password is incorrect
        Exception: If decryption fails
    """
    if not encrypted_message:
        raise ValueError("Encrypted message cannot be empty")
    
    if not password:
        raise ValueError("Password cannot be empty")
    
    try:
        # Generate Fernet key from password
        key = generate_key(password)
        fernet = Fernet(key)
        
        # Decrypt the message
        decrypted = fernet.decrypt(encrypted_message.encode('utf-8'))
        
        return decrypted.decode('utf-8')
    except InvalidToken:
        raise InvalidToken("Invalid password or corrupted data")
    except Exception as e:
        raise Exception(f"Decryption failed: {str(e)}")


def encrypt_file(file_path, password):
    """
    Encrypt a file using a password
    
    Args:
        file_path (str): Path to the file to encrypt
        password (str): Password for encryption
        
    Returns:
        str: Path to the encrypted file
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If inputs are invalid
        Exception: If encryption fails
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not password:
        raise ValueError("Password cannot be empty")
    
    try:
        # Generate Fernet key from password
        key = generate_key(password)
        fernet = Fernet(key)
        
        # Read the file
        with open(file_path, 'rb') as file:
            file_data = file.read()
        
        # Encrypt the data
        encrypted_data = fernet.encrypt(file_data)
        
        # Save encrypted file with .enc extension
        encrypted_path = file_path + '.enc'
        with open(encrypted_path, 'wb') as file:
            file.write(encrypted_data)
        
        return encrypted_path
    except Exception as e:
        raise Exception(f"File encryption failed: {str(e)}")


def decrypt_file(encrypted_path, password):
    """
    Decrypt a file using a password
    
    Args:
        encrypted_path (str): Path to the encrypted file
        password (str): Password for decryption
        
    Returns:
        str: Path to the decrypted file
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If inputs are invalid
        InvalidToken: If password is incorrect
        Exception: If decryption fails
    """
    if not os.path.exists(encrypted_path):
        raise FileNotFoundError(f"File not found: {encrypted_path}")
    
    if not password:
        raise ValueError("Password cannot be empty")
    
    try:
        # Generate Fernet key from password
        key = generate_key(password)
        fernet = Fernet(key)
        
        # Read the encrypted file
        with open(encrypted_path, 'rb') as file:
            encrypted_data = file.read()
        
        # Decrypt the data
        decrypted_data = fernet.decrypt(encrypted_data)
        
        # Remove .enc extension if present
        if encrypted_path.endswith('.enc'):
            decrypted_path = encrypted_path[:-4]
        else:
            decrypted_path = encrypted_path + '.dec'
        
        # Save decrypted file
        with open(decrypted_path, 'wb') as file:
            file.write(decrypted_data)
        
        return decrypted_path
    except InvalidToken:
        raise InvalidToken("Invalid password or corrupted file")
    except Exception as e:
        raise Exception(f"File decryption failed: {str(e)}")