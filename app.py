
from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)

app.secret_key = "urban_style_chave_secreta"

lista_produtos = [
    {
        "id": 1,
        "nome": "Camiseta Oversized",
        "categoria": "Masculino",
        "preco": 89.90
    },
    {
        "id": 2,
        "nome": "Moletom Streetwear",
        "categoria": "Masculino",
        "preco": 159.90
    },
    {
        "id": 3,
        "nome": "Calça Cargo",
        "categoria": "Feminino",
        "preco": 129.90
    },
    {
        "id": 4,
        "nome": "Jaqueta Jeans",
        "categoria": "Feminino",
        "preco": 189.90
    }
]

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/produtos")
def pagina_produtos():
    return render_template("produtos.html", produtos=lista_produtos)

def obter_carrinho():
    carrinho = session.get("carrinho", {})

    if isinstance(carrinho, list):
        novo_carrinho = {}

        for produto_id in carrinho:
            chave = str(produto_id)
            novo_carrinho[chave] = novo_carrinho.get(chave, 0) + 1

        carrinho = novo_carrinho
        session["carrinho"] = carrinho

    return carrinho

@app.route("/adicionar/<int:produto_id>", methods=["POST"])
def adicionar_carrinho(produto_id):
    carrinho = obter_carrinho()

    produto_existe = False

    for produto in lista_produtos:
        if produto["id"] == produto_id:
            produto_existe = True
            break

    if produto_existe:
        chave = str(produto_id)
        carrinho[chave] = carrinho.get(chave, 0) + 1

    session["carrinho"] = carrinho

    return redirect(url_for("pagina_produtos"))

@app.route("/carrinho")
def carrinho():
    ids_carrinho = obter_carrinho()

    produtos_carrinho = []
    total = 0

    for produto in lista_produtos:
        chave = str(produto["id"])

        if chave in ids_carrinho:
            quantidade = ids_carrinho[chave]
            subtotal = produto["preco"] * quantidade

            produtos_carrinho.append({
                "produto": produto,
                "quantidade": quantidade,
                "subtotal": subtotal
            })

            total += subtotal

    return render_template(
        "carrinho.html",
        carrinho=produtos_carrinho,
        total=total
    )

@app.route("/alterar_quantidade/<int:produto_id>/<acao>", methods=["POST"])
def alterar_quantidade(produto_id, acao):
    ids_carrinho = obter_carrinho()
    chave = str(produto_id)

    if chave in ids_carrinho:

        if acao == "aumentar":
            ids_carrinho[chave] += 1

        elif acao == "diminuir":
            ids_carrinho[chave] -= 1

            if ids_carrinho[chave] <= 0:
                del ids_carrinho[chave]

    session["carrinho"] = ids_carrinho

    return redirect(url_for("carrinho"))

@app.route("/remover/<int:produto_id>", methods=["POST"])
def remover_carrinho(produto_id):
    ids_carrinho = obter_carrinho()

    chave = str(produto_id)

    if chave in ids_carrinho:
        del ids_carrinho[chave]

    session["carrinho"] = ids_carrinho

    return redirect(url_for("carrinho"))

if __name__ == "__main__":
    app.run(debug=True)