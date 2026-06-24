from app.models.base import BaseModel
from app.extension import db

class Article(BaseModel):

    __tablename__ = 'articles'
    __table_args__ = {'schema': 'blog'}

    """
    def __init__(self, titre:str, contenu:str,auteur):
        super().__init__()
        self.titre = titre
        self.contenu = contenu
        self.auteur = auteur
        self.publie=False
        self.commentaires = []
    """

    titre = db.Column(db.String(100), nullable=False)
    contenu = db.Column(db.Text, nullable=False)
    auteur_id = db.Column(db.Integer, db.ForeignKey('blog.users.id'), nullable=False)
    publie = db.Column(db.Boolean, default=False,nullable=False)
    commentaires = db.relationship('Commentaire', backref='articles', lazy=True)
    auteur = db.relationship('User', back_populates='articles')
    actif=db.Column(db.Boolean,default=True)

    def publier(self):
        if not self.titre :
            raise ValueError("Titre sont obligatoires")
        self.publie=True
        self.maj()


    def resumer(self, longueur=120):
        if len(self.contenu) > longueur:
            return self.contenu[:longueur] + "..."
        return self.contenu

    def valider(self):
        if not self.titre:
            raise ValueError("Titre est obligatoire")
        if not self.contenu:
            raise ValueError("Contenu est obligatoire")
        if not self.auteur:
            raise ValueError("Auteur est obligatoire")

    def __repr__(self):
        return f"<Article {self.titre} de {self.auteur}>"