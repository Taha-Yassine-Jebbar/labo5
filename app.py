import requests

r = requests.get('https://catfact.ninja/fact')
print(r.text)
