"""
=============================================================================
FARMTECH SOLUTIONS - Sistema de Gestão de Cultivos Agrícolas
=============================================================================
Atividade Python - Gestão do Agronegócio (Capítulos 3 ao 6)
Aluna: Beatriz Guilmo Portela Silva
RM: 568588

Tema do Agronegócio: Monitoramento e gestão de cultivos de soja em
propriedades rurais brasileiras, apoiando o produtor na tomada de decisão
sobre produtividade, área plantada e rentabilidade.

Conteúdos aplicados:
- Cap. 3: Subalgoritmos (funções e procedimentos com passagem de parâmetros)
- Cap. 4: Estruturas de dados (lista, tupla, dicionário, tabela de memória)
- Cap. 5: Manipulação de arquivos (texto .txt e JSON)
- Cap. 6: Conexão com banco de dados Oracle
=============================================================================
"""

from cultivos import (
    cadastrar_cultivo,
    listar_cultivos,
    atualizar_cultivo,
    excluir_cultivo,
    calcular_produtividade_total,
    calcular_media_produtividade,
    ranking_cultivos,
    filtrar_por_cultura,
)
from arquivo_manager import (
    salvar_json,
    carregar_json,
    gerar_relatorio_txt,
)
from banco_oracle import (
    criar_tabela_oracle,
    inserir_oracle,
    consultar_oracle,
    atualizar_oracle,
    excluir_oracle,
    testar_conexao,
)


def exibir_menu():
    """Procedimento que exibe o menu principal (sem retorno)."""
    print("\n" + "=" * 60)
    print("  FARMTECH SOLUTIONS - SISTEMA DE GESTÃO DE CULTIVOS")
    print("=" * 60)
    print("  1  - Cadastrar novo cultivo")
    print("  2  - Listar todos os cultivos")
    print("  3  - Atualizar cultivo")
    print("  4  - Excluir cultivo")
    print("  5  - Filtrar por cultura")
    print("  6  - Ranking de produtividade (Top 5)")
    print("  7  - Calcular produtividade total")
    print("  8  - Calcular média de produtividade")
    print("  9  - Salvar dados em JSON")
    print("  10 - Carregar dados do JSON")
    print("  11 - Gerar relatório em TXT")
    print("  12 - [Oracle] Testar conexão")
    print("  13 - [Oracle] Criar tabela")
    print("  14 - [Oracle] Sincronizar dados com Oracle")
    print("  15 - [Oracle] Consultar cultivos no Oracle")
    print("  0  - Sair")
    print("=" * 60)


