from flask import Blueprint, render_template, abort, request
from app.services.pokeapi import PokeAPIService
from app.data.pokemon_gen1 import ALL_POKEMON_TYPES, MAX_GEN1_POKEMON
import requests

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    """Display home page."""
    return render_template('home.html')

@bp.route('/catalogo')
def catalogo():
    """Display Pokemon catalog with filtering options."""
    return render_template('catalog.html', pokemon_types=ALL_POKEMON_TYPES)

@bp.route('/api/pokemon-grid')
def pokemon_grid():
    """Get filtered and sorted Pokemon grid for HTMX updates.

    Note: For smooth transitions, use HTMX swap timing modifiers in templates:
    hx-swap="innerHTML swap:200ms" instead of server-side delays.
    """
    service = PokeAPIService()

    # Get filter parameters
    search_query = request.args.get('search', '')
    type_filter = request.args.get('type', '')
    sort_by = request.args.get('sort', 'id')

    # Get all Pokemon (super fast with static data!)
    pokemon_list = service.get_pokemon_list(limit=MAX_GEN1_POKEMON, include_types=True)

    # Filter and sort using service method
    pokemon_list = service.filter_and_sort_pokemon(
        pokemon_list,
        search_query=search_query,
        type_filter=type_filter,
        sort_by=sort_by
    )

    return render_template('partials/pokemon_grid.html', pokemon_list=pokemon_list)

@bp.route('/pokemon/<int:pokemon_id>')
def detail(pokemon_id):
    """Display detailed information for a specific Pokemon."""
    if pokemon_id < 1 or pokemon_id > MAX_GEN1_POKEMON:
        abort(404)

    service = PokeAPIService()
    try:
        pokemon = service.get_pokemon_details(pokemon_id)
    except requests.exceptions.HTTPError:
        abort(404)

    prev_id = pokemon_id - 1 if pokemon_id > 1 else None
    next_id = pokemon_id + 1 if pokemon_id < MAX_GEN1_POKEMON else None

    return render_template('detail.html',
                         pokemon=pokemon,
                         prev_id=prev_id,
                         next_id=next_id)

@bp.errorhandler(404)
def not_found(error):
    """Handle 404 errors with custom error page."""
    return render_template('error.html',
                         error_code=404,
                         error_message="Pokémon no encontrado"), 404
