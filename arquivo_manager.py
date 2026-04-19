"""
=============================================================================
arquivo_manager.py - Manipulação de Arquivos (Capítulo 5)
=============================================================================
Cobre:
- Leitura e escrita em JSON
- Escrita em arquivo TXT (relatório)
=============================================================================
"""

import json
import os
from datetime import datetime


def salvar_json(dados: list, caminho: str) -> None:
    """
    Persiste a tabela de cultivos em um arquivo JSON.
    Procedimento (não retorna valor).
    """
    try:
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    except Exception as erro:
        print(f"Erro ao salvar JSON: {erro}")


def carregar_json(caminho: str):
    """
    Carrega a tabela de cultivos de um arquivo JSON.
    Retorna lista de dicionários ou None se arquivo inválido/inexistente.
    """
    if not os.path.exists(caminho):
        return None
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        return dados if isinstance(dados, list) else None
    except (json.JSONDecodeError, Exception) as erro:
        print(f"Erro ao carregar JSON: {erro}")
        return None


def gerar_relatorio_txt(tabela: list, caminho: str) -> None:
    """
    Gera um relatório formatado em texto puro (.txt) com todos os cultivos
    e estatísticas consolidadas.
    """
    try:
        with open(caminho, "w", encoding="utf-8") as arquivo:
            # Cabeçalho
            arquivo.write("=" * 75 + "\n")
            arquivo.write("FARMTECH SOLUTIONS - RELATÓRIO DE CULTIVOS AGRÍCOLAS\n")
            arquivo.write("=" * 75 + "\n")
            arquivo.write(
                f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
            )
            arquivo.write(f"Total de registros: {len(tabela)}\n")
            arquivo.write("=" * 75 + "\n\n")

            if not tabela:
                arquivo.write("Nenhum cultivo cadastrado.\n")
                return

            # Tabela de cultivos
            arquivo.write(
                "{:<4} {:<15} {:<4} {:>10} {:>12} {:>6} {:>14}\n".format(
                    "ID", "Cultura", "UF", "Area(ha)",
                    "Prod(t/ha)", "Safra", "Prod.Total(t)"
                )
            )
            arquivo.write("-" * 75 + "\n")
            for c in tabela:
                arquivo.write(
                    "{:<4} {:<15} {:<4} {:>10.2f} {:>12.2f} {:>6} {:>14.2f}\n".format(
                        c["id"],
                        c["cultura"][:15],
                        c["estado"],
                        c["area_ha"],
                        c["produtividade_ton_ha"],
                        c["ano_safra"],
                        c["producao_total_ton"],
                    )
                )
            arquivo.write("-" * 75 + "\n\n")

            # Estatísticas consolidadas
            arquivo.write("ESTATÍSTICAS CONSOLIDADAS\n")
            arquivo.write("-" * 75 + "\n")

            area_total = sum(c["area_ha"] for c in tabela)
            producao_total = sum(c["producao_total_ton"] for c in tabela)
            prod_media = sum(c["produtividade_ton_ha"] for c in tabela) / len(tabela)

            arquivo.write(f"Área total plantada: {area_total:,.2f} ha\n")
            arquivo.write(f"Produção total:      {producao_total:,.2f} toneladas\n")
            arquivo.write(f"Produtividade média: {prod_media:.2f} ton/ha\n\n")

            # Agrupamento por cultura (uso de dicionário como tabela de memória)
            por_cultura = {}
            for c in tabela:
                chave = c["cultura"]
                if chave not in por_cultura:
                    por_cultura[chave] = {"qtd": 0, "area": 0.0, "producao": 0.0}
                por_cultura[chave]["qtd"] += 1
                por_cultura[chave]["area"] += c["area_ha"]
                por_cultura[chave]["producao"] += c["producao_total_ton"]

            arquivo.write("PRODUÇÃO POR CULTURA\n")
            arquivo.write("-" * 75 + "\n")
            arquivo.write("{:<15} {:>8} {:>15} {:>20}\n".format(
                "Cultura", "Qtd", "Área Total(ha)", "Produção Total(t)"
            ))
            arquivo.write("-" * 75 + "\n")
            for cultura, stats in sorted(por_cultura.items()):
                arquivo.write("{:<15} {:>8} {:>15.2f} {:>20.2f}\n".format(
                    cultura[:15], stats["qtd"], stats["area"], stats["producao"]
                ))

            arquivo.write("\n" + "=" * 75 + "\n")
            arquivo.write("Fim do relatório.\n")
    except Exception as erro:
        print(f"Erro ao gerar relatório: {erro}")
