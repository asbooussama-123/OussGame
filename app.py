from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return r"""
    <html>
    <head>
        <title>OussGames</title>
        <link rel="icon" type="image/png" href="/static/logo.png">
    </head>
    <body style="text-align:center;">
        <img src="/static/logo.png" width="300">
        <h1>¡Bienvenido a mis minijuegos!</h1>
        <p>Pronto habrán más actualizaciones. Adioos 🚀</p>
        <button onclick="alert('¡Hola desde el botón!')">Haz clic aquí</button>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)



