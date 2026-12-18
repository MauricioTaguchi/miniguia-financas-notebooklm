# Quanto sobra no fim do mês?

Uma compra custa R$ 900 à vista ou seis parcelas de R$ 160. Com R$ 350 livres no mês, a primeira parcela cabe. Mas o que acontece se a renda cair R$ 250 no mês seguinte?

Montei este exemplo para estudar orçamento e crédito no desafio da DIO com o NotebookLM. Os números são fictícios. A parte que mais me ajudou foi fazer a conta de novo, desta vez com uma renda menor.

[Baixar a planilha de orçamento](orcamento.xlsx) · [Ver como estudei e quais perguntas usei](caderno.md)

## Antes da compra

| Orçamento mensal | Valor |
|---|---:|
| Renda líquida | R$ 3.200 |
| Moradia | R$ 1.200 |
| Alimentação | R$ 600 |
| Transporte | R$ 300 |
| Outras despesas | R$ 400 |
| Total das despesas | R$ 2.500 |
| Saldo depois das despesas | R$ 700 |
| Quanto quero guardar no mês | R$ 350 |
| **Disponível para a compra** | **R$ 350** |

Separei o dinheiro que pretendo guardar das despesas do mês. Se eu tratasse os R$ 700 como dinheiro livre, a compra poderia comprometer a reserva sem que isso aparecesse na conta.

## À vista, parcelado ou mais tarde?

Considerei que a primeira parcela vence neste mês e que não há saldo anterior disponível para essa compra.

| Escolha | Quanto pago no mês | Quanto sobra depois de guardar R$ 350 |
|---|---:|---:|
| Adiar | R$ 0 | R$ 350 |
| Pagar à vista | R$ 900 | Faltam R$ 550 |
| Parcelar | R$ 160 | Sobram R$ 190 |

O parcelamento custa R$ 960 ao todo. São R$ 60 a mais do que o preço à vista. Essa diferença, sozinha, não informa a taxa de juros mensal. Em uma proposta de crédito, também vale conferir o **Custo Efetivo Total (CET)**, que inclui juros, tarifas, tributos e outros encargos.

Agora reduza a renda para R$ 2.950 e mantenha as despesas e a meta de poupança. Sobram R$ 100 antes da parcela. Depois de pagar os R$ 160, **faltam R$ 60** para cumprir o plano do mês.

Se a compra puder esperar e o preço ficar igual, dá para separar R$ 300 por mês durante três meses com a renda original. Essa opção também depende de conseguir guardar o valor todo mês.

## Para experimentar

1. Abra uma cópia da [planilha](orcamento.xlsx) e altere apenas o valor da parcela. Com seis pagamentos, qual parcela igualaria o preço à vista?
2. Volte ao valor inicial. Quanto a renda pode cair antes de faltar dinheiro para a parcela e para a reserva?
3. Acrescente R$ 100 a outras despesas. O que muda no mês de renda menor?

<details>
<summary>Conferir as respostas</summary>

1. R$ 150, pois R$ 900 divididos por seis dão R$ 150.
2. Até R$ 190. Com renda de R$ 3.010, os R$ 2.500 de despesas, R$ 350 de reserva e R$ 160 da parcela consomem toda a renda.
3. Faltam R$ 160 em vez de R$ 60, se a meta de poupança continuar a mesma.

</details>

## Como conferir a planilha

Com Python 3, rode `python tests/test_budget_snapshot.py` na pasta do projeto. O teste lê os valores salvos no arquivo original e refaz as contas do exemplo. Se mudar os números para estudar outro cenário, guarde a cópia original para essa conferência.

Com o LibreOffice Calc instalado, rode `python -B -m unittest discover -s tests -v` para recalcular seis variações em cópias temporárias. Por exemplo, quando a renda cai R$ 190, o saldo do segundo mês deve ser zero. Se a compra for paga em uma única parcela, a planilha não deve cobrar outra no mês seguinte.

## Onde conferir

Usei o *Caderno de Educação Financeira – Gestão de Finanças Pessoais*, do Banco Central do Brasil. Os links abrem o PDF na página indicada.

- [Como elaborar um orçamento, pp. 25–27](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/Cuidando_do_seu_dinheiro_Gestao_de_Financas_Pessoais/caderno_cidadania_financeira.pdf#page=25)
- [Custo Efetivo Total, p. 37](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/Cuidando_do_seu_dinheiro_Gestao_de_Financas_Pessoais/caderno_cidadania_financeira.pdf#page=37)
- [Planejamento do consumo, p. 48](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/Cuidando_do_seu_dinheiro_Gestao_de_Financas_Pessoais/caderno_cidadania_financeira.pdf#page=48)
- [Poupança, liquidez e risco, pp. 59–62](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/Cuidando_do_seu_dinheiro_Gestao_de_Financas_Pessoais/caderno_cidadania_financeira.pdf#page=59)

O exercício usa valores inventados para estudar decisões de consumo. As contas e a planilha são exemplos deste projeto.
