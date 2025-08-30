import random
import sys

PREMIO = 10000  # valor do prêmio em reais


def exibir_boas_vindas() -> None:
    """Exibe a mensagem inicial do jogo."""
    print("=" * 50)
    print("🎲 Bem-vindo ao Jogo da Adivinhação 🎲")
    print("Tente adivinhar o número sorteado entre 1 e 100.")
    print(f"Você tem 10 tentativas. Se acertar, ganha R$ {PREMIO:,.2f}! 🏆")
    print("=" * 50)


def sortear_numero() -> int:
    """Sorteia um número entre 1 e 100."""
    return random.randint(1, 100)


def obter_tentativa(tentativas_restantes: int) -> int:
    """Solicita um número ao usuário, garantindo que seja válido."""
    while True:
        try:
            valor = int(input(f"\nDigite seu palpite (tentativas restantes: {tentativas_restantes}): "))
            if 1 <= valor <= 100:
                return valor
            else:
                print("⚠️ O número deve estar entre 1 e 100.")
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números inteiros.")


def jogar() -> None:
    """Executa a lógica principal do jogo."""
    exibir_boas_vindas()
    numero_secreto = sortear_numero()
    tentativas = 10

    for rodada in range(1, tentativas + 1):
        palpite = obter_tentativa(tentativas - rodada + 1)

        if palpite == numero_secreto:
            print("\n🎉 Parabéns! Você acertou o número!")
            print(f"🏆 Você ganhou R$ {PREMIO:,.2f} reais!")
            sys.exit(0)
        elif palpite < numero_secreto:
            print("➡️ O número secreto é MAIOR.")
        else:
            print("⬅️ O número secreto é MENOR.")

    print("\n❌ Suas chances acabaram! Você perdeu.")
    print(f"O número secreto era: {numero_secreto}")


if __name__ == "__main__":
    jogar()
