"""
=============================================================================
cultivos.py - Subalgoritmos (funções e procedimentos)
=============================================================================
Implementa as operações CRUD e cálculos sobre a tabela de cultivos.
Cobre o Capítulo 3 (Subalgoritmos) e parte do Capítulo 4 (Estruturas de Dados).

Estruturas utilizadas:
- Lista: a tabela de cultivos (tabela_cultivos = [])
- Dicionário: cada cultivo individual
- Tupla: retorno de múltiplos valores em calculos estatísticos
=============================================================================
"""


def _proximo_id(tabela: list) -> int:
    """Função auxiliar que retorna o próximo ID incremental."""
    if not tabela:
        return 1
    return max(c["id"] for c in tabela) + 1


def cadastrar_cultivo(
    tabela: list,
    cultura: str,
    estado: str,
    area_ha: float,
    produtividade_ton_ha: float,
    ano_safra: int,
) -> dict:
    """
    Função com passagem de parâmetros que cadastra um novo cultivo.
    Retorna o dicionário do cultivo cadastrado.
    """
    cultivo = {
        "id": _proximo_id(tabela),
        "cultura": cultura.title(),
        "estado": estado.upper(),
        "area_ha": float(area_ha),
        "produtividade_ton_ha": float(produtividade_ton_ha),
        "ano_safra": int(ano_safra),
        "producao_total_ton": round(float(area_ha) * float(produtividade_ton_ha), 2),
    }
    tabela.append(cultivo)
    return cultivo


def listar_cultivos(tabela: list) -> None:
    """
    Procedimento (sem retorno) que imprime a tabela de cultivos
    formatada de forma clara e utilizável via prompt.
    """
    if not tabela:
        print("Nenhum cultivo cadastrado.")
        return

    print("\n{:<4} {:<15} {:<8} {:>10} {:>15} {:>10} {:>15}".format(
        "ID", "Cultura", "UF", "Área(ha)", "Prod(ton/ha)", "Safra", "Prod.Total(t)"
    ))
    print("-" * 85)
    for c in tabela:
        print("{:<4} {:<15} {:<8} {:>10.2f} {:>15.2f} {:>10} {:>15.2f}".format(
            c["id"],
            c["cultura"][:15],
            c["estado"],
            c["area_ha"],
            c["produtividade_ton_ha"],
            c["ano_safra"],
            c["producao_total_ton"],
        ))
    print("-" * 85)


def atualizar_cultivo(tabela: list, id_cultivo: int, campos: dict) -> bool:
    """
    Atualiza campos de um cultivo específico.
    Retorna True se encontrou e atualizou, False caso contrário.
    """
    for c in tabela:
        if c["id"] == id_cultivo:
            c.update(campos)
            # Recalcula a produção total
            c["producao_total_ton"] = round(
                c["area_ha"] * c["produtividade_ton_ha"], 2
            )
            return True
    return False


def excluir_cultivo(tabela: list, id_cultivo: int) -> bool:
    """Remove um cultivo pelo ID. Retorna True/False."""
    for i, c in enumerate(tabela):
        if c["id"] == id_cultivo:
            tabela.pop(i)
            return True
    return False


def filtrar_por_cultura(tabela: list, cultura: str) -> list:
    """Retorna lista de cultivos filtrados por nome de cultura."""
    cultura_busca = cultura.strip().lower()
    return [c for c in tabela if c["cultura"].lower() == cultura_busca]


def calcular_produtividade_total(tabela: list) -> float:
    """Retorna a soma da produção total em toneladas."""
    if not tabela:
        return 0.0
    return sum(c["producao_total_ton"] for c in tabela)


def calcular_media_produtividade(tabela: list) -> float:
    """Retorna a média de produtividade (ton/ha)."""
    if not tabela:
        return 0.0
    return sum(c["produtividade_ton_ha"] for c in tabela) / len(tabela)


def estatisticas_cultura(tabela: list, cultura: str) -> tuple:
    """
    Função que retorna uma TUPLA com estatísticas de uma cultura específica.
    Retorna: (qtd_registros, area_total, producao_total, produtividade_media)
    """
    filtrados = filtrar_por_cultura(tabela, cultura)
    if not filtrados:
        return (0, 0.0, 0.0, 0.0)

    qtd = len(filtrados)
    area_total = sum(c["area_ha"] for c in filtrados)
    producao_total = sum(c["producao_total_ton"] for c in filtrados)
    produtividade_media = (
        sum(c["produtividade_ton_ha"] for c in filtrados) / qtd
    )
    return (qtd, area_total, producao_total, produtividade_media)


def ranking_cultivos(tabela: list, top_n: int = 5) -> list:
    """
    Retorna lista ordenada por produtividade (maior -> menor).
    Parâmetro top_n com valor padrão de 5.
    """
    ordenados = sorted(
        tabela, key=lambda c: c["produtividade_ton_ha"], reverse=True
    )
    return ordenados[:top_n]
