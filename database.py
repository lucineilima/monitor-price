from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY
from datetime import datetime

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_produtos():
    return supabase.table("produtos").select("*").execute().data

def atualizar_produto(id, preco_antigo, preco_novo):
    return supabase.table("produtos").update({
        "preco_anterior": preco_antigo,
        "preco_atual": preco_novo,
        "atualizado_em": datetime.now().isoformat()
    }).eq("id", id).execute()

def salvar_historico(produto_id, preco):
    return supabase.table("historico_precos").insert({
        "produto_id": produto_id,
        "preco": preco
    }).execute()