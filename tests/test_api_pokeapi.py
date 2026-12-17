import json
from urllib.request import Request, urlopen

POKEMON_URL = "https://pokeapi.co/api/v2/pokemon"
EXPECTED_COUNT = 1351


def test_pokemon_first_page():
    request = Request(POKEMON_URL, headers={"User-Agent": "Googlebot"})
    with urlopen(request, timeout=10) as response:
        assert response.status == 200
        body = response.read().decode("utf-8")

    assert body
    assert body.startswith(f'{{"count":{EXPECTED_COUNT}')

    page = json.loads(body)
    assert page["count"] == EXPECTED_COUNT
    assert page["previous"] is None
    assert page["next"] == f"{POKEMON_URL}?offset=20&limit=20"
    assert len(page["results"]) == 20
    assert page["results"][0] == {"name": "bulbasaur", "url": f"{POKEMON_URL}/1/"}


def test_pokemon_list_contains_bulbasaur_and_ivysaur():
    request = Request(POKEMON_URL, headers={"User-Agent": "Googlebot"})
    with urlopen(request, timeout=10) as response:
        assert response.status == 200
        body = response.read().decode("utf-8")

    page = json.loads(body)
    assert page["count"] == EXPECTED_COUNT
    names = {pokemon["name"] for pokemon in page["results"]}
    assert {"bulbasaur", "ivysaur"} <= names
