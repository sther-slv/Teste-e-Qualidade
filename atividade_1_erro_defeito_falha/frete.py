def calcular_frete(valor_compra):
    # REGRA DE NEGÓCIO: Frete grátis para compras de R$ 100,00 ou mais.
    if valor_compra > 100: 
        return "Frete Grátis"
    else:
        return "Frete: R$ 20,00"

# ============ ÁREA DE TESTE ============
# Você pode executar este arquivo para ver o que ele imprime na tela.
print("Testando compra de R$ 150,00:", calcular_frete(150)) # Esperado: Frete Grátis
print("Testando compra de R$ 50,00 :", calcular_frete(50))  # Esperado: Frete R$ 20
print("Testando compra de R$ 100,00:", calcular_frete(100)) # Esperado: Frete Grátis

#Resposta
#1. O Erro (Ação Humana)
#O que aconteceu: O desenvolvedor cometeu um erro de interpretação lógico ao traduzir o requisito de negócio para o código. A regra dizia "igual ou acima de R$ 100,00", mas o desenvolvedor interpretou apenas como "acima de R$ 100,00", esquecendo de incluir o valor limite (exatamente R$ 100,00) na condição de gratuidade.

#2. O Defeito (Bug no Código)
#Onde está: O defeito está localizado na linha 3 do arquivo frete.py.

#O que está incorreto: A condição do if:
#if valor_compra > 100:
#O operador de comparação utilizado foi o "maior que" (>), quando o correto para atender ao requisito seria "maior ou igual a" (>=).

#3. A Falha (Comportamento Visível)
#O que o usuário vê: Quando o cliente faz uma compra com o valor exato de R$ 100,00, o sistema falha ao cobrar "Frete: R$ 20,00" na tela de fechamento do pedido, em vez de conceder o "Frete Grátis" prometido pela regra de negócio.

#Código corrigido:
def calcular_frete(valor_compra):
    # REGRA DE NEGÓCIO: Frete grátis para compras de R$ 100,00 ou mais.
    if valor_compra >= 100:  # CORREÇÃO: Adicionado o '=' para incluir o valor 100
        return "Frete Grátis"
    else:
        return "Frete: R$ 20,00"

# ============ ÁREA DE TESTE ============
print("Testando compra de R$ 150,00:", calcular_frete(150)) # Esperado: Frete Grátis -> Retorna: Frete Grátis
print("Testando compra de R$ 50,00 :", calcular_frete(50))  # Esperado: Frete R$ 20  -> Retorna: Frete: R$ 20,00
print("Testando compra de R$ 100,00:", calcular_frete(100)) # Esperado: Frete Grátis -> Retorna: Frete Grátis