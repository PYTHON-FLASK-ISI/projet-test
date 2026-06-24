from app.models.base import BaseModel

from app.extension import db
class Commentaire(BaseModel):
    __tablename__ = 'commentaires'
    __table_args__ = {'schema': 'blog'}

    contenu=db.Column(db.Text,nullable=False)
    auteur_id=db.Column(db.Integer,db.ForeignKey('blog.users.id'),nullable=False)
    article_id=db.Column(db.Integer,db.ForeignKey('blog.articles.id'),nullable=False)
    auteur=db.relationship('User')
    article=db.relationship('Article',back_populates='commentaires')


    def valider(self):
        if not self.contenu:
            raise ValueError("Contenu est obligatoire")
        if not self.auteur:
            raise ValueError("Auteur est obligatoire")