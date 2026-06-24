from flask import Blueprint, render_template

from app.repository.article_repository import ArticleRepository

bp_article = Blueprint('articles', __name__)


repo_articles = ArticleRepository()

def charger_articles():
    if repo_articles.lister():
        return

    from app.models.user import User
    from app.models.article import Article
    u1 = User("aminata@isi.sn", "Aminata", "Diallo")
    u2 = User("moussa@isi.sn", "Moussa", "Ndiaye")
    articles = [
        Article("Découvrir Flask", "Flask est un micro-framework web Flask est un micro-framework web…", u1),
        Article("Jinja2 en 5 minutes", "Jinja2 est le moteur de templates…", u1),
        Article("POO avec Python", "Les classes permettent de modéliser le métier…", u2),
    ]
    for article in articles:
        article.publier()
        repo_articles.enregistrer(article)


@bp_article.route("/")
def article():
    return render_template('article.html', articles=repo_articles.lister_publies())