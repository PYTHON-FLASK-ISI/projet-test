from abc import ABC
from datetime import datetime,timezone
from app.extension import db
class BaseModel(db.Model):

    __abstract__ = True # Sert pour l'héritage


    id=db.Column(db.Integer,primary_key=True)
    cree_le=db.Column(db.DateTime,default=datetime.now(timezone.utc))
    maj_le=db.Column(db.DateTime,default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    def maj(self):
        self.maj_le= datetime.now(timezone.utc)

    def to_dict(self):
        return {
            k: v for k,v in self.__dict__.items() if not k.startswith('_')
        }

    def __repr__(self):
        return f"<{self.__class__.__name__} {self.id}>"