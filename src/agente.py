"""
Agente de triagem de literatura cientifica para revisoes sistematicas.
Recebe um abstract e retorna classificacao estruturada em JSON.
"""

import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

MODELO = "gemini-2.5-flash"

PROMPT_BASE = """Voce e um revisor de literatura cientifica especializado em farmacologia, com foco em modelagem farmacocinetica (PK) e farmacodinamica (PD) de medicamentos anti-hipertensivos.

Analise o abstract a seguir e classifique sua relevancia para uma revisao sistematica sobre:
"Modelagem computacional da resposta a medicamentos no tratamento da Hipertensao Arterial Sistemica, com enfase em farmacocinetica e no uso de Captopril."

Criterios de relevancia:
- ALTA: o estudo aborda modelagem PK ou PK/PD de captopril ou outros inibidores da ECA.
- MEDIA: aborda modelagem PK/PD de outros anti-hipertensivos, ou variabilidade interindividual em resposta a anti-hipertensivos.
- BAIXA: aborda hipertensao sem modelagem computacional, ou modelagem PK/PD em outras areas terapeuticas.
- NENHUMA: nao relacionado ao tema.

Retorne EXCLUSIVAMENTE um JSON valido, sem texto adicional, com a seguinte estrutura:
{
  "relevancia": "ALTA" | "MEDIA" | "BAIXA" | "NENHUMA",
  "justificativa": "uma frase explicando a classificacao",
  "populacao_estudada": "descricao breve ou 'nao informado'",
  "modelo_utilizado": "tipo de modelo PK/PD ou 'nenhum'",
  "desfecho_principal": "desfecho clinico ou farmacologico relatado",
  "limitacao_identificada": "principal limitacao do estudo ou 'nao identificada'"
}

Abstract a analisar:
\"\"\"
{abstract}
\"\"\"
"""


def analisar_abstract(abstract: str) -> dict:
    """Envia um abstract ao Gemini e retorna o resultado da triagem."""
    modelo = genai.GenerativeModel(MODELO)
    prompt = PROMPT_BASE.replace("{abstract}", abstract)

    try:
        resposta = modelo.generate_content(prompt)
        texto = resposta.text.strip()

        if texto.startswith("```"):
            texto = texto.split("```")[1]
            if texto.startswith("json"):
                texto = texto[4:]
            texto = texto.strip()

        return json.loads(texto)

    except json.JSONDecodeError as e:
        return {
            "relevancia": "ERRO",
            "justificativa": f"Falha ao parsear JSON: {str(e)}",
            "populacao_estudada": "",
            "modelo_utilizado": "",
            "desfecho_principal": "",
            "limitacao_identificada": ""
        }
    except Exception as e:
        return {
            "relevancia": "ERRO",
            "justificativa": f"Erro na chamada da API: {str(e)}",
            "populacao_estudada": "",
            "modelo_utilizado": "",
            "desfecho_principal": "",
            "limitacao_identificada": ""
        }