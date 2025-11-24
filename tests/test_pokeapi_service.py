import pytest
from app.services.pokeapi import PokeAPIService

def test_get_pokemon_list_returns_151_pokemon():
    service = PokeAPIService()
    pokemon_list = service.get_pokemon_list(limit=151)

    assert len(pokemon_list) == 151
    assert pokemon_list[0]['name'] == 'bulbasaur'
    assert pokemon_list[0]['id'] == 1
    assert 'url' in pokemon_list[0]
