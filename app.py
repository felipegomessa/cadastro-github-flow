"""API de Cadastro — núcleo da aplicação fictícia.

Mantém um cadastro de usuários em memória. O objetivo é apenas dar suporte
ao exercício de versionamento (GitHub Flow), não ser uma aplicação completa.
"""

usuarios = {}


def cadastrar(nome, email):
    """Cadastra um usuário. Retorna o registro criado."""
    if not nome or not email:
        raise ValueError("nome e email são obrigatórios")
    if email in usuarios:
        raise ValueError("email já cadastrado")
    usuarios[email] = {"nome": nome, "email": email}
    return usuarios[email]


def buscar(email):
    """Retorna o usuário pelo email, ou None se não existir."""
    return usuarios.get(email)


def listar():
    """Retorna todos os usuários cadastrados."""
    return list(usuarios.values())


def homepage():
    """Serve a página inicial da aplicação (static/homepage.html)."""
    with open("static/homepage.html", encoding="utf-8") as f:
        return f.read()
