import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = 'USER_TOKEN'
HEADER = {'Content-Type':'application/json','trainer_token': TOKEN}

body_registration = {
    "trainer_token": TOKEN,
    "email": "USER_LOGIN",
    "password": "USER_PASSWORD",
    "password_re": "USER_PASSWORD"
}

body_confirmation = {
    "trainer_token": "USER_TOKEN"
}

body_create_pokemon = {
    "name": "generate",
    "photo_id": -1
}

body_change_pokemon = {
    "pokemon_id": "526757",
    "name": "Dinozavr1",
    "photo_id": 3
}

body_add_pokeball = {
    "pokemon_id": "526757"
}

'''response = requests.post(url = f'{URL}/trainers/reg', headers = HEADER, json = body_registration)
print(response.text)

response_confiramtion = requests.post(url = f'{URL}/trainers/reg', headers = HEADER, json = body_confirmation)
print(response_confiramtion.text)

response_create_pokemon = requests.post(url = f'{URL}/pokemons', headers = HEADER, json = body_create_pokemon)
print(response_create_pokemon.text)

message = response_create_pokemon.json()['message']
print(message)

response_change_pokemon = requests.put(url = f'{URL}/pokemons', headers = HEADER, json = body_change_pokemon)
print(response_change_pokemon.text)'''

response_add_pokeball = requests.post(url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_add_pokeball)
print(response_add_pokeball.text)