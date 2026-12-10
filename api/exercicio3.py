import requests

url = 'https://viacep.com.br/ws/32240380/json/'

r = requests.get(url)

if r.status_code == 200:
    print('Resultado:')
    print(r.json())
else:
    print('Nao houve sucesso na requisicao.')
