from poke_functions import get_pokemon, pokemon_dict, poke_report

pokemon = input("Pokemon: ").strip().lower()
if get_pokemon(pokemon):
    pokemon_info = pokemon_dict(pokemon)
    print(poke_report(pokemon_info))
else:
    print("Invalid input.")
    exit()