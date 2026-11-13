# SmartPark — Sistema de Controle de Estacionamento

Projeto da Fase 01 de **Programação Estruturada em Python**.
Sistema de terminal que controla entrada/saída de veículos, ocupação de vagas, cobrança e faturamento.

## Integrantes
- Alejandro monteiro
- Francisco leal
- Arthur pontes

## Funcionalidades
1. Registrar entrada de veículo (bloqueia quando lotado)
2. Registrar saída com cálculo de cobrança e comprovante
3. Consultar vagas e taxa de ocupação
4. Consultar faturamento (total, saídas e média)
5. Relatório de movimentações
6. Tabela de preços (1h a 5h)
0. Encerrar com resumo final

## Configurações
Capacidade 20 vagas • R$ 5,00/hora • 06h às 22h • permanência mínima de 1h.

## Requisitos
- Python 3.10 ou superior (usa `match...case`)
- Nenhuma biblioteca externa

## Como executar
```bash
git clone https://github.com/SEU-USUARIO/smartpark-python.git
cd smartpark-python
python main.py
```

## Estrutura
| Arquivo | Responsabilidade |
|---|---|
| main.py | Menu e controle da execução |
| movimentacao.py | Regras de entrada e saída |
| financeiro.py | Cobrança e faturamento |
| relatorios.py | Relatórios e tabelas |
| config.py | Constantes |

> Os dados ficam apenas em memória e reiniciam a cada execução.
