

# Sistema de Controle de Notas de Alunos

Este é um sistema de console (executado via terminal) desenvolvido em Python para gerenciar as notas de alunos. O programa permite cadastrar alunos, lançar notas em diferentes disciplinas, calcular médias, remover registros e gerar relatórios.

Toda a informação é salva localmente em um arquivo de texto (`alunos.txt`), garantindo que os dados persistam entre as execuções do programa.

## Principais Funcionalidades

  * **Cadastro de Alunos:** Adiciona novos alunos ao sistema.
  * **Lançamento de Notas:** Permite adicionar múltiplas notas para um aluno em uma disciplina específica.
  * **Visualização Detalhada:** Exibe todas as notas, a média por disciplina e a média final de um aluno.
  * **Cálculo de Média Final:** Calcula a média geral de um aluno com base nas médias de suas disciplinas.
  * **Remoção de Registros:** Funcionalidade para remover um aluno completo ou apenas uma disciplina de um aluno.
  * **Persistência de Dados:** As informações são carregadas de um arquivo `alunos.txt` no início e salvas no mesmo arquivo ao sair.
  * **Geração de Relatório:** Cria um arquivo `relatorio_alunos.txt` com um resumo completo de todos os alunos cadastrados.

## Como Executar o Programa

1.  **Pré-requisito:** É necessário ter o Python 3 instalado em sua máquina.
2.  **Salvar o código:** Salve o código-fonte em um arquivo chamado `programa_notas.py`.
3.  **Executar via terminal:** Abra um terminal ou prompt de comando, navegue até o diretório onde você salvou o arquivo e execute o seguinte comando:
    ```bash
    python programa_notas.py
    ```
4.  **Interagir com o menu:** O programa exibirá um menu com as opções disponíveis. Basta digitar o número da opção desejada e pressionar Enter.

## Explicação das Funcionalidades

O sistema é operado através de um menu numérico. Abaixo está o detalhamento de cada opção:

### 1\. Cadastrar Aluno

  - Solicita o nome do aluno.
  - Adiciona o aluno ao sistema com uma estrutura de dados vazia, pronta para receber notas.
  - Verifica se o aluno já existe para evitar duplicatas.

### 2\. Lançar Notas

  - Primeiro, solicita o nome do aluno e o nome da disciplina.
  - Em seguida, permite que o usuário digite várias notas, uma por vez.
  - As notas devem ser valores numéricos entre 0 e 10.
  - Para finalizar o lançamento, o usuário deve digitar `f`.
  - As notas são adicionadas à disciplina do aluno especificado.

### 3\. Visualizar Dados de um Aluno

  - Pede o nome do aluno que se deseja consultar.
  - Exibe um relatório detalhado na tela, contendo:
      - Nome do aluno.
      - Lista de disciplinas cursadas.
      - Todas as notas de cada disciplina.
      - A média calculada para cada disciplina.
      - A média final do aluno.

### 4\. Calcular Média Final de um Aluno

  - Solicita o nome do aluno.
  - Calcula a média final do aluno, que é a média aritmética das médias de todas as suas disciplinas.
  - O resultado é armazenado nos dados do aluno e exibido na tela. Esta média também será salva no arquivo `alunos.txt`.

### 5\. Gerar Relatório de Todos os Alunos

  - Esta opção não requer nenhuma entrada do usuário.
  - Ela cria (ou sobrescreve) um arquivo chamado `relatorio_alunos.txt`.
  - Este arquivo contém um relatório completo e formatado de todos os alunos cadastrados, ordenados por nome, com suas respectivas disciplinas, notas e médias. É ideal para arquivamento ou impressão.

### 6\. Remover Aluno

  - Solicita o nome do aluno a ser removido.
  - Pede uma confirmação (`s/n`) para garantir que a exclusão não seja acidental.
  - Se confirmado, remove permanentemente o aluno e todos os seus dados do sistema.

### 7\. Remover Disciplina de um Aluno

  - Solicita o nome do aluno e, em seguida, o nome da disciplina a ser removida.
  - Após a confirmação do usuário, remove a disciplina e todas as suas notas associadas àquele aluno.
  - A média final do aluno é recalculada automaticamente para refletir a remoção.

### 8\. Sair

  - Encerra o programa.
  - Antes de fechar, **salva automaticamente todas as alterações** (novos alunos, notas, remoções) no arquivo `alunos.txt`, garantindo a persistência dos dados.

## Estrutura do Arquivo de Dados (`alunos.txt`)

O arquivo de dados gerado tem um formato simples e legível por humanos, onde cada linha representa um aluno. A estrutura é a seguinte:

`NomeAluno;Disciplina1:nota1,nota2;Disciplina2:nota3,nota4;media_final:valor_media`

  - **`;` (ponto e vírgula):** Separa o nome do aluno, as disciplinas e a média final.
  - **`:` (dois pontos):** Separa o nome da disciplina de suas notas.
  - **`,` (vírgula):** Separa as diferentes notas dentro de uma mesma disciplina.

## Módulo `gerenciador_arquivos.py`

O sistema foi modularizado para melhor organização do código, separando as funções de manipulação de arquivos em um módulo independente. Este módulo é responsável por toda a persistência de dados do sistema.

### Funcionalidades do Módulo

O arquivo `gerenciador_arquivos.py` contém três funções principais:

#### `carregar_dados()`
- **Propósito:** Carrega os dados dos alunos a partir do arquivo `alunos.txt` no início da execução do programa.
- **Funcionamento:** 
  - Verifica se o arquivo existe
  - Lê cada linha e converte o formato texto para a estrutura de dados Python (dicionário)
  - Retorna um dicionário com todos os alunos cadastrados e suas informações
- **Tratamento de Erros:** Se o arquivo não existir, retorna um dicionário vazio para inicialização

#### `salvar_dados(alunos)`
- **Propósito:** Salva todos os dados dos alunos no arquivo `alunos.txt` ao encerrar o programa ou quando necessário.
- **Parâmetros:** Recebe o dicionário `alunos` com todos os dados em memória
- **Funcionamento:**
  - Converte a estrutura de dados Python para o formato de texto especificado
  - Sobrescreve o arquivo `alunos.txt` com as informações atualizadas
  - Garante a persistência dos dados entre execuções

#### `gerar_relatorio_txt(alunos)`
- **Propósito:** Cria um relatório completo e formatado de todos os alunos em arquivo separado.
- **Parâmetros:** Recebe o dicionário `alunos` com todos os dados
- **Funcionamento:**
  - Gera o arquivo `relatorio_alunos.txt` com formatação legível
  - Organiza os alunos em ordem alfabética
  - Inclui todas as disciplinas, notas individuais, médias por disciplina e média final
- **Utilidade:** Ideal para arquivamento, impressão ou consulta externa

### Vantagens da Modularização

1. **Separação de Responsabilidades:** O arquivo principal (`programa_notas.py`) foca na lógica de negócio e interface com usuário
2. **Reutilização:** As funções de arquivo podem ser facilmente reutilizadas em outros projetos
3. **Manutenibilidade:** Alterações na persistência de dados ficam isoladas em um módulo específico
4. **Conformidade PEP 8:** Melhora a organização e legibilidade do código