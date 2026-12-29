from flask import Flask

app = Flask(__name__)

pessoas = [
    {
        "id": 1,
        "nome": "Carlos",
        "idade": 25,
        "cidade": "São Paulo"
    },
    {
        "id": 2,
        "nome": "Maria",
        "idade": 30,
        "cidade": "Salvador"
    },
    {
        "id": 3,
        "nome": "João",
        "idade": 22,
        "cidade": "Recife"
    },
]

@app.route("/")
def initial():
    return "Minha primeira API"

@app.route("/pessoas")
def listar_pessoas():
    return (pessoas)

@app.route("/novo deste")
def function():
    return "Hello World!"

@app.route("/total-pessoas")
def total():
    return {"total": len(pessoas)}

if __name__ == "__main__": 
    app.run(debug=True)