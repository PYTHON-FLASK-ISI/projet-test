from flask import Blueprint, render_template

bp_produits = Blueprint('produits', __name__)

produits = [
{
        "nom": "Produit 1",
        "categorie":"C1",
        "prix": 100
    },
    {
        "nom": "Produit 2",
        "categorie":"C2",
        "prix": 200
    },
    {
        "nom": "Produit 3",
        "categorie":"C3",
        "prix": 300
    }
]
@bp_produits.route("/produit")
def produit():
    return render_template('produit.html', produits=produits)