from flask import Flask, render_template, request


app = Flask(__name__)

@app.route("/")
def home():

    resultado = None
    media = None

    primeiraNota = request.args.get("primeiraNota")
    segundaNota = request.args.get("segundaNota")

    if primeiraNota and segundaNota:
        primeiraNota = int(primeiraNota)
        segundaNota = int(segundaNota)

        media = (primeiraNota + segundaNota) / 2

        if media >= 7:
            resultado = "Aprovado"
            return resultaPostivo()
        elif media >= 4:
            resultado = "Recuperação"
        else:
            resultado = "Reprovado"

    return render_template("index.html", media=media,resultado=resultado)

@app.route("/resultadodasnotas")
def resultaPostivo():
    return render_template('formLogin.html')

if __name__ == "__main__":

    app.run(debug=True)

