from flask import Flask, render_template

app = Flask(__name__)


@app.route("/loja")
def loja():
    produtos = [
        {"nome": "Notebook Gamer", "estoque": 5},
        {"nome": "Mouse Sem Fio", "estoque": 0},
        {"nome": "Teclado Mecânico", "estoque": 12},
        {"nome": "Monitor 24 polegadas", "estoque": 0},
        {"nome": "Headset Bluetooth", "estoque": 3},
    ]
    return render_template("loja.html", produtos=produtos)


if __name__ == "__main__":
    app.run(debug=True)

