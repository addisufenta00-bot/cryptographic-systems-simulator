"""
=============================================================================
Injibara University - Department of Information Systems
Course: Information System Security (ISS)
Practical Assignment: Cryptography & Security Demonstration
Topics:
  1. Hashing (MD5, SHA-256) - Integrity Verification
  2. Symmetric Encryption (AES-256) - Confidentiality
  3. Asymmetric Encryption (RSA-2048) - Key Exchange & Secure Communication
=============================================================================
"""

import hashlib
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


# =============================================================================
# 1. HASHING DEMONSTRATION (MD5 & SHA-256)
# =============================================================================
def run_hashing_demo():
    print("\n" + "=" * 65)
    print("  [PART 1: HASHING & DATA INTEGRITY (MD5 vs SHA-256)]")
    print("=" * 65)
    
    sample_text = "Student Record: Name=Abebe, Grade=A+, Dept=IS"
    print(f"[*] Original Plaintext: \"{sample_text}\"\n")
    
    # MD5 (128-bit / 32 hex chars)
    md5_digest = hashlib.md5(sample_text.encode('utf-8')).hexdigest()
    print(f"[-] MD5 Hash     (128-bit): {md5_digest}")
    
    # SHA-256 (256-bit / 64 hex chars)
    sha256_digest = hashlib.sha256(sample_text.encode('utf-8')).hexdigest()
    print(f"[+] SHA-256 Hash (256-bit): {sha256_digest}\n")
    
    # Integrity Check Demonstration (Tamper Detection)
    print("[*] Testing Integrity Verification:")
    received_unaltered = "Student Record: Name=Abebe, Grade=A+, Dept=IS"
    received_tampered  = "Student Record: Name=Abebe, Grade=F, Dept=IS"  # altered!
    
    hash_unaltered = hashlib.sha256(received_unaltered.encode('utf-8')).hexdigest()
    hash_tampered  = hashlib.sha256(received_tampered.encode('utf-8')).hexdigest()
    
    if hash_unaltered == sha256_digest:
        print("    [PASS] Original data match: Integrity INTACT! (No modification)")
    
    if hash_tampered != sha256_digest:
        print("    [ALERT] Altered data detected! (Hash mismatch - Data was tampered!)")


# =============================================================================
# 2. SYMMETRIC ENCRYPTION DEMONSTRATION (AES-256 CBC)
# =============================================================================
def run_aes_demo():
    print("\n" + "=" * 65)
    print("  [PART 2: SYMMETRIC ENCRYPTION (AES-256 CBC MODE)]")
    print("=" * 65)
    
    # 256-bit key (32 bytes)
    secret_key = get_random_bytes(32)
    plaintext = "Confidential Bank Transaction: Transfer 50,000 ETB to Account 10002345"
    print(f"[*] Original Message : {plaintext}")
    print(f"[*] Secret Key (Hex) : {secret_key.hex()[:32]}... (Shared secret)")
    
    # --- ENCRYPTION ---
    cipher = AES.new(secret_key, AES.MODE_CBC)
    iv = cipher.iv  # 16-byte initialization vector
    padded_data = pad(plaintext.encode('utf-8'), AES.block_size)
    ciphertext = cipher.encrypt(padded_data)
    
    print(f"[+] IV (Init Vector) : {iv.hex()}")
    print(f"[+] Encrypted Cipher : {ciphertext.hex()[:60]}... [SECURED]")
    
    # --- DECRYPTION ---
    decrypt_cipher = AES.new(secret_key, AES.MODE_CBC, iv=iv)
    decrypted_padded = decrypt_cipher.decrypt(ciphertext)
    decrypted_plaintext = unpad(decrypted_padded, AES.block_size).decode('utf-8')
    
    print(f"[✓] Decrypted Message: {decrypted_plaintext}")
    assert decrypted_plaintext == plaintext, "Decryption mismatch!"


# =============================================================================
# 3. ASYMMETRIC ENCRYPTION DEMONSTRATION (RSA-2048)
# =============================================================================
def run_rsa_demo():
    print("\n" + "=" * 65)
    print("  [PART 3: ASYMMETRIC ENCRYPTION (RSA-2048 PUBLIC/PRIVATE KEY)]")
    print("=" * 65)
    
    print("[*] Generating 2048-bit RSA Key Pair (Please wait a second)...")
    rsa_key = RSA.generate(2048)
    private_key = rsa_key
    public_key = rsa_key.publickey()
    
    print("    [✓] Public Key  : (Shared openly - used to ENCRYPT)")
    print("    [✓] Private Key : (Kept secret - used to DECRYPT)")
    
    secret_message = "University Top Secret: Final Exam Answer Key 2019 E.C."
    print(f"\n[*] Original Secret Message: \"{secret_message}\"")
    
    # --- ENCRYPT WITH PUBLIC KEY ---
    cipher_rsa = PKCS1_OAEP.new(public_key)
    encrypted_bytes = cipher_rsa.encrypt(secret_message.encode('utf-8'))
    print(f"[+] Encrypted with Public Key: {encrypted_bytes.hex()[:60]}... [SECURE]")
    
    # --- DECRYPT WITH PRIVATE KEY ---
    decipher_rsa = PKCS1_OAEP.new(private_key)
    decrypted_bytes = decipher_rsa.decrypt(encrypted_bytes)
    decrypted_text = decrypted_bytes.decode('utf-8')
    
    print(f"[✓] Decrypted with Private Key: \"{decrypted_text}\"")
    assert decrypted_text == secret_message, "RSA Decryption mismatch!"


# =============================================================================
# MAIN EXECUTION
# =============================================================================
if __name__ == "__main__":
    print("\n" + "#" * 65)
    print("#  INJIBARA UNIVERSITY - INFORMATION SYSTEM SECURITY LAB DEMO   #")
    print("#" * 65)
    
    run_hashing_demo()
    run_aes_demo()
    run_rsa_demo()
    
    print("\n" + "=" * 65)
    print("  ALL TESTS COMPLETED SUCCESSFULLY! (NO ERRORS DETECTED)")
    print("=" * 65 + "\n")
    
    # Keeps the window open so it doesn't close immediately when double-clicked!
    input("\n>>> ስራው ተጠናቋል! ይህ ስክሪን እንዳይጠፋ ቆሟል። ለመውጣት በኪቦርድዎ ENTER ይጫኑ (Press Enter to Exit)... ")

