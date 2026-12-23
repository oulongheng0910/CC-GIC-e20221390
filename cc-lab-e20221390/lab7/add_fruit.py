import json
import requests

url = 'https://dr3x12ttx2.execute-api.us-east-1.amazonaws.com/v1'

new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour'
}

# POST: add a new fruit.
final_url = f'{url}/fruit'
response = requests.post(final_url, json=new_fruit).json()
print(json.dumps(response, indent=4))

# GET: retrieve the fruit just added.
final_url = f'{url}/fruit/Grapes'
response = requests.get(final_url, params={'color': 'Green'}).json()
print(json.dumps(response, indent=4))
