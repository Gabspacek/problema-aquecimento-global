# Importação
from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

# Resultados do formulário


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # obtendo a imagem selecionada
        selected_image = request.form.get('image-selector')

        # Tarefa #2. Recebendo o texto
        textTop = request.form.get('textTop')

        # Tarefa #3. Recebendo o posicionamento do texto
        textPosition = request.form.get('textPosition')

        # Tarefa #3. Recebendo a cor do texto
        color = request.form.get('color')

        return render_template('index.html',
                               # exibindo a imagem selecionada
                               selected_image=selected_image,
                               # Tarefa #2. exibindo o texto
                               textTop=textTop,
                               # Tarefa #3. exibindo a cor
                               color=color,
                               # Tarefa #3. exibindo o posicionamento do texto
                               textPosition=textPosition
                               )
    else:
        # exibindo a primeira imagem por padrão
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)


app.run(debug=True)
