def verificar_idade(idade):
    if idade >= 18:
        return "Acesso Permitido"
    else:
        return "Acesso Negado"
        
    # Esta linha deveria salvar um log de segurança no terminal.
    # Por que ela nunca é executada pelo programa?
    print("LOG DE SEGURANÇA: Verificação de idade concluída com sucesso no sistema!")

# --- ÁREA DE TESTE ---
# Você pode executar este arquivo para ver o que ele imprime na tela.
resultado = verificar_idade(20)
print("Resultado do sistema:", resultado)

#Respostas:
#1. Onde está o "Código Morto"?
#O código morto está na linha 9

#2. Por que essa linha nunca é executada?
#A palavra-chave return encerra imediatamente a execução de uma função e devolve o controle 
# (e opcionalmente um valor) para quem a chamou. Como o fluxo do programa obrigatoriamente entrará no if ou no else, 
# a função sempre encontrará um return e será finalizada antes de alcançar qualquer linha de código escrita abaixo desses blocos.

#Aqui está o código corrigido:
def verificar_idade(idade):
    # REGISTRO DE SEGURANÇA: Executado ANTES de finalizar a função com um return
    print("LOG DE SEGURANÇA: Verificação de idade concluída com sucesso no sistema!")
    
    if idade >= 18:
        return "Acesso Permitido"
    else:
        return "Acesso Negado"

# --- ÁREA DE TESTE ---
resultado = verificar_idade(20)
print("Resultado do sistema:", resultado)