import requests

url = 'https://viacep.com.br/ws/abc/json/'

r = requests.get(url)

print('Codigo de retorno:', r.status_code)
print('Texto:', r.text)
