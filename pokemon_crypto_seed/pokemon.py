import csv
import random
import hashlib
from pathlib import Path
from typing import Mapping

from pokemon_crypto_seed.key import CryptocurrencyKey


class PokemonWalletGenerator:
    class InvalidPokemonError(KeyError):
        pass

    @classmethod
    def get_pokemon_map(cls) -> Mapping[int, str]:
        pokemon_map_singleton = getattr(cls, "_pokemon_map_singleton", None)
        if not pokemon_map_singleton:
            list_file_path = Path(__file__).resolve().parent.joinpath("pokemon_list.csv")
            with open(list_file_path, "r", newline="") as list_file:
                reader = csv.reader(list_file)
                pokemon_map_singleton = dict([(int(row[0]), row[1]) for row in reader])
                cls._pokemon_map_singleton = pokemon_map_singleton
        return pokemon_map_singleton

    @classmethod
    def get_pokemon_reverse_map(cls) -> Mapping[str, int]:
        pokemon_reverse_map_singleton = getattr(cls, "_pokemon_reverse_map_singleton", None)
        if not pokemon_reverse_map_singleton:
            pokemon_reverse_map_singleton = dict([(v, k) for k, v in cls.get_pokemon_map().items()])
            cls._pokemon_reverse_map_singleton = pokemon_reverse_map_singleton
        return pokemon_reverse_map_singleton

    @classmethod
    def generate_random_pokemon_list(cls) -> list[str]:
        return random.sample(list(cls.get_pokemon_map().values()), 17)

    @classmethod
    def privkey_from_pokemon_number_list(cls, salt: str, pokemon_list: list[int]) -> bytes:
        if not isinstance(pokemon_list, list) or not all([isinstance(n, int) for n in pokemon_list]):
            raise ValueError("pokemon_list must be a list of integers")
        if not all([1 <= n <= 251 for n in pokemon_list]):
            raise ValueError("All items in pokemon_list must be between 1 and 251 inclusive")
        if len(pokemon_list) < 17:
            raise ValueError("pokemon_list must have at least 33 Pokemon")
        return hashlib.pbkdf2_hmac('sha256',
                                   bytes(pokemon_list),
                                   salt.encode('utf-8'),
                                   10_000_000)

    @classmethod
    def bitcoin_keypair_from_pokemon_list(cls, salt: str, pokemon_list: list[str]) -> CryptocurrencyKey:
        _reverse_map = cls.get_pokemon_reverse_map()
        try:
            _number_list = [_reverse_map[p] for p in pokemon_list]
        except KeyError as e:
            raise cls.InvalidPokemonError(e)
        privkey = cls.privkey_from_pokemon_number_list(salt, _number_list)
        return CryptocurrencyKey(privkey)



'''
PokemonWalletGenerator.bitcoin_keypair_from_pokemon_list(cls, salt: str, pokemon_list: list[str]) -> CryptocurrencyKey
PokemonWalletGenerator.generate_random_pokemon_list(cls) -> list[str]:
'''