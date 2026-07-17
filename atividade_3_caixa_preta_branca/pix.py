def transferir_pix(saldo_conta, valor_transferencia):
    # Caminho lógico 1: Validação de valor nulo ou negativo
    if valor_transferencia <= 0:
        return "Erro: Valor inválido"
    
    # Caminho lógico 2: Validação de saldo
    if valor_transferencia > saldo_conta:
        return "Erro: Saldo insuficiente"
        
    # Caminho lógico 3: Sucesso
    saldo_conta = saldo_conta - valor_transferencia
    return "Sucesso: Transferência realizada"

# --- ÁREA DE TESTE (CAIXA BRANCA) ---
# O seu objetivo é garantir que o sistema passa por todos os 'return' acima.
# Escreva abaixo os seus testes (um exemplo já está feito):

# Exemplo: Forçando o Caminho 1 (Valor inválido)
print("Teste Caminho 1:", transferir_pix(saldo_conta=100, valor_transferencia=0))

# Escreva os seus próximos testes aqui:
# print(...)
# print(...)

#Respostas:
# --- ÁREA DE TESTE (CAIXA BRANCA) ---
# O seu objetivo é garantir que o sistema passa por todos os 'return' acima.

# 1. Testando o Caminho Lógico 1 (Valor nulo ou negativo)
# O código deve parar na linha 4.
print("Teste Caminho 1 (Zero):", transferir_pix(saldo_conta=100, valor_transferencia=0))      # Esperado: Erro: Valor inválido
print("Teste Caminho 1 (Negativo):", transferir_pix(saldo_conta=100, valor_transferencia=-5)) # Esperado: Erro: Valor inválido

# 2. Testando o Caminho Lógico 2 (Saldo insuficiente)
# O código passa pela validação de valor, mas deve parar na linha 8.
print("Teste Caminho 2:", transferir_pix(saldo_conta=30, valor_transferencia=50))             # Esperado: Erro: Saldo insuficiente

# 3. Testando o Caminho Lógico 3 (Sucesso)
# O código passa por todas as validações e chega na linha 12.
print("Teste Caminho 3 (Valor menor que o saldo):", transferir_pix(saldo_conta=150, valor_transferencia=50)) # Esperado: Sucesso: Transferência realizada
print("Teste Caminho 3 (Valor exatamente igual ao saldo):", transferir_pix(saldo_conta=100, valor_transferencia=100)) # Esperado: Sucesso: Transferência realizada