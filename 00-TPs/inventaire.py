import csv
import json
import argparse
import sys

def charger_serveurs(fichier_csv):
    """Lit le fichier CSV et retourne une liste de dictionnaires représentant les serveurs."""
    try:
        serveurs = []
        with open(fichier_csv, mode="r", encoding="utf-8") as f:
            lecteur = csv.DictReader(f)
            for ligne in lecteur:
                serveurs.append(ligne)
        return serveurs
    except FileNotFoundError:
        print(f"Erreur : Le fichier CSV '{fichier_csv}' est introuvable.", file=sys.stderr)
        sys.exit(1)

def compter_par_environnement(serveurs):
    """Compte le nombre de serveurs par environnement."""
    compteur = {}
    for s in serveurs:
        env = s["environnement"]
        compteur[env] = compteur.get(env, 0) + 1
    return compteur

def ram_totale(serveurs):
    """Calcule la somme de la RAM de tous les serveurs."""
    return sum(int(s["ram_go"]) for s in serveurs)

def cout_total(serveurs):
    """Calcule le coût mensuel total du parc."""
    return sum(float(s["prix_mensuel_eur"]) for s in serveurs)

def top_chers(serveurs, n=3):
    """Retourne les n serveurs les plus chers du parc."""
    return sorted(serveurs, key=lambda s: float(s["prix_mensuel_eur"]), reverse=True)[:n]

def exporter_json(serveurs, chemin):
    """Génère le fichier de rapport au format JSON."""
    top_3 = top_chers(serveurs)
    donnees_json = {
        "nb_serveurs": len(serveurs),
        "par_environnement": compter_par_environnement(serveurs),
        "ram_totale_go": ram_totale(serveurs),
        "cout_mensuel_eur": round(cout_total(serveurs), 2),
        "top_chers": [
            {
                "nom": s["nom"],
                "prix_mensuel_eur": float(s["prix_mensuel_eur"])
            }
            for s in top_3
        ]
    }
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees_json, fichier, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyse du parc de serveurs et export de rapport.")
    parser.add_argument("--csv", default="serveurs.csv", help="Chemin vers le fichier CSV d'entrée")
    parser.add_argument("--json", default="rapport.json", help="Chemin vers le fichier JSON de sortie")
    args = parser.parse_args()

    serveurs = charger_serveurs(args.csv)
    
    nb_total = len(serveurs)
    par_env = compter_par_environnement(serveurs)
    total_ram = ram_totale(serveurs)
    total_cout = cout_total(serveurs)
    top_3 = top_chers(serveurs)

    print(f"=== Inventaire du parc — {nb_total} serveurs ===")
    print(f"Par environnement : prod={par_env.get('prod', 0)}  staging={par_env.get('staging', 0)}  dev={par_env.get('dev', 0)}")
    print(f"RAM totale        : {total_ram} Go")
    print(f"Coût mensuel      : {total_cout:.2f} EUR")
    print("Top 3 des serveurs les plus chers :")
    for i, s in enumerate(top_3, 1):
        print(f"  {i}. {s['nom']:<15} {float(s['prix_mensuel_eur']):.2f} EUR")

    exporter_json(serveurs, args.json)