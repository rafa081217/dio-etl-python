import json
import random

# --- DESCRIÇÃO DO PROJETO ---
# Projeto: Pipeline de ETL com Python
# Nota: A API original (sdw-2023-prd.up.railway.app) encontra-se offline (Erro 404).
# Por isso, este código simula a API (Mock) para garantir a execução do fluxo ETL.

# --- 1. EXTRACT (Simulação da Extração) ---
# Simulando um banco de dados de usuários que viria da API
def get_users_data():
    return [
        {"id": 1, "name": "Carlos", "account": {"balance": 1500.00, "limit": 500.00}, "news": []},
        {"id": 2, "name": "Juliana", "account": {"balance": 3200.50, "limit": 1000.00}, "news": []},
        {"id": 3, "name": "Rafael", "account": {"balance": 100.00, "limit": 0.00}, "news": []}
    ]

# --- 2. TRANSFORM (Simulação da IA Generativa) ---
# Simulando a resposta do ChatGPT para gerar mensagens personalizadas
def generate_ai_news(user):
    # Lógica simples para variar a mensagem baseada no saldo
    nome = user['name']
    saldo = user['account']['balance']
    
    if saldo > 1000:
        return f"Olá {nome}, seus investimentos estão indo bem! Continue assim."
    else:
        return f"Oi {nome}, que tal organizar suas finanças para investir mais?"

# --- 3. LOAD (Simulação do Carregamento) ---
# Simulando o envio de dados de volta para a API
def update_user(user):
    print(f"Update realizado com sucesso para o User ID: {user['id']}!")
    # Aqui entraria o código: requests.put(url, json=user)
    return True

# --- EXECUÇÃO DO PIPELINE (ETL) ---
def run_etl():
    print("--- INICIANDO PIPELINE ETL ---\n")
    
    # 1. Extrair
    users = get_users_data()
    
    for user in users:
        print(f"Processando usuário: {user['name']}")
        
        # 2. Transformar
        news_content = generate_ai_news(user)
        print(f"  - Mensagem Gerada: \"{news_content}\"")
        
        # Adiciona a nova mensagem à lista de 'news' do usuário
        user['news'].append({
            "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
            "description": news_content
        })
        
        # 3. Carregar
        update_user(user)
        print("-" * 30)

    print("\n--- PIPELINE FINALIZADO ---")

if __name__ == "__main__":
    run_etl()