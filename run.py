# app.py

from app import create_app

# 1) Création de l'objet application
app = create_app()
 


# 3) Lancement du serveur en mode debug
if __name__ == "__main__":
    app.run(host='0.0.0.0',port=5011)
