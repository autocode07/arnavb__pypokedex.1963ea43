from functools import lru_cache

import requests

from pypokedex.exceptions import PyPokedexError, PyPokedexHTTPError
from pypokedex.pokemon import Pokemon

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2/pokemon"


@lru_cache(maxsize=None)
def get(**kwargs) -> Pokemon:
    """TODO: Implement this function"""
    # Extract the identifier from kwargs
    pokemon_identifier = None
    
    if 'name' in kwargs:
        pokemon_identifier = kwargs['name']
    elif 'id' in kwargs:
        pokemon_identifier = kwargs['id']
    elif len(kwargs) == 1:
        # If there's only one kwarg, use its value as the identifier
        pokemon_identifier = list(kwargs.values())[0]
    else:
        raise PyPokedexError("Must provide either 'name' or 'id' parameter")
    
    # Construct the URL
    url = f"{POKEAPI_BASE_URL}/{pokemon_identifier}"
    
    try:
        # Make the HTTP request
        response = requests.get(url)
        response.raise_for_status()
        
        # Parse the JSON response
        pokemon_data = response.json()
        
        # Create and return Pokemon object
        return Pokemon(pokemon_data)
        
    except requests.exceptions.RequestException as e:
        raise PyPokedexHTTPError(f"HTTP error occurred: {e}")
