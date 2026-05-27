import os
import time
import pandas as pd
from agente import analisar_abstract

ENTRADA = "data/artigos_exemplo.csv"
SAIDA = "output/resultado_triagem.csv"


def main():
    print(f"Lendo arquivo de entrada: {ENTRADA}")
    df = pd.read_csv(ENTRADA)
    print(f"Total de artigos a analisar: {len(df)}\n")

    resultados = []
    for i, linha in df.iterrows():
        print(f"[{i+1}/{len(df)}] Analisando: {linha['titulo'][:60]}...")
        resultado = analisar_abstract(linha["abstract"])
        resultado["id"] = linha["id"]
        resultado["titulo"] = linha["titulo"]
        resultados.append(resultado)
        time.sleep(1)

    df_resultado = pd.DataFrame(resultados)
    colunas = ["id", "titulo", "relevancia", "justificativa",
               "populacao_estudada", "modelo_utilizado",
               "desfecho_principal", "limitacao_identificada"]
    df_resultado = df_resultado[colunas]

    os.makedirs("output", exist_ok=True)
    df_resultado.to_csv(SAIDA, index=False, encoding="utf-8")

    print(f"\nResultado salvo em: {SAIDA}")
    print("\nResumo de classificacoes:")
    print(df_resultado["relevancia"].value_counts())


if __name__ == "__main__":
    main()