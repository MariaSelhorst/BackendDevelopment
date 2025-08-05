from flask import Flask, render_template

#O name faz uma referencia ao proprio arquivo e garante que a aplicação vai rodar.
app = Flask(__name__)

#Rotal -> Quando se coloca somente a barra ('/'), esta é a pagina raiz do nosso aplicativo
@app.route('/inicio')
def homepage():
    mensagem = 'Hello world!'
    return render_template('index.html',
    mensagem=mensagem)

if __name__ == '__main__':
    app.run(debug=True)

#O paramentro debug=True ativa:
# = Modo debug (mostra os erros detalhados)
# - Recarregamento automatico quando o codigo é alterado