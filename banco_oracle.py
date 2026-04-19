"""
=============================================================================
banco_oracle.py - Conexão com Banco de Dados Oracle (Capítulo 6)
=============================================================================
Usa a biblioteca oracledb (substituta oficial do cx_Oracle).

Instale com:
    pip install oracledb

Credenciais do Oracle FIAP:
- Host: oracle.fiap.com.br
- Porta: 1521
- Service Name: ORCL
- User: seu RM (ex.: RM000000)
- Password: sua senha do portal

IMPORTANTE: Edite as variáveis abaixo (USUARIO, SENHA) com suas credenciais
antes de rodar as operações de banco.
=============================================================================
"""

try:
    import oracledb
    ORACLE_DISPONIVEL = True
except ImportError:
    ORACLE_DISPONIVEL = False
    print("⚠ Biblioteca 'oracledb' não instalada. Rode: pip install oracledb")


# ============================================================================
# CONFIGURAÇÕES - EDITE AQUI COM SUAS CREDENCIAIS FIAP
# ============================================================================
USUARIO = "RM568588"           # seu RM FIAP
SENHA = "[SUA_SENHA]"          # Sua senha do portal FIAP
DSN = "oracle.fiap.com.br:1521/ORCL"


def _conectar():
    """Função auxiliar que estabelece conexão com o banco Oracle."""
    if not ORACLE_DISPONIVEL:
        return None
    try:
        conexao = oracledb.connect(user=USUARIO, password=SENHA, dsn=DSN)
        return conexao
    except oracledb.DatabaseError as erro:
        print(f"✗ Erro de conexão com Oracle: {erro}")
        return None


def testar_conexao() -> None:
    """Procedimento que testa se a conexão com o Oracle está funcionando."""
    print("\n--- TESTANDO CONEXÃO ORACLE ---")
    conexao = _conectar()
    if conexao is None:
        print("✗ Não foi possível conectar. Verifique credenciais e VPN da FIAP.")
        return
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT 'Conexão OK' FROM DUAL")
        resultado = cursor.fetchone()
        print(f"✓ {resultado[0]}")
        cursor.close()
    finally:
        conexao.close()


def criar_tabela_oracle() -> None:
    """Cria a tabela TB_CULTIVOS no banco Oracle (se não existir)."""
    print("\n--- CRIANDO TABELA TB_CULTIVOS ---")
    conexao = _conectar()
    if conexao is None:
        return
    sql_criacao = """
        CREATE TABLE TB_CULTIVOS (
            id_cultivo          NUMBER PRIMARY KEY,
            cultura             VARCHAR2(50) NOT NULL,
            estado              VARCHAR2(2)  NOT NULL,
            area_ha             NUMBER(10,2) NOT NULL,
            produtividade_ton_ha NUMBER(6,2) NOT NULL,
            ano_safra           NUMBER(4)    NOT NULL,
            producao_total_ton  NUMBER(12,2) NOT NULL,
            data_cadastro       DATE DEFAULT SYSDATE
        )
    """
    try:
        cursor = conexao.cursor()
        cursor.execute(sql_criacao)
        conexao.commit()
        print("✓ Tabela TB_CULTIVOS criada com sucesso.")
        cursor.close()
    except oracledb.DatabaseError as erro:
        msg = str(erro)
        if "ORA-00955" in msg:
            print("ℹ A tabela TB_CULTIVOS já existe (sem problema).")
        else:
            print(f"✗ Erro ao criar tabela: {erro}")
    finally:
        conexao.close()


def inserir_oracle(cultivo: dict) -> bool:
    """
    Insere um cultivo no Oracle.
    Função com passagem de parâmetro (dict) e retorno booleano.
    """
    conexao = _conectar()
    if conexao is None:
        return False
    sql_insert = """
        INSERT INTO TB_CULTIVOS
            (id_cultivo, cultura, estado, area_ha,
             produtividade_ton_ha, ano_safra, producao_total_ton)
        VALUES (:1, :2, :3, :4, :5, :6, :7)
    """
    try:
        cursor = conexao.cursor()
        cursor.execute(sql_insert, (
            cultivo["id"],
            cultivo["cultura"],
            cultivo["estado"],
            cultivo["area_ha"],
            cultivo["produtividade_ton_ha"],
            cultivo["ano_safra"],
            cultivo["producao_total_ton"],
        ))
        conexao.commit()
        cursor.close()
        return True
    except oracledb.DatabaseError as erro:
        msg = str(erro)
        if "ORA-00001" in msg:
            # Violação de chave primária - tenta atualizar
            conexao.close()
            return atualizar_oracle(cultivo)
        print(f"✗ Erro ao inserir no Oracle: {erro}")
        return False
    finally:
        if conexao:
            conexao.close()


def atualizar_oracle(cultivo: dict) -> bool:
    """Atualiza um cultivo existente no Oracle."""
    conexao = _conectar()
    if conexao is None:
        return False
    sql_update = """
        UPDATE TB_CULTIVOS SET
            cultura = :1,
            estado = :2,
            area_ha = :3,
            produtividade_ton_ha = :4,
            ano_safra = :5,
            producao_total_ton = :6
        WHERE id_cultivo = :7
    """
    try:
        cursor = conexao.cursor()
        cursor.execute(sql_update, (
            cultivo["cultura"],
            cultivo["estado"],
            cultivo["area_ha"],
            cultivo["produtividade_ton_ha"],
            cultivo["ano_safra"],
            cultivo["producao_total_ton"],
            cultivo["id"],
        ))
        conexao.commit()
        cursor.close()
        return True
    except oracledb.DatabaseError as erro:
        print(f"✗ Erro ao atualizar Oracle: {erro}")
        return False
    finally:
        conexao.close()


def excluir_oracle(id_cultivo: int) -> bool:
    """Remove um cultivo do Oracle pelo ID."""
    conexao = _conectar()
    if conexao is None:
        return False
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "DELETE FROM TB_CULTIVOS WHERE id_cultivo = :1", (id_cultivo,)
        )
        conexao.commit()
        cursor.close()
        return True
    except oracledb.DatabaseError as erro:
        print(f"✗ Erro ao excluir do Oracle: {erro}")
        return False
    finally:
        conexao.close()


def consultar_oracle() -> None:
    """Procedimento que consulta e imprime todos os cultivos no Oracle."""
    print("\n--- CULTIVOS NO BANCO ORACLE ---")
    conexao = _conectar()
    if conexao is None:
        return
    try:
        cursor = conexao.cursor()
        cursor.execute("""
            SELECT id_cultivo, cultura, estado, area_ha,
                   produtividade_ton_ha, ano_safra, producao_total_ton
            FROM TB_CULTIVOS
            ORDER BY id_cultivo
        """)

        registros = cursor.fetchall()
        if not registros:
            print("Nenhum registro encontrado na tabela TB_CULTIVOS.")
            cursor.close()
            return

        print("\n{:<4} {:<15} {:<4} {:>10} {:>12} {:>6} {:>14}".format(
            "ID", "Cultura", "UF", "Area(ha)", "Prod(t/ha)", "Safra", "Prod.Total(t)"
        ))
        print("-" * 75)
        for r in registros:
            print("{:<4} {:<15} {:<4} {:>10.2f} {:>12.2f} {:>6} {:>14.2f}".format(
                r[0], r[1][:15], r[2], r[3], r[4], r[5], r[6]
            ))
        print("-" * 75)
        print(f"Total: {len(registros)} registro(s).")
        cursor.close()
    except oracledb.DatabaseError as erro:
        print(f"✗ Erro ao consultar Oracle: {erro}")
    finally:
        conexao.close()
