from flask import Blueprint, render_template
from app.services.pokeapi import PokeAPIService

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    service = PokeAPIService()
    pokemon_list = service.get_pokemon_list(limit=151)
    return render_template('index.html', pokemon_list=pokemon_list)
