import requests
import json

def get_pokemon(pokemon):
    pokedex = requests.get(f"https://pokeapi.co/api/v2/pokemon/?limit=1025")
    pokedex = pokedex.json()
    try:
        for item in pokedex["results"]:
            if pokemon in item["name"]:
                return True
    except Exception:
        return False


def pokemon_dict(pokemon):
    info = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon}/")
    info = info.json()
    
    try:
        type1 = (info["types"][0]["type"]["name"]).title() + ","
        type2 = (info["types"][1]["type"]["name"]).title()
    except (KeyError, IndexError):
        type1 = (info["types"][0]["type"]["name"]).title()
        type2 = ""
    
    pokemon_info = {"name": (info["name"]).title(), 
                    "id": info["id"], 
                    "type1": type1, 
                    "type2": type2}
    

    return pokemon_info

def poke_report(pokemon_info):
    return f"""

        ---------- Pokemon Report ----------
    Name: {pokemon_info.get("name")}
    ID: {pokemon_info.get("id")}
    Type(s): {pokemon_info.get("type1")} {pokemon_info.get("type2")}
        ------------------------------------

    """