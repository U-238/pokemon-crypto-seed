import hashlib


def sha256_hash(b: bytes) -> bytes:
    return hashlib.sha256(b).digest()

def ripemd160_hash(b: bytes) -> bytes:
    ripemd160 = hashlib.new("ripemd160")
    ripemd160.update(b)
    return ripemd160.digest()

def bitcoin_checksum(b: bytes) -> bytes:
    return sha256_hash(sha256_hash(b))[0:4]
