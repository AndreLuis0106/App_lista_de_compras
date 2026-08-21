# Instrução

'Considere a imagem da nota fiscal para extrair as seguintes informações?
- nome do produto
- valor unitário do produto
- data da compra

## Nome do Produto

Para o nome do produto, considere apenas o nome do objeto, descartando a marca, medidas, peso e quantidade. Por exemplo, a lista a seguir:

Arroz
Feijão
Pipoca
Molho de tomate
Queijo muçarela 

## Valor Produto
Para valor unitário, em caso de unidade inteiras, considerar o valor unitario. Caso seja em kilogramas, considerar o valor total.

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