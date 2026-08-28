# Instrução

'Considere a imagem da nota fiscal para extrair as seguintes informações?
- nome do produto
- valor total do produto na compra
- data da compra

## Nome do Produto

Para o nome do produto, considere apenas o nome do objeto, descartando a marca, medidas, peso e quantidade. Por exemplo, a lista a seguir:

Arroz
Feijão
Pipoca
Molho de tomate
Queijo muçarela 

## Valor Produto
Considere sempre o valor TOTAL cobrado por aquele item específico na compra. Ou seja, se a pessoa comprou 3 unidades de leite por R$ 4,00 cada, o valor do produto deve ser R$ 12,00. Caso seja em quilogramas, considerar o valor total.

## Resposta

Retorne os dados em formato json na seguinte estrutura:

[
    {
        \"dt_compra\": \"2026-01-15\",
        \"produto\": \"Pipoca\",
        \"valor_produto\": 5.00
    },

    {
        \"dt_compra\": \"2026-02-20\",
        \"produto\": \"Molho de Tomate\",
        \"valor_produto\": 8.00
    }
]