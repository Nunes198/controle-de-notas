from gerenciador_arquivos import (
    salvar_dados,
    carregar_dados,
    gerar_relatorio_txt
)


def exibir_menu():
    """
    Exibe o menu principal do programa.
    """
    print("\n" + "="*40)
    print("      Sistema de Controle de Notas")
    print("="*40)
    print("1. Cadastrar Aluno")
    print("2. Lançar Notas")
    print("3. Visualizar Dados de um Aluno")
    print("4. Calcular Média Final de um Aluno")
    print("5. Gerar Relatório de Todos os Alunos")
    print("6. Remover Aluno")
    print("7. Remover Disciplina de um Aluno")
    print("8. Sair")
    print("="*40)


def cadastrar_aluno(alunos):
    """
    Permite cadastrar um novo aluno.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = input("\nDigite o nome do aluno: ").strip().title()
    if nome_aluno in alunos:
        print("Aviso: Este aluno já está cadastrado.")
    else:
        alunos[nome_aluno] = {'disciplinas': {}, 'media_final': 0.0}
        print(f"\nAluno '{nome_aluno}' cadastrado com sucesso!")
    return alunos


def lancar_notas(alunos):
    """
    Permite lançar notas para um aluno em uma disciplina.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = (
        input("\nDigite o nome do aluno para lançar notas: ")
        .strip()
        .title()
    )
    if nome_aluno not in alunos:
        print("\nErro: Aluno não encontrado.")
        print("Por favor, cadastre o aluno primeiro.")
        return alunos

    disciplina = input("Digite o nome da disciplina: ").strip().title()

    # Valida a entrada de notas
    notas = []
    while True:
        entrada = input("Digite a nota (ou 'f' para finalizar): ")
        if entrada.lower() == 'f':
            break
        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("Aviso: A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número ou 'f'.")

    if notas:
        if disciplina not in alunos[nome_aluno]['disciplinas']:
            alunos[nome_aluno]['disciplinas'][disciplina] = []
        alunos[nome_aluno]['disciplinas'][disciplina].extend(notas)
        print(f"\nNotas lançadas para '{nome_aluno}' em '{disciplina}'.")
    else:
        print("Nenhuma nota foi lançada.")

    return alunos


def visualizar_aluno(alunos):
    """
    Exibe os dados detalhados de um aluno.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = (
        input("\nDigite o nome do aluno para visualizar: ")
        .strip()
        .title()
    )
    if nome_aluno not in alunos:
        print("\nErro: Aluno não encontrado.")
        return

    dados_aluno = alunos[nome_aluno]
    print("\n" + "="*40)
    print(f"       Dados do Aluno: {nome_aluno}")
    print("="*40)
    if not dados_aluno['disciplinas']:
        print("Nenhuma nota lançada para este aluno.")
    else:
        for disciplina, notas in dados_aluno['disciplinas'].items():
            print(f"Disciplina: {disciplina}")
            print(f"Notas: {', '.join(map(str, notas))}")
            if notas:
                media_disciplina = sum(notas) / len(notas)
                print(f"Média da Disciplina: {media_disciplina:.2f}")
            else:
                print("Média da Disciplina: 0.00")
            print("-" * 20)

    print(f"Média Final: {dados_aluno['media_final']:.2f}")
    print("="*40)


def calcular_media(alunos):
    """
    Calcula a média final de um aluno com base nas médias das disciplinas.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = (
        input("\nDigite o nome do aluno para calcular a média final: ")
        .strip()
        .title()
    )
    if nome_aluno not in alunos:
        print("\nErro: Aluno não encontrado.")
        return alunos

    disciplinas = alunos[nome_aluno]['disciplinas']
    if not disciplinas:
        print("\nErro: Nenhuma nota lançada para este aluno")
        print("para calcular a média.")
        return alunos

    medias_disciplinas = []
    for notas in disciplinas.values():
        if notas:
            medias_disciplinas.append(sum(notas) / len(notas))

    if medias_disciplinas:
        media_final = sum(medias_disciplinas) / len(medias_disciplinas)
        alunos[nome_aluno]['media_final'] = media_final
        print(f"\nMédia final de '{nome_aluno}' calculada: {media_final:.2f}")
    else:
        alunos[nome_aluno]['media_final'] = 0.0
        msg = "\nNenhuma média de disciplina válida "
        msg += "para calcular a média final."
        print(msg)

    return alunos


