import requests

url = 'https://viacep.com.br/ws/32240380/json/'
r = requests.get(url)

if r.status_code == 200:
    with open('resultado.html', 'w', encoding='utf-8') as arquivo:
        arquivo.write(r.text)

    print('Resultado salvo em resultado.json')
else:
    print('Nao houve sucesso na requisicao.')
