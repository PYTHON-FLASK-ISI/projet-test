from werkzeug.security import generate_password_hash, check_password_hash

from app.models.base import BaseModel
from app.extension import db


class User(BaseModel):
    __tablename__ = 'users'
    __table_args__ = {'schema': 'blog'}
    email=db.Column(db.String(100),unique=True,nullable=False)
    prenom=db.Column(db.String(100),nullable=False)
    nom=db.Column(db.String(100),nullable=False)
    actif=db.Column(db.Boolean,default=False)
    _mdp_hash=db.Column(db.String(255),nullable=False)
    articles=db.relationship('Article',back_populates='auteur',lazy='dynamic',cascade='all, delete-orphan')



    def definir_mdp(self, mdp_clair:str)-> None:
        self._mdp_hash = generate_password_hash(mdp_clair)

    def verifier_mdp(self, mdp_clair:str)-> bool:
        if self._mdp_hash :
            return  False
        return  check_password_hash(self._mdp_hash, mdp_clair)

    def valider(self):
        if '@' not in self.email:
            raise ValueError('Email invalide')
        if not self.prenom or not self.nom:
            raise ValueError("Prénom et nom sont obligatoires")

    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"

    @property
    def mdp_hash(self):
        return self._mdp_hash

    def __repr__(self):
        return f"<User {self.nom_complet}, email: {self.email}>"


