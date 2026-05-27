# Agente de Triagem de Literatura para Revisao Sistematica

Projeto que utiliza um modelo de linguagem (Google Gemini) para apoiar a triagem inicial de artigos cientificos em revisoes sistematicas na area de farmacologia.

## Contexto

Este projeto nasce do meu trabalho de Iniciacao Cientifica em "Revisao Sistematica sobre a Modelagem Computacional da Resposta a Medicamentos no Tratamento da Hipertensao Arterial Sistemica com Enfase em Farmacocinetica e no Uso de Captopril".

Revisoes sistematicas exigem a triagem manual de centenas a milhares de abstracts — um processo lento, caro e sujeito a fadiga do revisor. Este agente nao substitui o pesquisador, mas reduz a carga de triagem inicial, classificando artigos por relevancia e extraindo informacoes estruturadas.

## O que o agente faz

Para cada abstract de entrada, o agente retorna um JSON estruturado com:

- Classificacao de relevancia (ALTA / MEDIA / BAIXA / NENHUMA)
- Justificativa em uma frase
- Populacao estudada
- Modelo PK/PD utilizado (se houver)
- Desfecho principal
- Limitacao identificada

## Arquitetura

CSV de abstracts -> main.py -> agente.py -> Gemini API -> JSON estruturado -> CSV de saida

## Como rodar

1. Clone o repositorio e entre na pasta.
2. Crie um ambiente virtual e ative-o:

       python -m venv venv
       venv\Scripts\activate

3. Instale as dependencias:

       pip install -r requirements.txt

4. Copie `.env.example` para `.env` e adicione sua chave do Gemini (obtida em aistudio.google.com).
5. Execute:

       python src/main.py

O resultado e salvo em `output/resultado_triagem.csv`.

## Decisoes tecnicas

- **Modelo escolhido:** Gemini 2.5 Flash, pelo bom custo-beneficio (free tier generoso) e latencia baixa adequada para processamento em lote.
- **Saida estruturada em JSON:** facilita parsing e integracao com pipelines de analise. O prompt foi desenhado para forcar resposta em JSON puro, com tratamento de erro caso o modelo retorne markdown.
- **Sem RAG ou embeddings:** abstracts cabem confortavelmente no contexto do modelo, e o escopo do projeto nao justifica a complexidade adicional.
- **Pausa entre chamadas:** time.sleep(1) para evitar rate limit no free tier.
- **Gestao de credenciais:** chave de API gerenciada via `.env` (excluido do controle de versao pelo `.gitignore`), com `.env.example` documentando o formato esperado.

## Limitacoes conhecidas

- Nao foi validado contra triagem manual de revisores humanos (ausencia de gold standard).
- O modelo pode alucinar campos quando o abstract e ambiguo ou fora do dominio.
- Nao ha cache: rodar duas vezes consome a cota duas vezes.
- O criterio de relevancia esta acoplado ao tema da minha IC — adaptacao para outros temas exige editar o prompt em `agente.py`.

## Proximos passos

- Validacao contra um conjunto de artigos triados manualmente.
- Implementar cache local (SQLite ou JSON) para evitar chamadas repetidas.
- Adicionar RAG com o texto completo do artigo quando disponivel.
- Interface web simples (Streamlit) para uso por pesquisadores nao-tecnicos.
- Suporte a multiplos modelos (OpenAI, Claude, Gemini) com fallback.

## Stack

- Python 3.10+
- google-generativeai
- pandas
- python-dotenv

## Autor

Rafael Ribeiro do Amaral — Estudante de Ciencia de Dados (FMU), pesquisador de Iniciacao Cientifica em farmacologia quantitativa.