def test_index_route_returns_200(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Pok' in response.data

def test_index_shows_pokemon_list(client):
    # Test the API endpoint that HTMX calls
    response = client.get('/api/pokemon-grid')
    assert response.status_code == 200
    # Should show at least bulbasaur
    assert b'bulbasaur' in response.data or b'Bulbasaur' in response.data

def test_detail_route_returns_200(client):
    response = client.get('/pokemon/1')
    assert response.status_code == 200
    assert b'bulbasaur' in response.data or b'Bulbasaur' in response.data

def test_detail_shows_pokemon_info(client):
    response = client.get('/pokemon/25')  # Pikachu
    assert response.status_code == 200
    assert b'pikachu' in response.data or b'Pikachu' in response.data
    # Should show stats
    assert b'hp' in response.data or b'HP' in response.data

def test_detail_with_invalid_id_returns_404(client):
    response = client.get('/pokemon/999')
    assert response.status_code == 404

def test_detail_with_zero_returns_404(client):
    response = client.get('/pokemon/0')
    assert response.status_code == 404