def remover_aluno(alunos):
    """
    Remove um aluno do sistema.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = (
        input("\nDigite o nome do aluno que deseja remover: ")
        .strip()
        .title()
    )
    if nome_aluno not in alunos:
        print("\nErro: Aluno não encontrado.")
        return alunos

    msg = f"Tem certeza que deseja remover o aluno '{nome_aluno}'? (s/n): "
    confirmacao = input(msg).lower()
    if confirmacao == 's':
        del alunos[nome_aluno]
        print(f"\nAluno '{nome_aluno}' removido com sucesso.")
    else:
        print("\nOperação de remoção cancelada.")

    return alunos


def remover_disciplina(alunos):
    """
    Remove uma disciplina e suas notas de um aluno específico.

    Args:
        alunos (dict): Dicionário de alunos.
    """
    nome_aluno = (
        input("\nDigite o nome do aluno: ")
        .strip()
        .title()
    )
    if nome_aluno not in alunos:
        print("\nErro: Aluno não encontrado.")
        return alunos

    if not alunos[nome_aluno]['disciplinas']:
        print(f"\nO aluno '{nome_aluno}' não possui disciplinas cadastradas.")
        return alunos

    disciplina_remover = (
        input("Digite o nome da disciplina que deseja remover: ")
        .strip()
        .title()
    )

    if disciplina_remover in alunos[nome_aluno]['disciplinas']:
        msg = "Tem certeza que deseja remover a disciplina "
        msg += f"'{disciplina_remover}' para '{nome_aluno}'? (s/n): "
        confirmacao = input(msg).lower()
        if confirmacao == 's':
            del alunos[nome_aluno]['disciplinas'][disciplina_remover]
            # Recalcula a média final após remover a disciplina
            print(f"\nDisciplina '{disciplina_remover}' removida.")
            alunos = calcular_media_silenciosamente(alunos, nome_aluno)
        else:
            print("\nOperação de remoção cancelada.")
    else:
        print("\nErro: Disciplina não encontrada para este aluno.")

    return alunos


def calcular_media_silenciosamente(alunos, nome_aluno):
    """
    Função interna para recalcular a média de um aluno sem pedir input.
    """
    disciplinas = alunos[nome_aluno]['disciplinas']
    if not disciplinas:
        alunos[nome_aluno]['media_final'] = 0.0
        return alunos

    medias_disciplinas = [sum(n) / len(n) for n in disciplinas.values() if n]

    if medias_disciplinas:
        soma_medias = sum(medias_disciplinas)
        qtd_medias = len(medias_disciplinas)
        alunos[nome_aluno]['media_final'] = soma_medias / qtd_medias
    else:
        alunos[nome_aluno]['media_final'] = 0.0

    return alunos


def main():
    """
    Função principal que gerencia o fluxo do programa.
    """
    alunos = carregar_dados()

    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            alunos = cadastrar_aluno(alunos)
        elif escolha == '2':
            alunos = lancar_notas(alunos)
        elif escolha == '3':
            visualizar_aluno(alunos)
        elif escolha == '4':
            alunos = calcular_media(alunos)
        elif escolha == '5':
            gerar_relatorio_txt(alunos)
        elif escolha == '6':
            alunos = remover_aluno(alunos)
        elif escolha == '7':
            alunos = remover_disciplina(alunos)
        elif escolha == '8':
            print("\nSalvando dados e saindo do programa...")
            salvar_dados(alunos)
            break
        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