def ler_inteiro(mensagem: str, minimo: int = None, maximo: int = None) -> int:
    """Função com passagem de parâmetros que lê e valida um inteiro."""
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"Digite um número maior ou igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Digite um número menor ou igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_float(mensagem: str, minimo: float = 0.0) -> float:
    """Função que lê e valida um número decimal."""
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor < minimo:
                print(f"O valor deve ser maior ou igual a {minimo}.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def ler_texto(mensagem: str, obrigatorio: bool = True) -> str:
    """Função que lê texto, opcionalmente obrigatório."""
    while True:
        texto = input(mensagem).strip()
        if not obrigatorio or texto:
            return texto
        print("Este campo é obrigatório.")


# Tabela de memória - cultivos cadastrados em tempo de execução
# Estrutura: lista de dicionários (cada dicionário representa um cultivo)
tabela_cultivos = []


def menu_cadastrar():
    print("\n--- CADASTRAR NOVO CULTIVO ---")
    cultura = ler_texto("Cultura (ex.: Soja, Milho, Café): ")
    estado = ler_texto("Estado (UF, ex.: MT, PR, RS): ").upper()
    area_ha = ler_float("Área plantada (hectares): ")
    produtividade = ler_float("Produtividade (ton/ha): ")
    ano_safra = ler_inteiro("Ano da safra (ex.: 2025): ", minimo=2000, maximo=2100)

    cultivo = cadastrar_cultivo(
        tabela_cultivos, cultura, estado, area_ha, produtividade, ano_safra
    )
    print(f"\n✓ Cultivo cadastrado com ID {cultivo['id']}.")


def menu_listar():
    print("\n--- CULTIVOS CADASTRADOS ---")
    listar_cultivos(tabela_cultivos)


def menu_atualizar():
    if not tabela_cultivos:
        print("\nNão há cultivos cadastrados.")
        return
    listar_cultivos(tabela_cultivos)
    id_cultivo = ler_inteiro("\nID do cultivo para atualizar: ", minimo=1)
    print("Informe os novos dados (ENTER para manter o atual):")

    campos = {}
    nova_area = input("Nova área (hectares) [ENTER=manter]: ").strip()
    if nova_area:
        campos["area_ha"] = float(nova_area.replace(",", "."))

    nova_prod = input("Nova produtividade (ton/ha) [ENTER=manter]: ").strip()
    if nova_prod:
        campos["produtividade_ton_ha"] = float(nova_prod.replace(",", "."))

    if atualizar_cultivo(tabela_cultivos, id_cultivo, campos):
        print("\n✓ Cultivo atualizado com sucesso.")
    else:
        print("\n✗ Cultivo não encontrado.")


def menu_excluir():
    if not tabela_cultivos:
        print("\nNão há cultivos cadastrados.")
        return
    listar_cultivos(tabela_cultivos)
    id_cultivo = ler_inteiro("\nID do cultivo para excluir: ", minimo=1)
    if excluir_cultivo(tabela_cultivos, id_cultivo):
        print("\n✓ Cultivo excluído.")
    else:
        print("\n✗ Cultivo não encontrado.")


def menu_filtrar():
    cultura = ler_texto("\nNome da cultura a filtrar: ")
    resultado = filtrar_por_cultura(tabela_cultivos, cultura)
    if resultado:
        listar_cultivos(resultado)
    else:
        print("Nenhum cultivo encontrado para essa cultura.")


def menu_ranking():
    print("\n--- RANKING DE PRODUTIVIDADE (TOP 5) ---")
    top5 = ranking_cultivos(tabela_cultivos, top_n=5)
    if not top5:
        print("Sem dados para ranking.")
        return
    for pos, c in enumerate(top5, start=1):
        print(f"{pos}º - {c['cultura']} / {c['estado']} - "
              f"{c['produtividade_ton_ha']:.2f} ton/ha "
              f"({c['area_ha']:.2f} ha)")


def menu_salvar_json():
    caminho = "dados_cultivos.json"
    salvar_json(tabela_cultivos, caminho)
    print(f"\n✓ Dados salvos em {caminho}.")


def menu_carregar_json():
    global tabela_cultivos
    caminho = "dados_cultivos.json"
    carregados = carregar_json(caminho)
    if carregados is not None:
        tabela_cultivos.clear()
        tabela_cultivos.extend(carregados)
        print(f"\n✓ {len(carregados)} cultivo(s) carregado(s) de {caminho}.")
    else:
        print(f"\n✗ Arquivo {caminho} não encontrado ou inválido.")


def menu_relatorio_txt():
    caminho = "relatorio_cultivos.txt"
    gerar_relatorio_txt(tabela_cultivos, caminho)
    print(f"\n✓ Relatório gerado em {caminho}.")


def menu_oracle_sincronizar():
    if not tabela_cultivos:
        print("\nNada para sincronizar (tabela em memória vazia).")
        return
    inseridos = 0
    for c in tabela_cultivos:
        if inserir_oracle(c):
            inseridos += 1
    print(f"\n✓ {inseridos} registro(s) inserido(s) no Oracle.")


def main():
    print("\n🌱 Bem-vinda ao Sistema de Gestão de Cultivos da FarmTech!")
    # Tenta carregar dados persistidos ao iniciar
    carregados = carregar_json("dados_cultivos.json")
    if carregados:
        tabela_cultivos.extend(carregados)
        print(f"  {len(carregados)} cultivo(s) carregado(s) do JSON.\n")

    while True:
        exibir_menu()
        opcao = ler_inteiro("Escolha uma opção: ", minimo=0, maximo=15)

        if opcao == 0:
            salvar_json(tabela_cultivos, "dados_cultivos.json")
            print("\n👋 Até logo! Dados salvos automaticamente.")
            break
        elif opcao == 1:
            menu_cadastrar()
        elif opcao == 2:
            menu_listar()
        elif opcao == 3:
            menu_atualizar()
        elif opcao == 4:
            menu_excluir()
        elif opcao == 5:
            menu_filtrar()
        elif opcao == 6:
            menu_ranking()
        elif opcao == 7:
            total = calcular_produtividade_total(tabela_cultivos)
            print(f"\nProdutividade total (todas as áreas somadas): {total:.2f} toneladas")
        elif opcao == 8:
            media = calcular_media_produtividade(tabela_cultivos)
            print(f"\nMédia de produtividade: {media:.2f} ton/ha")
        elif opcao == 9:
            menu_salvar_json()
        elif opcao == 10:
            menu_carregar_json()
        elif opcao == 11:
            menu_relatorio_txt()
        elif opcao == 12:
            testar_conexao()
        elif opcao == 13:
            criar_tabela_oracle()
        elif opcao == 14:
            menu_oracle_sincronizar()
        elif opcao == 15:
            consultar_oracle()


if __name__ == "__main__":
    main()
