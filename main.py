from datetime import datetime
from ocr import extraire_matricule
from database import init_db, enregistrer_acces
from config import IMAGE_PATH

def main():
    print("🚦 Système de gestion d'accès véhicules")
    print("-------------------------------------")

    init_db()

    matricule = extraire_matricule(IMAGE_PATH)

    if not matricule:
        print("❌ Aucune matricule détectée")
        return

    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 🔹 Ici tu peux ajouter logique autorisation
    statut = "AUTORISÉ"

    print(f"✅ Accès : {matricule}")
    print("🕒 Date & heure :", maintenant)

    enregistrer_acces(matricule, maintenant, statut)

    print("💾 Données enregistrées avec succès")

if __name__ == "__main__":
    main()