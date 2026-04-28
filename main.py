import time
from datetime import datetime, timedelta
from database import get_produtos, atualizar_produto, salvar_historico
from scraper import obter_preco

INTERVALO_HORAS = 6

def atualizar():
    produtos = get_produtos()

    for p in produtos:
        print(f"\n🔍 {p['nome']}")

        if p.get("atualizado_em"):
            ultima = datetime.fromisoformat(p["atualizado_em"])
            if datetime.now() - ultima < timedelta(hours=INTERVALO_HORAS):
                print("⏭️ Cache ativo")
                continue

        preco_novo = obter_preco(p["url_produto"])

        if preco_novo is None:
            print("❌ Erro ao obter preço")
            continue

        preco_antigo = p.get("preco_atual")

        if preco_antigo != preco_novo:
            print(f"💰 {preco_antigo} → {preco_novo}")

            atualizar_produto(p["id"], preco_antigo, preco_novo)
            salvar_historico(p["id"], preco_novo)

        time.sleep(2)

if __name__ == "__main__":
    while True:
        atualizar()
        print("\n⏳ Esperando 6h...\n")
        time.sleep(21600)