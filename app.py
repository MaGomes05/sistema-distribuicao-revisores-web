from flask import Flask, render_template, request, redirect
from datetime import datetime

from banco import (
    obter_juizes_atuais,
    cadastrar_posse,
    buscar_por_gabinete,
    excluir_posse,
    criar_banco
)
from revisores import calcular_revisores

app = Flask(__name__)

criar_banco()

@app.route("/")
def index():

    dados = obter_juizes_atuais()

    revisores = calcular_revisores(dados)

    tabela = []

    for gab, juiz, data in dados:

        data_formatada = datetime.strptime(
            data,
            "%Y-%m-%d"
        ).strftime("%d/%m/%Y")

        tabela.append({

            "gabinete": gab,

            "juiz": juiz,

            "data": data_formatada,

            "gabinete_revisor": revisores[gab]["gabinete_revisor"],

            "juiz_revisor": revisores[gab]["juiz_revisor"]

        })

    return render_template(
        "index.html",
        tabela=tabela,
        total_gabinetes=len(tabela)
    )

@app.route("/cadastrar", methods=["POST"])
def cadastrar():

    gabinete = int(request.form["gabinete"])
    juiz = request.form["juiz"]
    data = request.form["data"]

    print("Recebi:")
    print(gabinete, juiz, data)

    cadastrar_posse(gabinete, juiz, data)

    print("Cadastro realizado!")

    return redirect("/")

@app.route("/editar/<int:gabinete>")
def editar(gabinete):

    dado = buscar_por_gabinete(gabinete)

    if not dado:
        return redirect("/")

    return render_template(
        "editar.html",
        dado=dado
    )


@app.route("/atualizar/<int:gabinete>", methods=["POST"])
def atualizar(gabinete):

    novo_gabinete = int(request.form["gabinete"])
    juiz = request.form["juiz"]
    data = request.form["data"]

    # Se mudou o número do gabinete, exclui o antigo
    if novo_gabinete != gabinete:
        excluir_posse(gabinete)

    cadastrar_posse(
        novo_gabinete,
        juiz,
        data
    )

    return redirect("/")


@app.route("/excluir/<int:gabinete>", methods=["POST"])
def excluir(gabinete):

    excluir_posse(gabinete)

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)