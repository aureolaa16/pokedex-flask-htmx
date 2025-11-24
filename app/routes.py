from flask import Blueprint, render_template, abort
from app.services.pokeapi import PokeAPIService
import requests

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
    if pokemon_id < 1 or pokemon_id > 151:
        abort(404)

    service = PokeAPIService()
    try:
        pokemon = service.get_pokemon_details(pokemon_id)
    except requests.exceptions.HTTPError:
        abort(404)

    prev_id = pokemon_id - 1 if pokemon_id > 1 else None
    next_id = pokemon_id + 1 if pokemon_id < 151 else None

    return render_template('detail.html',
                         pokemon=pokemon,
                         prev_id=prev_id,
                         next_id=next_id)

# Add error handler
@bp.errorhandler(404)
def not_found(error):
    return render_template('error.html',
                         error_code=404,
                         error_message="Pokémon no encontrado"), 404
