from app.models.base import BaseModel
from app.extension import db

class Produit(BaseModel):
    __tablename__ = 'produits'
    __table_args__ = {'schema': 'blog'}

    nom=db.Column(db.String(100),nullable=False)
    prix=db.Column(db.Float,nullable=False)
    stock=db.Column(db.Integer,nullable=False)
    proprietaire_id=db.Column(db.Integer,db.ForeignKey('blog.users.id'),nullable=False)
    proprietaire=db.relationship('User',backref='produits')



    # def __init__(self, nom:str, prix:float, stock:int):
    #     super().__init__()
    #     self.nom = nom
    #     self.prix = prix
    #     self.stock = stock

    def __repr__(self):
        return f"<Produit {self.nom}>"

    def valider(self):
        if not self.nom:
            raise ValueError("Nom est obligatoire")
        if self.prix <= 0:
            raise ValueError("Prix négatif ou nul")

    def acheter(self, quantite:int):
        if self.stock < quantite:
            raise ValueError("Stock insuffisant")
        self.stock -= quantite