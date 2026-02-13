import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import base64

def get_encryption_key():
    """Get encryption key from environment or use default"""
    from config import Config
    key = Config.ENCRYPTION_KEY
    # Ensure key is 32 bytes for AES-256
    return key.ljust(32)[:32].encode('utf-8')

def encrypt_password(password):
    """
    Encrypts a password using AES encryption.
    Replicates the CryptoJS.AES.encrypt behavior from the original app.
    
    Args:
        password: The plain text password
        
    Returns:
        The encrypted password as a base64 string
    """
    key = get_encryption_key()
    
    # Generate a random IV (Initialization Vector)
    iv = os.urandom(16)
    
    # Create cipher
    cipher = Cipher(
        algorithms.AES(key),
        modes.CBC(iv),
        backend=default_backend()
    )
    
    # Pad the password to be a multiple of 16 bytes
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(password.encode('utf-8')) + padder.finalize()
    
    # Encrypt
    encryptor = cipher.encryptor()
    encrypted = encryptor.update(padded_data) + encryptor.finalize()
    
    # Combine IV and encrypted data, then base64 encode
    result = base64.b64encode(iv + encrypted).decode('utf-8')
    return result

def decrypt_password(encrypted_password):
    """
    Decrypts an encrypted password using AES decryption.
    
    Args:
        encrypted_password: The encrypted password string
        
    Returns:
        The decrypted plain text password
    """
    key = get_encryption_key()
    
    # Decode from base64
    encrypted_data = base64.b64decode(encrypted_password)
    
    # Extract IV and encrypted content
    iv = encrypted_data[:16]
    encrypted_content = encrypted_data[16:]
    
    # Create cipher
    cipher = Cipher(
        algorithms.AES(key),
        modes.CBC(iv),
        backend=default_backend()
    )
    
    # Decrypt
    decryptor = cipher.decryptor()
    decrypted_padded = decryptor.update(encrypted_content) + decryptor.finalize()
    
    # Unpad
    unpadder = padding.PKCS7(128).unpadder()
    decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
    
    return decrypted.decode('utf-8')

def validate_password(input_password, stored_encrypted_password):
    """
    Validates a password by decrypting the stored password and comparing it.
    
    Args:
        input_password: The password to validate
        stored_encrypted_password: The encrypted password from database
        
    Returns:
        True if passwords match, False otherwise
    """
    try:
        decrypted = decrypt_password(stored_encrypted_password)
        return input_password == decrypted
    except Exception:
        return False

def generate_verification_token():
    """Generate a random verification token for email verification"""
    return secrets.token_hex(32)
