
# Importation du module Flask et de ses fonctions (modules : slide 46 
# import de Flask : slide 98 
# render_template : slide 113 
# request pour lire les formulaires : slides 124 et 132)
from flask import Flask, render_template, request, redirect, url_for

# Instanciation de l'application Flask (slide 99)
app = Flask(__name__)

# Données : liste de dictionnaires "persons" (slides 32 et 33)
# Chaque dictionnaire = paires clé:valeur (slide 31) : nom, prenom, points
# Variable globale (slide 44) : elle est partagée par toutes les routes.
# Les valeurs de la colonne "Numéro" ne sont PAS stockées : elles sont
# calculées dynamiquement à l'affichage (boucle Jinja, slides 138-140).

persons = [
    {"nom": "Benali", "prenom": "Karim", "points": 15},
    {"nom": "Haddad", "prenom": "Samira", "points": 12},
    {"nom": "Kaci", "prenom": "Yanis", "points": 18},
]


# Fonction utilitaire (fonction : slide 41)


def calculer_resume():
    lignes = len(persons)                       
    points = 0                                 
    for p in persons:                           # boucle for (slide 38)
        points += p["points"]                   # accès à une clé (slide 31)
    return lignes, points


# Décorateur @app.route (slides 105-108)

@app.route("/")
def index():
    lignes, points = calculer_resume()
    # render_template (slides 113 et 115) 
    return render_template("index.html", persons=persons,
                           lignes=lignes, points=points)

@app.route("/formAdd")
def form_add():
    return render_template("formAdd.html")



# Envoi avec POST  (slides 130-132)
# Lecture des champs via request.form (slide 132)
# ---------------------------------------------------------------------
@app.route("/addPerson", methods=["POST"])
def add_person():
    nom = request.form.get("nom", "").strip()
    prenom = request.form.get("prenom", "").strip()
    points_saisis = request.form.get("points", "")

    # Condition if (slides 35-36) 
    if nom != "" and prenom != "" and points_saisis.lstrip("-").isdigit():
        # Ajout d'un dictionnaire à la liste ( slide 26)
        # append modifie la liste globale  (slides 41 et 45)
        persons.append({"nom": nom, "prenom": prenom,
                        "points": int(points_saisis)})

    
    return redirect(url_for("index"))

@app.route("/formDelete")
def form_delete():
    return render_template("formDelete.html")



@app.route("/deletePerson", methods=["POST"])
def delete_person():
    #slide 132
    id_saisi = request.form.get("id", "")            

    # Conditions (slides 35-36)
    if id_saisi.isdigit():
        indice = int(id_saisi) - 1                  
        if 0 <= indice < len(persons):
           # suppression dans la liste (slide 26)
            persons.pop(indice)                      

    return redirect(url_for("index"))



# Une liste de dictionnaires peut être transformée en JSON (slide 33).

@app.route("/dataJson")
def data_json():
    lignes, points = calculer_resume()
    data = {"persons": persons, "lignes": lignes, "points": points}
    return render_template("dataJson.html", data=data)


# Lancement du serveur web de développement (slides 88-91)
# Le serveur écoute sur 127.0.0.1:5000 (slides 92-96)

if __name__ == "__main__":
    app.run(debug=True)