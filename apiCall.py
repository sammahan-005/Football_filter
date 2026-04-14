import requests
import time


API_KEY = "votre cle api"  
URL = "https://v3.football.api-sports.io/fixtures"
HEADERS = {
    "x-apisports-key": API_KEY
}

def recuperer_matchs_en_direct():
    
    params = {"live": "all"}
    
    try:
        response = requests.get(URL, headers=HEADERS, params=params)
        data = response.json()

        # Vérification des erreurs retournées par l'API
        if data.get("errors"):
            print(f"Erreur API : {data['errors']}")
            return

        matchs = data.get("response", [])
        matchs_filtres = []

        for m in matchs:
            # 1. Récupération du temps écoulé
            temps_ecoule = m['fixture']['status']['elapsed']
            
            # 2. Récupération des buts (gestion des cas None)
            buts_home = m['goals']['home'] if m['goals']['home'] is not None else 0
            buts_away = m['goals']['away'] if m['goals']['away'] is not None else 0
            total_buts = buts_home + buts_away

           
            if (temps_ecoule >= 70 and total_buts < 2.5 ) or ((temps_ecoule >= 25  and temps_ecoule < 45)and total_buts < 1.5):
                matchs_filtres.append({
                    "equipes": f"{m['teams']['home']['name']} vs {m['teams']['away']['name']}",
                    "score": f"{buts_home} - {buts_away}",
                    "minute": temps_ecoule,
                    "ligue": m['league']['name']
                })

        return matchs_filtres

    except Exception as e:
        print(f"Erreur lors de la requête : {e}")
        return []


