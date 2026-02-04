# Crypto Lab

Crypto Lab é um laboratório de criptografia com foco educacional, que permite aplicar diferentes métodos clássicos de criptografia em textos, de forma individual ou em sequência, por meio de uma interface web integrada a uma API REST.

O projeto foi desenvolvido com separação clara entre frontend e backend, simulando um ambiente de acesso restrito e reforçando a ideia de manipulação controlada de informações.

# Inspiração

A ideia do projeto surgiu a partir da leitura do livro “A Droga da Obediência”, de Pedro Bandeira.

Na obra, o grupo de estudantes conhecido como Os Karas utiliza um método de criptografia chamado Tênis Polar para se comunicar secretamente.
Esse conceito serviu como ponto de partida para o desenvolvimento do Crypto Lab, que explora cifras clássicas e permite combiná-las em um pipeline de criptografia.

O método Tênis Polar está implementado no projeto como uma das opções disponíveis.

# Funcionalidades

Criptografia de textos usando diferentes métodos clássicos

Aplicação de múltiplas cifras em sequência (pipeline)

Interface web integrada a uma API REST

Separação entre frontend e backend

Interface temática com animações de ativação

Suporte aos seguintes métodos:

Cifra de César

Atbash

Vigenère

Tênis Polar

# Métodos de Criptografia
## Cifra de César

A Cifra de César é um método de substituição simples que consiste em deslocar cada letra do texto um número fixo de posições no alfabeto.

Exemplo com deslocamento 3:

A → D

B → E

Z → C

No Crypto Lab, o deslocamento é definido pelo usuário, permitindo variações da cifra.

## Atbash

Atbash é uma cifra de substituição baseada na inversão do alfabeto.

Cada letra é substituída pela sua correspondente na posição oposta:

A ↔ Z

B ↔ Y

C ↔ X

Esse método não utiliza chave nem deslocamento, pois o mapeamento é fixo.

## Vigenère

A cifra de Vigenère é uma cifra polialfabética que utiliza uma palavra-chave para criptografar o texto.

Cada letra da chave determina o deslocamento aplicado à letra correspondente do texto.
A chave se repete até cobrir todo o conteúdo.

Esse método é mais seguro que a Cifra de César por variar o deslocamento ao longo do texto.

## Tênis Polar

O método Tênis Polar é uma cifra de substituição simples baseada em pares fixos de letras.

Ele utiliza como base as palavras TÊNIS e POLAR, onde cada letra de TÊNIS é substituída exclusivamente pela letra correspondente em POLAR.

### Mapa de substituição:

T → P

E → O

N → L

I → A

S → R

A substituição ocorre somente nesse sentido.

### Exemplo:

Texto original:
ATENAS

Substituições:

A (não pertence ao conjunto TÊNIS) → permanece A

T → P

E → O

N → L

A → A

S → R

Resultado:
APOLAR

Esse método foi inspirado no livro A Droga da Obediência, de Pedro Bandeira, onde o grupo Os Karas utiliza o Tênis Polar como forma de comunicação secreta.

# Tecnologias Utilizadas
## Frontend

React

JavaScript

CSS

Fetch API

## Backend

Python

FastAPI

Pydantic

Uvicorn

# API
## Endpoint

POST /encrypt

Aplica uma sequência de métodos de criptografia a um texto.

## Exemplo de requisição
{
  "texto": "SEGREDO",
  "metodos": [
    { "tipo": "cesar", "deslocamento": 3 },
    { "tipo": "tenis_polar" }
  ]
}

## Exemplo de resposta
{
  "resultado": "..."
}

# Execução do Projeto
## Backend
cd backend
python -m uvicorn app:app --reload


## A API ficará disponível em:

http://127.0.0.1:8000

## Frontend
cd frontend
npm install
npm run dev

# Objetivo

O Crypto Lab tem como objetivo servir como projeto educacional e de portfólio, demonstrando:

Integração frontend e backend

Organização de código

Aplicação de conceitos clássicos de criptografia

Referência criativa a literatura brasileira

# Autor

Ivan Francisco Santos da Silva

Estudante de Engenharia de Software na Universidade Federal de Mato Grosso do Sul e licenciando em Música pela Faculdade Batista do Seminário do Sul.

Este projeto foi desenvolvido com fins educacionais, como parte do meu processo de aprendizado em programação, organização de software e segurança da informação.