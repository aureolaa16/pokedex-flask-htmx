import requests

class PokeAPIService:
    BASE_URL = "https://pokeapi.co/api/v2"

    def __init__(self):
        self._cache = {}

    def get_pokemon_list(self, limit=151):
        """Fetch list of first N Pokémon from PokeAPI."""
        cache_key = f"list_{limit}"
        if cache_key in self._cache:
            return self._cache[cache_key]

        url = f"{self.BASE_URL}/pokemon?limit={limit}"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()
        pokemon_list = []

        for idx, item in enumerate(data['results'], start=1):
            pokemon_list.append({
                'id': idx,
                'name': item['name'],
                'url': item['url']
            })

        self._cache[cache_key] = pokemon_list
        return pokemon_list
