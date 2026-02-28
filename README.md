# Pokémon-based Cryptocurrency Wallet Generator

## Python version

Build and run using PDM:

```
pdm run gui
```

## JavaScript version

Open the file `js/pokemon_crypto_see.html` in a browser, or access it at https://u-238.github.io/pokemon-crypto-seed/

## Derivation Method

1. Select 17 Pokémon, in a specific order, from the set of Pokémon from generations 1 and 2,
   i.e. the set of Pokémon from Bulbasaur to Celebi inclusive.

2. Construct a byte array where each byte is the National Pokédex number for each Pokémon in the list from step 1.
   For example, if the first four Pokémon are Farfetch'd (83 / 0x53), Charizard (6 / 0x06), Mewtwo (150 / 0x96),
   and Espeon (196, 0xC4), the byte array will start with 0x530696C4.

3. Pass the byte array to PBKDF2 using SHA256 hashing, 10,000,000 iterations, and a salt chosen by the user.

4. Use the result of step 3 as the SECP256K1 private key for your Bitcoin or Ethereum wallet.

The keys derived using this method can be reproduced by anyone having knowledge of the
17 Pokémon (in a specified order) and salt.

## Notes

Why 17? The number of possible combinations of 17 Pokémon selected from a set of 251, in a specific order, 
is `251! / (251 - 17)!` (approx. 3.58e+40), which exceeds the possible number of combinations for a
128-bit key, `2 ** 128` (approx 3.40e+38).
