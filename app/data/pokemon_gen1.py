# Primera generación de Pokémon (1-151) con nombres y tipos
# Datos precargados para mejor performance - Sin llamadas a API

# Constantes
MAX_GEN1_POKEMON = 151

# Todos los tipos de Pokémon en orden alfabético
ALL_POKEMON_TYPES = [
    'bug', 'dragon', 'electric', 'fairy', 'fighting', 'fire', 'flying',
    'ghost', 'grass', 'ground', 'ice', 'normal', 'poison', 'psychic',
    'rock', 'steel', 'water'
]

POKEMON_GEN1_NAMES = [
    'bulbasaur', 'ivysaur', 'venusaur', 'charmander', 'charmeleon', 'charizard',
    'squirtle', 'wartortle', 'blastoise', 'caterpie', 'metapod', 'butterfree',
    'weedle', 'kakuna', 'beedrill', 'pidgey', 'pidgeotto', 'pidgeot',
    'rattata', 'raticate', 'spearow', 'fearow', 'ekans', 'arbok',
    'pikachu', 'raichu', 'sandshrew', 'sandslash', 'nidoran-f', 'nidorina',
    'nidoqueen', 'nidoran-m', 'nidorino', 'nidoking', 'clefairy', 'clefable',
    'vulpix', 'ninetales', 'jigglypuff', 'wigglytuff', 'zubat', 'golbat',
    'oddish', 'gloom', 'vileplume', 'paras', 'parasect', 'venonat', 'venomoth',
    'diglett', 'dugtrio', 'meowth', 'persian', 'psyduck', 'golduck',
    'mankey', 'primeape', 'growlithe', 'arcanine', 'poliwag', 'poliwhirl',
    'poliwrath', 'abra', 'kadabra', 'alakazam', 'machop', 'machoke', 'machamp',
    'bellsprout', 'weepinbell', 'victreebel', 'tentacool', 'tentacruel',
    'geodude', 'graveler', 'golem', 'ponyta', 'rapidash', 'slowpoke', 'slowbro',
    'magnemite', 'magneton', 'farfetchd', 'doduo', 'dodrio', 'seel', 'dewgong',
    'grimer', 'muk', 'shellder', 'cloyster', 'gastly', 'haunter', 'gengar',
    'onix', 'drowzee', 'hypno', 'krabby', 'kingler', 'voltorb', 'electrode',
    'exeggcute', 'exeggutor', 'cubone', 'marowak', 'hitmonlee', 'hitmonchan',
    'lickitung', 'koffing', 'weezing', 'rhyhorn', 'rhydon', 'chansey',
    'tangela', 'kangaskhan', 'horsea', 'seadra', 'goldeen', 'seaking',
    'staryu', 'starmie', 'mr-mime', 'scyther', 'jynx', 'electabuzz',
    'magmar', 'pinsir', 'tauros', 'magikarp', 'gyarados', 'lapras',
    'ditto', 'eevee', 'vaporeon', 'jolteon', 'flareon', 'porygon',
    'omanyte', 'omastar', 'kabuto', 'kabutops', 'aerodactyl', 'snorlax',
    'articuno', 'zapdos', 'moltres', 'dratini', 'dragonair', 'dragonite',
    'mewtwo', 'mew'
]

