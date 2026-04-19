# 🌱 FarmTech Solutions - Sistema de Gestão de Cultivos Agrícolas

**Atividade:** Gestão do Agronegócio em Python (Capítulos 3 ao 6)
**Aluna:** Beatriz Guilmo Portela Silva
**RM:** 568588
**FIAP - Pós em IA**

---

## 🎯 Contexto do Agronegócio

Este projeto atua no **setor de produção agrícola** do agronegócio brasileiro, com foco em **monitoramento de cultivos** (soja, milho, café e outros) em propriedades rurais. A dor atacada é prática e comum: muitos pequenos e médios produtores ainda controlam sua safra em cadernos, planilhas soltas ou de cabeça, perdendo visibilidade sobre produtividade, rentabilidade por hectare e comparação entre safras.

Nossa solução é um **sistema simples em Python** que centraliza o cadastro de cultivos, calcula indicadores de produtividade, gera relatórios e persiste os dados tanto localmente (JSON/TXT) quanto em banco Oracle, apoiando o produtor na tomada de decisão.

---

## 📋 Funcionalidades

| Opção | Descrição |
|-------|-----------|
| 1 | Cadastrar novo cultivo (cultura, UF, área, produtividade, safra) |
| 2 | Listar todos os cultivos cadastrados |
| 3 | Atualizar dados de um cultivo existente |
| 4 | Excluir um cultivo |
| 5 | Filtrar cultivos por cultura |
| 6 | Ranking Top 5 de maior produtividade |
| 7 | Calcular produção total (toneladas) |
| 8 | Calcular média de produtividade (ton/ha) |
| 9 | Salvar dados em JSON |
| 10 | Carregar dados do JSON |
| 11 | Gerar relatório completo em TXT |
| 12 | Testar conexão com Oracle |
| 13 | Criar tabela TB_CULTIVOS no Oracle |
| 14 | Sincronizar dados da memória para o Oracle |
| 15 | Consultar cultivos no Oracle |

---

## 🧱 Conteúdos Aplicados

### Capítulo 3 - Subalgoritmos
- **Funções com retorno:** `cadastrar_cultivo()`, `calcular_produtividade_total()`, `calcular_media_produtividade()`, `estatisticas_cultura()`, `ranking_cultivos()`
- **Procedimentos (sem retorno):** `listar_cultivos()`, `exibir_menu()`, `testar_conexao()`, `consultar_oracle()`
- **Passagem de parâmetros:** todas as funções recebem a tabela de cultivos e parâmetros de negócio (cultura, estado, área, etc.)

### Capítulo 4 - Estruturas de Dados
- **Lista:** `tabela_cultivos = []` funciona como tabela de memória principal
- **Dicionário:** cada cultivo é representado por um dict com as chaves `id`, `cultura`, `estado`, `area_ha`, `produtividade_ton_ha`, `ano_safra`, `producao_total_ton`
- **Tupla:** a função `estatisticas_cultura()` retorna uma tupla `(qtd, area_total, producao_total, produtividade_media)`
- **Tabela de memória:** `por_cultura = {}` em `gerar_relatorio_txt()` agrupa dados dinamicamente

### Capítulo 5 - Manipulação de Arquivos
- **JSON:** `salvar_json()` e `carregar_json()` persistem a base de cultivos com encoding UTF-8
- **TXT:** `gerar_relatorio_txt()` produz um relatório formatado com cabeçalho, tabela e estatísticas consolidadas

### Capítulo 6 - Conexão com Banco de Dados Oracle
- Biblioteca **`oracledb`** (sucessora oficial do `cx_Oracle`)
- Operações CRUD completas: `criar_tabela_oracle()`, `inserir_oracle()`, `atualizar_oracle()`, `excluir_oracle()`, `consultar_oracle()`
- Tratamento de erros específicos do Oracle (ex.: ORA-00955 tabela já existe, ORA-00001 violação de chave)

---

## 📁 Estrutura do Projeto

```
python_agro/
├── main.py                    # Programa principal com menu interativo
├── cultivos.py                # Funções e procedimentos (Cap. 3 + 4)
├── arquivo_manager.py         # Manipulação JSON e TXT (Cap. 5)
├── banco_oracle.py            # Conexão Oracle (Cap. 6)
├── dados_cultivos.json        # Persistência JSON (gerado em runtime)
├── relatorio_cultivos.txt     # Relatório gerado em runtime
└── README.md                  # Este arquivo
```

---

## 🚀 Como Executar

### 1. Pré-requisitos
- Python 3.8 ou superior
- Biblioteca Oracle (opcional, apenas para operações de banco):
  ```bash
  pip install oracledb
  ```

### 2. Configurar credenciais Oracle (opcional)
Edite o arquivo `banco_oracle.py` e altere:
```python
USUARIO = "RM568588"     # seu RM FIAP
SENHA = "[SUA_SENHA]"      # Sua senha do portal FIAP
```

### 3. Rodar o sistema
```bash
python main.py
```

---

## 🧪 Exemplo de Uso

```
🌱 Bem-vinda ao Sistema de Gestão de Cultivos da FarmTech!

============================================================
  FARMTECH SOLUTIONS - SISTEMA DE GESTÃO DE CULTIVOS
============================================================
  1  - Cadastrar novo cultivo
  2  - Listar todos os cultivos
  ...
Escolha uma opção: 1

--- CADASTRAR NOVO CULTIVO ---
Cultura (ex.: Soja, Milho, Café): Soja
Estado (UF, ex.: MT, PR, RS): MT
Área plantada (hectares): 1200.5
Produtividade (ton/ha): 3.68
Ano da safra (ex.: 2025): 2025

✓ Cultivo cadastrado com ID 1.
```

---

## ✅ Consistência de Dados

Todas as entradas do usuário passam por validação:
- `ler_inteiro()` aceita apenas números inteiros, com validação de intervalo
- `ler_float()` converte vírgula para ponto e valida valores não-negativos
- `ler_texto()` garante campos obrigatórios
- Entradas inválidas reexibem o prompt sem quebrar o programa
