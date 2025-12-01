import requests
from app.data.pokemon_gen1 import get_pokemon_list_static, MAX_GEN1_POKEMON

class PokeAPIService:
    """Service for interacting with PokeAPI.

    Uses a shared cache across all instances to optimize performance.
    """
    BASE_URL = "https://pokeapi.co/api/v2"
    _shared_cache = {}  # Class-level cache shared across all instances

    def __init__(self):
        # Use class-level cache for sharing across instances
        self._cache = PokeAPIService._shared_cache

    def get_pokemon_list(self, limit=MAX_GEN1_POKEMON, include_types=True):
        """Get Pokemon list from static data (instant load, no API calls!)."""
        # Use static data for Gen 1 Pokemon - INSTANT!
        if limit <= MAX_GEN1_POKEMON:
            return get_pokemon_list_static(limit)

        # Fallback to API for other generations (not needed for now)
        cache_key = f"list_{limit}_types_{include_types}"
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
                'url': item['url'],
                'types': []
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

    def filter_and_sort_pokemon(self, pokemon_list, search_query='', type_filter='', sort_by='id'):
        """Filter and sort Pokemon list based on criteria.

        Args:
            pokemon_list: List of Pokemon dictionaries
            search_query: Search string to filter by name
            type_filter: Type to filter by
            sort_by: Sort criteria ('id', 'name', 'name_desc')

        Returns:
            Filtered and sorted list of Pokemon
        """
        filtered_list = pokemon_list.copy()

        # Apply search filter
        if search_query:
            search_query = search_query.lower()
            filtered_list = [p for p in filtered_list if search_query in p['name'].lower()]

        # Apply type filter
        if type_filter and type_filter != 'all':
            filtered_list = [p for p in filtered_list if type_filter in p['types']]

        # Apply sorting
        if sort_by == 'name':
            filtered_list = sorted(filtered_list, key=lambda p: p['name'])
        elif sort_by == 'name_desc':
            filtered_list = sorted(filtered_list, key=lambda p: p['name'], reverse=True)
        # Default is by ID (already sorted in original list)

        return filtered_list
