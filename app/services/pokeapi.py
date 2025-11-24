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

    def get_pokemon_details(self, pokemon_id):
        """Fetch detailed information for a specific Pokémon."""
        cache_key = f"details_{pokemon_id}"
        if cache_key in self._cache:
            return self._cache[cache_key]

        url = f"{self.BASE_URL}/pokemon/{pokemon_id}"
        response = requests.get(url)
        response.raise_for_status()

        data = response.json()

        details = {
            'id': data['id'],
            'name': data['name'],
            'types': [t['type']['name'] for t in data['types']],
            'stats': {
                stat['stat']['name']: stat['base_stat']
                for stat in data['stats']
            },
            'abilities': [
                ability['ability']['name']
                for ability in data['abilities']
            ],
            'sprite': data['sprites']['front_default'],
            'height': data['height'],
            'weight': data['weight']
        }

        self._cache[cache_key] = details
        return details
