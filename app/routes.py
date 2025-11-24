from flask import Blueprint, render_template
from app.services.pokeapi import PokeAPIService

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    service = PokeAPIService()
    pokemon_list = service.get_pokemon_list(limit=151)
    return render_template('index.html', pokemon_list=pokemon_list)

@bp.route('/api/pokemon-grid')
def pokemon_grid():
    service = PokeAPIService()
    pokemon_list = service.get_pokemon_list(limit=151)
    return render_template('partials/pokemon_grid.html', pokemon_list=pokemon_list)

@bp.route('/pokemon/<int:pokemon_id>')
def detail(pokemon_id):
    service = PokeAPIService()
    pokemon = service.get_pokemon_details(pokemon_id)

    # Get previous and next IDs for navigation
    prev_id = pokemon_id - 1 if pokemon_id > 1 else None
    next_id = pokemon_id + 1 if pokemon_id < 151 else None

    return render_template('detail.html',
                         pokemon=pokemon,
                         prev_id=prev_id,
                         next_id=next_id)
