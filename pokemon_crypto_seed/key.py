from cryptography.hazmat.primitives.asymmetric import ec
from eth_account import Account
from eth_account.signers.local import LocalAccount

from pokemon_crypto_seed.wif import bytes_to_wif, wif_to_bytes
from pokemon_crypto_seed.address import point_to_uncompressed_address, point_to_compressed_address


class CryptocurrencyKey:
    private_key: ec.EllipticCurvePrivateKey

    def __init__(self, private_key=None):
        if private_key is None:
            self.private_key = ec.generate_private_key(
                ec.SECP256K1()
            )
        else:
            if isinstance(private_key, ec.EllipticCurvePrivateKey):
                if private_key.curve.name != "secp256k1":
                    raise ValueError("Invalid curve for private key")
                self.private_key = private_key
            elif isinstance(private_key, int):
                self.private_key = ec.derive_private_key(private_key, ec.SECP256K1())
            elif isinstance(private_key, bytes):
                self.private_key = ec.derive_private_key(
                    int.from_bytes(private_key, "big"), ec.SECP256K1()
                )
            elif isinstance(private_key, str):
                self.private_key = ec.derive_private_key(
                    int.from_bytes(wif_to_bytes(private_key), "big"), ec.SECP256K1()
                )
            else:
                raise ValueError("Invalid format for private key")

    @property
    def public_key(self) -> ec.EllipticCurvePublicKey:
        return self.private_key.public_key()

    @property
    def x(self) -> int:
        return self.public_key.public_numbers().x

    @property
    def y(self) -> int:
        return self.public_key.public_numbers().y

    @property
    def btc_address(self) -> str:
        return point_to_compressed_address(self.x, self.y)

    @property
    def btc_address_legacy(self) -> str:
        return point_to_uncompressed_address(self.x, self.y)

    @property
    def btc_wif(self) -> str:
        return bytes_to_wif(self.private_key_bytes, compressed_pubkey=True)

    @property
    def btc_wif_legacy(self) -> str:
        return bytes_to_wif(self.private_key_bytes)

    @property
    def eth_address(self) -> str:
        account: LocalAccount = Account.from_key(self.private_key_hex)
        return account.address

    @property
    def eth_private_key(self) -> str:
        return self.private_key_hex

    @property
    def private_key_bytes(self) -> bytes:
        return self.private_key_int.to_bytes(32, "big")

    @property
    def private_key_hex(self) -> str:
        return self.private_key_int.to_bytes(32, "big").hex()

    @property
    def private_key_int(self) -> int:
        return self.private_key.private_numbers().private_value

    def __eq__(self, other) -> bool:
        if isinstance(other, self.__class__):
            return self.private_key_int == other.private_key_int
        else:
            return False
