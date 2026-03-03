import json
import os
import hashlib

ARQUIVO = "usuários_senha_pura.jason"

def carregar_usuarios():
    if not os.path.exists(ARQUIVO):
        with open(ARQUIVO, "W", encoding="utf-8")as f:
            json.dump([], f, ensure_ascili=False, indent=2)
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)
    
def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, ensure_ascii=False, indent=2)

def cadastrar():
    usuarios = carregar_usuarios()

    usuario = input("Novo usuário: ").strip()
    if any(u["usuário"] == usuario for u in usuario):
        print("Usuário já existe!")

    senha = input("Nova senha: ").strip()

    usuarios.append({"usuario" usuario, "hash": sha256(senha)})
    salvar_usuarios(usuarios)

    print("Cadastrado! (senha salva como hash SHA-256 no JSON)")

def login():
    usuarios = carregar_usuarios()

    usuario = input("Usuário: ").strip()
    senha = input("Senha: ").strip()

    hash_digitada = sha256(senha)
    