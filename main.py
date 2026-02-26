from classifier import classificar_mensagem

mensagens = [
    "Quero contratar o plano premium",
    "O sistema está com erro",
    "Quero cancelar minha assinatura",
]

temperaturas = {
    "Baixo": 0.2,
    "Médio": 0.5,
    "Alto": 0.9
}

for grau, temp in temperaturas.items():
    print(f"\n=== Grau: {grau} (Temperature {temp}) ===\n")

    for msg in mensagens:
        resposta = classificar_mensagem(msg, temp)
        print("Cliente:", msg)
        print("Resposta:", resposta)
        print("-" * 30)