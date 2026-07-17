def transferir_pix_v2(saldo_conta, valor_transferencia, limite_diario):
    # NOVA REGRA: Verifica o limite diário primeiro
    if valor_transferencia > limite_diario:
        return "Erro: Limite diário excedido"
        
    # REGRAS ANTIGAS: O desenvolvedor mexeu aqui sem querer!
    if valor_transferencia < 0: # <-- Atenção aqui!
        return "Erro: Valor inválido"
    
    if valor_transferencia > saldo_conta:
        return "Erro: Saldo insuficiente"
        
    return "Sucesso: Transferência realizada"

# --- BATERIA DE TESTES DE REGRESSÃO ---
print("--- Rodando Testes Antigos ---")
print("Teste 1 (Pix Válido):", transferir_pix_v2(500, 100, 1000)) # Esperado: Sucesso
print("Teste 2 (Sem Saldo) :", transferir_pix_v2(50, 200, 1000))  # Esperado: Erro: Saldo insuficiente
print("Teste 3 (Valor Zero):", transferir_pix_v2(100, 0, 1000))   # Esperado: Erro: Valor inválido

print("\n--- Rodando Teste Novo (Limite Diário) ---")
print("Teste 4 (Acima Limite):", transferir_pix_v2(5000, 1500, 1000)) # Esperado: Erro: Limite diário excedido

#Respostas:
#1. Qual foi o bug (defeito) introduzido acidentalmente?
#O Bug: O desenvolvedor alterou o operador de comparação do valor da transferência na linha 8 de <= (menor ou igual a) para < (estritamente menor que).

#Por que quebrou: Ao fazer essa alteração, ele acidentalmente removeu o número 0 (zero) da validação de valor inválido. Na regra antiga (Atividade 3), 
# o valor não podia ser zero. Com a nova alteração, se o usuário tentar transferir exatamente R$ 0,00, o sistema não barra mais a operação como "Valor inválido" 
# e o teste falha (deveria dar erro, mas passa direto).

#2. Por que é crucial ter testes automatizados rodando sempre que mexemos em um código antigo?
#Segurança e Confiança: Sistemas de software são redes complexas de interdependência. Muitas vezes, alterar um trecho de código para criar uma funcionalidade nova 
# (como a validação do Limite Diário) pode, sem querer, desestabilizar ou quebrar uma lógica que já estava funcionando perfeitamente (regressão).

#Feedback Rápido: Sem os testes automatizados da bateria de regressão, esse bug provavelmente iria para a produção e os clientes conseguiriam realizar transferências
#de R$ 0,00, gerando dor de cabeça e custos de correção tardios. Os testes automáticos avisam o desenvolvedor que algo quebrou no exato instante em que ele faz a alteração.

#Código corrigido:
def transferir_pix_v2(saldo_conta, valor_transferencia, limite_diario):
    # NOVA REGRA: Verifica o limite diário primeiro
    if valor_transferencia > limite_diario:
        return "Erro: Limite diário excedido"
        
    # REGRAS ANTIGAS: Corrigido de '<' para '<=' para incluir o valor zero!
    if valor_transferencia <= 0: 
        return "Erro: Valor inválido"
    
    if valor_transferencia > saldo_conta:
        return "Erro: Saldo insuficiente"
        
    return "Sucesso: Transferência realizada"

# --- BATERIA DE TESTES DE REGRESSÃO ---
print("--- Rodando Testes Antigos ---")
print("Teste 1 (Pix Válido):", transferir_pix_v2(500, 100, 1000)) # Esperado: Sucesso -> Retorna: Sucesso: Transferência realizada
print("Teste 2 (Sem Saldo) :", transferir_pix_v2(50, 200, 1000))  # Esperado: Erro: Saldo insuficiente -> Retorna: Erro: Saldo insuficiente
print("Teste 3 (Valor Zero):", transferir_pix_v2(100, 0, 1000))   # Esperado: Erro: Valor inválido -> Retorna: Erro: Valor inválido

print("\n--- Rodando Teste Novo (Limite Diário) ---")
print("Teste 4 (Acima Limite):", transferir_pix_v2(5000, 1500, 1000)) # Esperado: Erro: Limite diário excedido -> Retorna: Erro: Limite diário excedido