from flask import Flask
from app.extension import db, migrate

def create_app():
    app = Flask(__name__)
    app.config['DEBUG'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg2://postgres:Passer123@localhost:5432/blog_g2_g3'

    db.init_app(app)
    migrate.init_app(app, db)



    from .views.article import bp_article
    from .views.produit import bp_produits
    app.register_blueprint(bp_article)
    app.register_blueprint(bp_produits)
    from app.cli import register_commandes
    register_commandes(app)

    with app.app_context():
        from .views.article import charger_articles
        #charger_articles()
        #db.create_all()
    return app