import click
from flask.cli import with_appcontext

from app import db
from app.models import User, Article, Produit

@click.command('seed')
@with_appcontext
def seed():
    if User.query.first() :
        click.echo("La base contient des données")
        return

    users =[
        User(email="aminata@isi.sn", prenom="Aminata", nom="Diallo"),
        User(email="moussa@isi.sn", prenom="Moussa", nom="Ndiaye"),
        User(email="fatou@isi.sn", prenom="Fatou", nom="Sarr")
    ]

    for user in users:
        user.definir_mdp("Passer123")
        db.session.add(user)
    db.session.flush()

    articles_data=[
        ("Découvrir Flask", "Flask est un micro-framework web idéal pour apprendre.", users[0], True),
        ("Jinja2 en pratique", "Les templates Jinja2 séparent HTML et logique.", users[0], True),
        ("Routes dynamiques", "Les convertisseurs int et float valident les URL.", users[1], True),
        ("PostgreSQL et Flask", "SQLAlchemy relie les modèles Python à PostgreSQL.", users[1], True),
        ("Migrations Alembic", "Flask-Migrate versionne le schéma de la base.", users[1], False),
        ("CRUD complet", "Create, Read, Update, Delete sur les articles.", users[2], True),
        ("Pagination", "Afficher de longues listes page par page.", users[2], True),
        ("Les Blueprints", "Structurer une application en modules.", users[0], True),
        ("Sessions utilisateur", "Gérer l'état connecté avec Flask-Login.", users[2], False),
        ("Sécurité web", "CSRF, hash des mots de passe, validation serveur.", users[1], True)
    ]

    for titre, contenu, auteur, publie in articles_data:
        article = Article(titre=titre, contenu=contenu, auteur_id=auteur.id, publie=publie)
        db.session.add(article)
    db.session.flush()

    produits_data=[
        ("Smartphone", 100, 10,users[2]),
        ("Ordinateur portable",  200, 5,users[1]),
        ("Ordinateur de bureau", 300, 15,users[0])
    ]

    for nom, prix, stock, proprietaire in produits_data:
        db.session.add(Produit(nom=nom, prix=prix, stock=stock, proprietaire_id=proprietaire.id))
    db.session.flush()

    db.session.commit()
    click.echo("Insertion terminée")

def register_commandes(app):
    app.cli.add_command(seed)