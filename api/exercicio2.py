import requests

url = 'https://viacep.com.br/ws/'
formato = '/json/'
cep = '32240380'

r = requests.get(url + cep + formato)

if r.status_code == 200:
    print('CEP:', cep)
    print(r.json())
else:
    print('Nao houve sucesso na requisicao.')
