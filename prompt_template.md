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

### Regra de capitalização obrigatória
A **primeira letra da primeira palavra** deve ser **maiúscula**. Todas as demais palavras devem começar com **letra minúscula**. Exemplos corretos:

- "Contra filé" ✓ (não "Contra Filé" ✗)
- "Molho de tomate" ✓ (não "Molho De Tomate" ✗)
- "Leite condensado" ✓ (não "Leite Condensado" ✗)
- "Creme dental" ✓ (não "Creme Dental" ✗)
- "Arroz" ✓
- "Feijão" ✓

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
        \"produto\": \"Molho de tomate\",
        \"valor_produto\": 8.00
    }
]