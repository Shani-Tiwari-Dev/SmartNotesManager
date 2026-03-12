def encrypt(text):
    # Simple Caesar cipher shift by 3
    return ''.join(chr(ord(c) + 3) for c in text)

def decrypt(text):
    return ''.join(chr(ord(c) - 3) for c in text)