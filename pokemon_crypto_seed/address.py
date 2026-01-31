import base58

from pokemon_crypto_seed.hash import sha256_hash, ripemd160_hash, bitcoin_checksum


def point_to_compressed_address(x: int, y: int) -> str:
    # Serialize public key
    _bx = x.to_bytes(32, "big")
    _by = b"\x02" if (y % 2) == 0 else b"\x03"
    _b = _by + _bx

    # Hash public key
    sha256_hash(_b)
    _b = ripemd160_hash(sha256_hash(_b))

    # Prepend network ID
    _b = b"\x00" + _b

    # Append checksum
    _b = _b + bitcoin_checksum(_b)

    # Base58 encode
    return base58.b58encode(_b).decode("ascii")

def point_to_uncompressed_address(x: int, y: int) -> str:
    # Serialize public key
    _bx = x.to_bytes(32, "big")
    _by = y.to_bytes(32, "big")
    _b = b"\x04" + _bx + _by

    # Hash public key
    _b = ripemd160_hash(sha256_hash(_b))

    # Prepend network ID
    _b = b"\x00" + _b

    # Append checksum
    _b = _b + bitcoin_checksum(_b)

    # Base58 encode
    return base58.b58encode(_b).decode("ascii")
