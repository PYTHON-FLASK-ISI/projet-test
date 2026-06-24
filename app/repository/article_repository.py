from app.models.article import Article
from app.repository.base_repository import BaseRepository


class ArticleRepository(BaseRepository):

    def lister_publies(self )-> list[Article]:
        return [a for a in self.lister() if a.publie]

    def chercher_par_auteur(self,email:str) -> list[Article]:
        return [a for a in self.lister() if a.auteur.email == email]

    def chercher_par_mot_cle(self,mot:str) -> list[Article]:
        mots_cles = mot.lower()
        return [
            a for a in self.lister()
            if mot in a.titre.lower() or mot in a.contenu.lower()
        ]