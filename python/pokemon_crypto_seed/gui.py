import tkinter as tk
from tkinter import messagebox, scrolledtext

from pokemon_crypto_seed import version
from pokemon_crypto_seed.key import CryptocurrencyKey
from pokemon_crypto_seed.pokemon import PokemonWalletGenerator


class PokemonWalletGeneratorGUI:
    def __init__(self, root):
        self.root = root
        root.title(f"Pokemon Wallet Generator v{version}")

        # --- INPUT SECTION ---
        tk.Label(root, text="Pokemon List (one per line, in a specific order):").grid(row=0, column=0, sticky="w")
        self.pokemon_text = scrolledtext.ScrolledText(root, width=40, height=10)
        self.pokemon_text.grid(row=1, column=0, padx=5, pady=5)

        tk.Label(root, text="Salt Phrase (case-sensitive):").grid(row=2, column=0, sticky="w")
        self.salt_entry = tk.Entry(root, width=40)
        self.salt_entry.grid(row=3, column=0, padx=5, pady=5)

        # --- OUTPUT SECTION ---
        output_frame = tk.LabelFrame(root, text="Generated Wallet")
        output_frame.grid(row=0, column=1, rowspan=6, padx=10, pady=5, sticky="ns")

        tk.Label(output_frame, text="Bitcoin Address:").grid(row=0, column=0, sticky="w")
        self.btc_address = tk.Entry(output_frame, width=50, state="readonly")
        self.btc_address.grid(row=1, column=0, padx=5, pady=2)

        tk.Label(output_frame, text="Bitcoin Wallet (WIF):").grid(row=2, column=0, sticky="w")
        self.btc_wif = tk.Entry(output_frame, width=50, state="readonly")
        self.btc_wif.grid(row=3, column=0, padx=5, pady=2)

        tk.Label(output_frame, text="Ethereum Address:").grid(row=4, column=0, sticky="w")
        self.eth_address = tk.Entry(output_frame, width=50, state="readonly")
        self.eth_address.grid(row=5, column=0, padx=5, pady=2)

        tk.Label(output_frame, text="Ethereum Private Key:").grid(row=6, column=0, sticky="w")
        self.eth_private_key = tk.Entry(output_frame, width=50, state="readonly")
        self.eth_private_key.grid(row=7, column=0, padx=5, pady=2)

        # --- BUTTONS ---
        button_frame = tk.Frame(root)
        button_frame.grid(row=4, column=0, pady=10)

        tk.Button(button_frame, text="Generate Wallet", command=self.generate_wallet).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Select Random Pokémon", command=self.select_random_pokemon).grid(row=0, column=1, padx=5)

    def generate_wallet(self):
        salt = self.salt_entry.get().strip()
        pokemon_list = [p.strip() for p in self.pokemon_text.get("1.0", tk.END).splitlines() if p.strip()]

        if not pokemon_list:
            messagebox.showerror("Error", "At least 17 Pokémon must be provided")
            return

        try:
            key: CryptocurrencyKey = PokemonWalletGenerator.bitcoin_keypair_from_pokemon_list(
                salt=salt,
                pokemon_list=pokemon_list
            )
        except PokemonWalletGenerator.InvalidPokemonError as e:
            messagebox.showerror("Invalid Pokémon", f"Invalid Pokémon: {e}")
            return
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        # Populate read-only fields
        self._set_readonly(self.btc_address, key.btc_address)
        self._set_readonly(self.btc_wif, key.btc_wif)
        self._set_readonly(self.eth_address, key.eth_address)
        self._set_readonly(self.eth_private_key, key.eth_private_key)

    def select_random_pokemon(self):
        pokemon_list = PokemonWalletGenerator.generate_random_pokemon_list()
        self.pokemon_text.delete("1.0", tk.END)
        self.pokemon_text.insert(tk.END, "\n".join(pokemon_list))

    def _set_readonly(self, widget, value):
        widget.config(state="normal")
        widget.delete(0, tk.END)
        widget.insert(0, value)
        widget.config(state="readonly")

    def mainloop(self):
        self.root.mainloop()

    @classmethod
    def main(cls):
        root = tk.Tk()
        app = cls(root)
        app.mainloop()


if __name__ == "__main__":
    PokemonWalletGeneratorGUI.main()
