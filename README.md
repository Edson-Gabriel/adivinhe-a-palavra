# 🎮 Adivinhe a Palavra

Um jogo de terminal divertido e interativo, inspirado no clássico "Jogo da Forca". Este projeto foi desenvolvido em Python com o objetivo de aplicar conceitos fundamentais de programação, como consumo de APIs, tratamento de dados, modularização de código e estruturação de loops lógicos.

## ✨ Funcionalidades

* **Palavras Dinâmicas:** Consome a API pública do [Dicionário Aberto](https://api.dicionario-aberto.net/) para sortear uma palavra aleatória a cada nova partida.
* **Tratamento de Texto Avançado:** Utiliza a biblioteca `unicodedata` para remover acentos e caracteres especiais das palavras vindas da API, garantindo que a validação das letras digitadas funciona perfeitamente.
* **Validação de Input:** O sistema verifica se o usuário introduziu exatamente uma letra do alfabeto, impedindo erros com números, símbolos ou entradas vazias.
* **Arquitetura Modular:** O código está dividido em módulos (`main.py`, `api_request.py`, `validacoes.py`), respeitando o Princípio da Responsabilidade Única e facilitando a manutenção e leitura.
* **Replayability:** Sistema de ciclos de repetição (loops) que permite ao usuário jogar várias partidas consecutivas sem precisar reiniciar o script.

## 🛠️ Tecnologias e Bibliotecas Utilizadas

* **Python 3.13.12:** Linguagem principal do projeto.
* **`requests`:** Biblioteca externa para fazer as requisições HTTP à API.
* **`unicodedata`:** Biblioteca nativa para a normalização e remoção de acentos das strings.
* **`os`:** Biblioteca nativa utilizada para limpar o terminal a cada atualização do jogo, proporcionando uma interface de texto mais limpa.

## 📁 Estrutura do Projeto

* `main.py`: O arquivo principal que orquestra o jogo, gerencia as tentativas, os inputs do usuário e o estado atual da palavra formada.
* `api_request.py`: Módulo dedicado exclusivamente à comunicação com a internet e à limpeza da palavra obtida. Possui um sistema de *fallback* (palavra de emergência) caso a API esteja inacessível.
* `validacoes.py`: Módulo que contém as regras lógicas para validar as entradas do usuário e verificar se a condição de vitória foi alcançada.

## 🚀 Como Executar o Projeto

**1. Clonar o repositório:**
Abra o seu terminal e execute:
```bash
git clone [https://github.com/Edson-Gabriel/adivinhe-a-palavra.git](https://github.com/Edson-Gabriel/adivinhe-a-palavra.git)
cd adivinhe-a-palavra
```

**2. Instalar as dependências:**
Este projeto utiliza a biblioteca `requests`, que não vem instalada por padrão no Python. Para a instalar, execute:
```bash
pip install requests
```

**3. Iniciar o jogo:**
Execute o arquivo principal do projeto:
```bash
python main.py
```

## 👨‍💻 Autor

Desenvolvido por **Edson Gabriel** como parte dos meus estudos e evolução contínua em programação Python.
