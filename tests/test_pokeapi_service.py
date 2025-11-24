import pytest
from app.services.pokeapi import PokeAPIService

def test_get_pokemon_list_returns_151_pokemon():
    service = PokeAPIService()
    pokemon_list = service.get_pokemon_list(limit=151)

    assert len(pokemon_list) == 151
    assert pokemon_list[0]['name'] == 'bulbasaur'
    assert pokemon_list[0]['id'] == 1
    assert 'url' in pokemon_list[0]

def test_get_pokemon_details_returns_complete_data():
    service = PokeAPIService()
    details = service.get_pokemon_details(1)

    assert details['id'] == 1
    assert details['name'] == 'bulbasaur'
    assert 'types' in details
    assert 'stats' in details
    assert 'abilities' in details
    assert 'sprite' in details
    assert len(details['stats']) == 6
