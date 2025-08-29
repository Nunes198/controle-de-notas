import os

# Define o nome do arquivo de dados
NOME_ARQUIVO_DADOS = 'alunos.txt'


def salvar_dados(alunos):
    """
    Salva os dados dos alunos em um arquivo de texto.

    Args:
        alunos (dict): Dicionário contendo os dados dos alunos.
    """
    try:
        with open(NOME_ARQUIVO_DADOS, 'w', encoding='utf-8') as arquivo:
            for nome_aluno, dados_aluno in alunos.items():
                linha = f"{nome_aluno}"
                for disciplina, notas in dados_aluno['disciplinas'].items():
                    # Converte a lista de notas para uma string
                    # separada por vírgulas
                    notas_str = ','.join(map(str, notas))
                    linha += f";{disciplina}:{notas_str}"

                # Adiciona a média final, se existir
                if 'media_final' in dados_aluno:
                    linha += f";media_final:{dados_aluno['media_final']}"

                arquivo.write(linha + '\n')
        print(f"\nDados salvos com sucesso em '{NOME_ARQUIVO_DADOS}'.")
    except IOError as e:
        print(f"\nErro ao salvar o arquivo: {e}")


def carregar_dados():
    """
    Carrega os dados dos alunos de um arquivo de texto.

    Returns:
        dict: Dicionário contendo os dados dos alunos.
    """
    alunos = {}
    if not os.path.exists(NOME_ARQUIVO_DADOS):
        print(f"\nArquivo '{NOME_ARQUIVO_DADOS}' não encontrado.")
        print("Iniciando com dados vazios.")
        return alunos

    try:
        with open(NOME_ARQUIVO_DADOS, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if not linha:
                    continue

                partes = linha.split(';')
                nome_aluno = partes[0]
                alunos[nome_aluno] = {'disciplinas': {}, 'media_final': 0.0}

                # Processa as disciplinas e notas
                for parte_disciplina in partes[1:]:
                    if ':' in parte_disciplina:
                        disciplina, notas_str = parte_disciplina.split(':', 1)
                        if 'media_final' in disciplina:
                            # Se for a média final, salva no dicionário
                            # principal
                            try:
                                media_str = notas_str
                                media = float(media_str)
                                alunos[nome_aluno]['media_final'] = media
                            except (ValueError, IndexError):
                                continue  # Ignora se a conversão falhar
                        else:
                            # Se for uma disciplina, processa as notas
                            try:
                                lista_notas = notas_str.split(',')
                                notas = []
                                for nota in lista_notas:
                                    if nota:
                                        notas.append(float(nota))
                                dados = alunos[nome_aluno]['disciplinas']
                                dados[disciplina] = notas
                            except ValueError:
                                msg = "Aviso: Ignorando notas inválidas para "
                                msg += f"{nome_aluno} em {disciplina}."
                                print(msg)

    except IOError as e:
        print(f"\nErro ao carregar o arquivo: {e}")
    except IndexError:
        msg = f"\nErro de formato no arquivo '{NOME_ARQUIVO_DADOS}'."
        msg += " Verifique a integridade dos dados."
        print(msg)

    return alunos


def gerar_relatorio_txt(alunos):
    """
    Gera um relatório completo de todos os alunos e salva em um arquivo.

    Args:
        alunos (dict): Dicionário contendo os dados dos alunos.
    """
    nome_relatorio = "relatorio_alunos.txt"
    try:
        with open(nome_relatorio, 'w', encoding='utf-8') as arquivo:
            arquivo.write("="*60 + "\n")
            arquivo.write("                Relatório de Notas dos Alunos\n")
            arquivo.write("="*60 + "\n\n")

            if not alunos:
                arquivo.write("Nenhum aluno cadastrado.\n")
            else:
                # Ordena os alunos por nome para o relatório
                for nome_aluno in sorted(alunos.keys()):
                    dados_aluno = alunos[nome_aluno]
                    arquivo.write(f"Nome do Aluno: {nome_aluno}\n")
                    arquivo.write("-" * 50 + "\n")

                    if not dados_aluno['disciplinas']:
                        arquivo.write("  Nenhuma nota lançada.\n")
                    else:
                        disciplinas = dados_aluno['disciplinas']
                        for disciplina, notas in disciplinas.items():
                            if notas:
                                media_disciplina = sum(notas) / len(notas)
                            else:
                                media_disciplina = 0
                            arquivo.write(f"  Disciplina: {disciplina}\n")
                            notas_str = ', '.join(map(str, notas))
                            arquivo.write(f"    Notas: {notas_str}\n")
                            texto_media = "    Média da Disciplina: "
                            texto_media += f"{media_disciplina:.2f}\n\n"
                            arquivo.write(texto_media)

                    media_final = dados_aluno['media_final']
                    arquivo.write(f"  Média Final: {media_final:.2f}\n")
                    arquivo.write("="*50 + "\n\n")

        print(f"\nRelatório gerado com sucesso em '{nome_relatorio}'.")
    except IOError as e:
        print(f"\nErro ao gerar o relatório: {e}")
