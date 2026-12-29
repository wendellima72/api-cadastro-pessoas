import requests

resposta = requests.get("http://127.0.0.1:5000/pessoas")

pessoas = resposta.json()

id_procurado = 3

for pessoa in pessoas:
    if pessoa["id"] == id_procurado:
        print(pessoa["cidade"], pessoa["nome"])