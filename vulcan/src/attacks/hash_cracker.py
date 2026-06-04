"""
Hash Cracker module
"""
import hashlib
from typing import Optional

class HashCracker:
    """Advanced Hash Cracker."""

    @staticmethod
    def identify_hash(hash_string: str) -> str:
        """Identifies hash type by length."""
        hash_patterns = {
            32: 'md5',
            40: 'sha1',
            64: 'sha256',
            56: 'sha224',
            96: 'sha384',
            128: 'sha512',
            8: 'crc32'
        }
        return hash_patterns.get(len(hash_string), 'unknown')

    @staticmethod
    def advanced_hash(password: str, algorithm: str = 'md5', salt: Optional[str] = None, iterations: int = 1) -> str:
        """Generates hash with optional salt and iterations."""
        if salt:
            password = salt + password
            
        algo = algorithm.lower()
        
        for _ in range(iterations):
            if algo == 'md5':
                password = hashlib.md5(password.encode()).hexdigest()
            elif algo == 'sha1':
                password = hashlib.sha1(password.encode()).hexdigest()
            elif algo == 'sha256':
                password = hashlib.sha256(password.encode()).hexdigest()
            elif algo == 'sha512':
                password = hashlib.sha512(password.encode()).hexdigest()
            elif algo == 'ntlm':
                password = hashlib.new('md4', password.encode('utf-16le')).hexdigest()
                
        return password
