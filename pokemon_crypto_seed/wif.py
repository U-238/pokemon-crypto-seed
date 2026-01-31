from typing import Optional

import base58

from pokemon_crypto_seed.hash import bitcoin_checksum


def bytes_to_wif(private_key: bytes, compressed_pubkey: Optional[bool] = False) -> str:
    if not isinstance(private_key, bytes):
        raise ValueError("Invalid private key - must be given as bytes")
    if len(private_key) != 32:
        raise ValueError("Invalid private key - must be 32 bytes")

    # Prepend 0x80 and optionally append 0x01 for compressed public keys
    _b = b"\x80" + private_key
    if compressed_pubkey:
        _b += b"\x01"

    # Append checksum
    _b = _b + bitcoin_checksum(_b)

    # Base58 encode
    return base58.b58encode(_b).decode('ascii')

def wif_to_bytes(private_key: str) -> bytes:
    # Base58 decode
    _b = base58.b58decode(private_key)
    if len(_b) != 37:
        raise ValueError("Invalid Wallet Input Format - bad length")

    # Separate and verify checksum
    _check = _b[-4:]
    _b = _b[0:-4]
    if _check != bitcoin_checksum(_b):
        raise ValueError("Invalid Wallet Input Format - checksum mismatch")

    # Return private key bytes
    return _b[1:]