POKEMON_GEN1_TYPES = {
    1: ['grass', 'poison'], 2: ['grass', 'poison'], 3: ['grass', 'poison'],
    4: ['fire'], 5: ['fire'], 6: ['fire', 'flying'],
    7: ['water'], 8: ['water'], 9: ['water'],
    10: ['bug'], 11: ['bug'], 12: ['bug', 'flying'],
    13: ['bug', 'poison'], 14: ['bug', 'poison'], 15: ['bug', 'poison'],
    16: ['normal', 'flying'], 17: ['normal', 'flying'], 18: ['normal', 'flying'],
    19: ['normal'], 20: ['normal'],
    21: ['normal', 'flying'], 22: ['normal', 'flying'],
    23: ['poison'], 24: ['poison'],
    25: ['electric'], 26: ['electric'],
    27: ['ground'], 28: ['ground'],
    29: ['poison'], 30: ['poison'], 31: ['poison', 'ground'],
    32: ['poison'], 33: ['poison'], 34: ['poison', 'ground'],
    35: ['fairy'], 36: ['fairy'],
    37: ['fire'], 38: ['fire'],
    39: ['normal', 'fairy'], 40: ['normal', 'fairy'],
    41: ['poison', 'flying'], 42: ['poison', 'flying'],
    43: ['grass', 'poison'], 44: ['grass', 'poison'], 45: ['grass', 'poison'],
    46: ['bug', 'grass'], 47: ['bug', 'grass'],
    48: ['bug', 'poison'], 49: ['bug', 'poison'],
    50: ['ground'], 51: ['ground'],
    52: ['normal'], 53: ['normal'],
    54: ['water'], 55: ['water'],
    56: ['fighting'], 57: ['fighting'],
    58: ['fire'], 59: ['fire'],
    60: ['water'], 61: ['water'], 62: ['water', 'fighting'],
    63: ['psychic'], 64: ['psychic'], 65: ['psychic'],
    66: ['fighting'], 67: ['fighting'], 68: ['fighting'],
    69: ['grass', 'poison'], 70: ['grass', 'poison'], 71: ['grass', 'poison'],
    72: ['water', 'poison'], 73: ['water', 'poison'],
    74: ['rock', 'ground'], 75: ['rock', 'ground'], 76: ['rock', 'ground'],
    77: ['fire'], 78: ['fire'],
    79: ['water', 'psychic'], 80: ['water', 'psychic'],
    81: ['electric', 'steel'], 82: ['electric', 'steel'],
    83: ['normal', 'flying'],
    84: ['normal', 'flying'], 85: ['normal', 'flying'],
    86: ['water'], 87: ['water', 'ice'],
    88: ['poison'], 89: ['poison'],
    90: ['water'], 91: ['water', 'ice'],
    92: ['ghost', 'poison'], 93: ['ghost', 'poison'], 94: ['ghost', 'poison'],
    95: ['rock', 'ground'],
    96: ['psychic'], 97: ['psychic'],
    98: ['water'], 99: ['water'],
    100: ['electric'], 101: ['electric'],
    102: ['grass', 'psychic'], 103: ['grass', 'psychic'],
    104: ['ground'], 105: ['ground'],
    106: ['fighting'], 107: ['fighting'],
    108: ['normal'],
    109: ['poison'], 110: ['poison'],
    111: ['ground', 'rock'], 112: ['ground', 'rock'],
    113: ['normal'],
    114: ['grass'],
    115: ['normal'],
    116: ['water'], 117: ['water'],
    118: ['water'], 119: ['water'],
    120: ['water'], 121: ['water', 'psychic'],
    122: ['psychic', 'fairy'],
    123: ['bug', 'flying'],
    124: ['ice', 'psychic'],
    125: ['electric'],
    126: ['fire'],
    127: ['bug'],
    128: ['normal'],
    129: ['water'], 130: ['water', 'flying'],
    131: ['water', 'ice'],
    132: ['normal'],
    133: ['normal'], 134: ['water'], 135: ['electric'], 136: ['fire'],
    137: ['normal'],
    138: ['rock', 'water'], 139: ['rock', 'water'],
    140: ['rock', 'water'], 141: ['rock', 'water'],
    142: ['rock', 'flying'],
    143: ['normal'],
    144: ['ice', 'flying'], 145: ['electric', 'flying'], 146: ['fire', 'flying'],
    147: ['dragon'], 148: ['dragon'], 149: ['dragon', 'flying'],
    150: ['psychic'],
    151: ['psychic']
}

def get_pokemon_types(pokemon_id):
    """Get types for a specific Pokemon ID.

    Args:
        pokemon_id: Integer ID of the Pokemon (1-151)

    Returns:
        List of type strings for the Pokemon, or empty list if not found
    """
    return POKEMON_GEN1_TYPES.get(pokemon_id, [])

def get_pokemon_list_static(limit=MAX_GEN1_POKEMON):
    """Get complete Pokemon list from static data (no API calls).

    Args:
        limit: Maximum number of Pokemon to return (default: 151)

    Returns:
        List of dictionaries containing Pokemon data with keys:
        - id: Pokemon ID number
        - name: Pokemon name
        - url: PokeAPI URL
        - types: List of type strings
    """
    pokemon_list = []
    for idx in range(1, min(limit + 1, MAX_GEN1_POKEMON + 1)):
        pokemon_list.append({
            'id': idx,
            'name': POKEMON_GEN1_NAMES[idx - 1],
            'url': f'https://pokeapi.co/api/v2/pokemon/{idx}/',
            'types': get_pokemon_types(idx)
        })
    return pokemon_list
