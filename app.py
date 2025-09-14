from flask import Flask, render_template, request, redirect
import urllib.parse

app = Flask(__name__)

PROFISSIONAIS = {
    "anne": {"nome": "Anne Katleen", "profissao": "Nail Designer"},
    "silesia": {"nome": "Silesia", "profissao": "Cabeleireira"}
}

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nome = request.form.get("nome")
        telefone = request.form.get("telefone")
        profissional_key = request.form.get("profissional")
        servico = request.form.get("servico")
        data = request.form.get("data")
        hora = request.form.get("hora")
        mensagem = request.form.get("mensagem")

        profissional = PROFISSIONAIS.get(profissional_key, {"nome": "Profissional", "profissao": ""})

        texto = f"Olá, gostaria de agendar um horário com {profissional['nome']} ({profissional['profissao']}).%0A" \
                f"Nome: {nome}%0A" \
                f"Telefone: {telefone}%0A" \
                f"Serviço: {servico}%0A" \
                f"Data: {data}%0A" \
                f"Hora: {hora}"

        if mensagem:
            texto += f"%0AMensagem adicional: {mensagem}"

        numero_whatsapp = "5599963768024"  # Substitua pelo número do WhatsApp do estúdio (com código do país e DDD, sem símbolos)
        url = f"https://wa.me/{numero_whatsapp}?text={texto}"

        return redirect(url)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
