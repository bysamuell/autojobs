import requests
import os

# Configurações de API (Pegue no painel da Adzuna)
APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")
WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")

# Filtros que você pediu
PALAVRAS_CHAVE = ["Desenvolvedor", "TI", "NOC"]
NIVEIS = ["estágio", "junior", "iniciante", "auxiliar", "assistente"]

def buscar_vagas_reais():
    vagas_encontradas = []
    # Buscamos por cada palavra-chave separadamente para garantir volume
    for termo in PALAVRAS_CHAVE:
        url = f"https://api.adzuna.com/v1/api/jobs/br/search/1?app_id={APP_ID}&app_key={APP_KEY}&what={termo}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            vagas_encontradas.extend(data.get('results', []))
    return vagas_encontradas

def filtrar_e_enviar(vagas):
    vagas_enviadas = 0
    for v in vagas:
        titulo = v.get('title', '').lower()
        # Filtra pelo nível que você quer
        if any(nivel in titulo for nivel in NIVEIS):
            msg = {
                "embeds": [{
                    "title": v.get('title'),
                    "description": f"📍 **Local:** {v.get('location', {}).get('display_name')}\n🔗 [Ver Vaga]({v.get('redirect_url')})",
                    "color": 5814783
                }]
            }
            requests.post(WEBHOOK_URL, json=msg)
            vagas_enviadas += 1
            if vagas_enviadas >= 5: break # Limite para não inundar o Discord de uma vez

if __name__ == "__main__":
    vagas = buscar_vagas_reais()
    filtrar_e_enviar(vagas)