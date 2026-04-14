import time
from apiCall import recuperer_matchs_en_direct
from mailSend import envoie_mail
from datetime import datetime


def job():
   resultats = recuperer_matchs_en_direct()
   envoie_mail(resultats)
   print(f"Exécution du scan à {datetime.now().strftime('%H:%M')}")

# if __name__ == "__main__":
#     while True:
#         maintenant = datetime.now()
        
        
#         if 0 <= maintenant.hour < 6:
#             job()
#             time.sleep(900) 
#             # time.sleep(30)
#         else:
#             print("Hors plage horaire, mise en veille...")
#             time.sleep(1800)

if __name__ == "__main__":
    job()   

    