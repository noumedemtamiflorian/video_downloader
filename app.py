from flask import Flask

# Crée une instance de l'application Flask
app = Flask(__name__)

# Définit une "route", c'est une URL que l'utilisateur peut visiter
@app.route('/')
def home():
    """Cette fonction s'exécute quand quelqu'un va sur la page d'accueil."""
    return "<h1>Bonjour, Monde ! Notre téléchargeur est en construction.</h1>"

# Ce bloc permet de lancer le serveur de développement
if __name__ == '__main__':
    app.run(debug=True)