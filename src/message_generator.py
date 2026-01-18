import random


def generate_message(nome: str, conta: str) -> str:
    """
    Gera uma mensagem curta e personalizada.
    Não usa API externa. A ideia é ter transformação reproduzível.
    """
    nome = (nome or "").strip()
    conta = (conta or "").strip()

    if not nome:
        nome = "Cliente"

    openers = [
        f"{nome}, bora ajustar o mês?",
        f"{nome}, rapidinho:",
        f"{nome}, dica prática:",
        f"{nome}, só um lembrete útil:",
    ]

    tips = [
        "separe um valor fixo assim que cair na conta",
        "defina um teto semanal pros gastos variáveis",
        "anote tudo por 7 dias pra enxergar o padrão",
        "quite primeiro o que tem juros mais altos",
        "crie uma meta simples e mensurável pra próxima semana",
    ]

    closers = [
        f"(conta {conta})",
        "vale testar por 14 dias",
        "isso costuma aliviar a cabeça",
        "se fizer hoje, já conta",
    ]

    return f"{random.choice(openers)} {random.choice(tips)}. {random.choice(closers)}"
