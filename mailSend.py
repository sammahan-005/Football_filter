import smtplib
from email.message import EmailMessage
from datetime import datetime

def envoie_mail(matchs):
    # Configuration des informations
    EMAIL_ADDRESS = "[EMAIL_ADDRESS]"
    EMAIL_PASSWORD = "[PASSWORD]"
    DESTINATAIRE = "[EMAIL_ADDRESS]"
    
    if not matchs:
        msg = EmailMessage()
        msg['Subject'] = "Alerte Foot - Aucun match"
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = DESTINATAIRE
        msg.set_content("Aucun match ne correspond aux critères actuellement.")
        
        # Logique d'envoi pour le cas vide
        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)
        except Exception as e:
            print(f"Erreur : {e}")
        return 0
    else:
       
        html = f"""
        <html>
        <head>
            <style>
                table {{ border-collapse: collapse; width: 100%; font-family: sans-serif; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
                .header {{ font-size: 18px; font-weight: bold; color: #2c3e50; margin-bottom: 10px; }}
            </style>
        </head>
        <body>
            <div class="header">{len(matchs)} MATCHS DÉTECTÉS (70'+ / Under 2.5) or (25'+ / Under 1.5)</div>
            <table>
                <tr>
                    <th>Minute</th>
                    <th>Ligue</th>
                    <th>Équipes</th>
                    <th>Score</th>
                </tr>
        """

        
        for m in matchs:
            html += f"""
                <tr>
                    <td>{m['minute']}'</td>
                    <td>{m['ligue']}</td>
                    <td>{m['equipes']}</td>
                    <td><strong>{m['score']}</strong></td>
                </tr>
            """

        html += """
            </table>
            <p style="color: #7f8c8d; font-size: 12px;">Généré automatiquement le {0}</p>
        </body>
        </html>
        """.format(datetime.now().strftime("%d/%m/%Y à %H:%M"))

        msg = EmailMessage()
        msg['Subject'] = f"⚽ {len(matchs)} Matchs Détectés"
        msg['From'] = EMAIL_ADDRESS
        msg['To'] = DESTINATAIRE
        msg.add_alternative(html, subtype="html")
        

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)
            print("Email envoyé avec succès !")
        except Exception as e:
            print(f"Erreur : {e}")