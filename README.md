# SmartPark — Sistema de Controle de Estacionamento (Python + MySQL)

Projeto da **Fase 02** de **Programação Estruturada em Python**.

Sistema de terminal que controla a entrada e a saída de veículos, a ocupação das vagas, a cobrança e o faturamento do estacionamento.
Na Fase 01 os dados ficavam só na memória. Na Fase 02 o sistema foi integrado ao **MySQL**: tudo é salvo no banco e continua disponível quando o programa é aberto de novo.

## Integrantes
- Alejandro monteiro
- Francisco leal
- Arthur pontes

## Funcionalidades
1. Registrar entrada de veículo (bloqueia quando o estacionamento está lotado)
2. Registrar saída com cálculo da cobrança e comprovante
3. Consultar vagas disponíveis e taxa de ocupação
4. Consultar faturamento (total, quantidade de saídas e média por saída)
5. Relatório de movimentações
6. Tabela de preços (simulação de 1h a 5h)
7. Histórico salvo no banco (últimas entradas e saídas gravadas)
8. Zerar dados do banco (pede confirmação antes de apagar)
0. Encerrar com resumo final

## Configurações do estacionamento
Capacidade de 20 vagas • R$ 5,00 por hora • funcionamento das 06h às 22h • permanência mínima cobrada de 1h.

## Banco de dados
Banco `smartpark`, com duas tabelas:

| Tabela | O que guarda |
|---|---|
| `estado` | Uma única linha com as vagas ocupadas, o total de entradas, o total de saídas e o faturamento |
| `movimentacoes` | O histórico de cada entrada e saída (tipo, horas, valor cobrado e data/hora) |

Operações CRUD usadas (arquivo `banco.py`):

| Operação | Onde é usada |
|---|---|
| **SELECT** | Carregar os contadores ao abrir o programa e listar o histórico (opção 7) |
| **INSERT** | Gravar cada entrada e saída na tabela `movimentacoes` |
| **UPDATE** | Atualizar os contadores na tabela `estado` após cada operação válida |
| **DELETE** | Apagar o histórico e zerar os contadores (opção 8) |

## Requisitos
- Python 3.10 ou superior (o projeto usa `match...case`)
- MySQL Server
- Biblioteca `mysql-connector-python`

## Como executar
1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/smartpark-python_mysql.git
   cd smartpark-python_mysql
   ```
2. Instale o conector do MySQL:
   ```bash
   python3 -m pip install mysql-connector-python
   ```
3. Crie o banco: abra o arquivo `banco.sql` no HeidiSQL (ou outro cliente MySQL) e execute o script inteiro.
4. Abra o `config.py` e coloque os dados do **seu** MySQL em `DB_USUARIO` e `DB_SENHA`.
5. Rode o sistema:
   ```bash
   python3 main.py
   ```

## Estrutura
| Arquivo | Responsabilidade |
|---|---|
| main.py | Menu principal e controle da execução |
| movimentacao.py | Regras de entrada e saída de veículos |
| financeiro.py | Cálculo da cobrança e do faturamento |
| relatorios.py | Relatórios e tabela de preços |
| config.py | Constantes do estacionamento e dados de conexão com o MySQL |
| banco.py | Conexão com o MySQL e operações CRUD |
| banco.sql | Script que cria o banco e as tabelas |
