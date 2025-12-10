import requests

API_URL = "http://localhost:8001"

def testar_api():
     
    print("🤖 Starting robo: Trying to speak with the API...")

    
    nova_transacao = {
        "description": "Assinatura Netflix",
        "value": -45.90,
        "category": "Lazer",
        "user_id": 1
    }

    response = requests.post(f"{API_URL}/transactions/", json=nova_transacao)

    if response.status_code == 200:
        print("✅ SUCCESS! API respond:")
        print(response.json())
    else:
        print(f"❌ ERRO: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    testar_api()