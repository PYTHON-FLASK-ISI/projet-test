from app.models.produit import Produit
from app.repository.base_repository import BaseRepository


class ProduitRepository(BaseRepository):

    def produit_disponible(self) -> list[Produit]:
        return [p for p in self.lister() if p.stock > 0]