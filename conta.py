contas=[]

def cpf_existe(cpf):
    for conta in contas:
        if conta['cpf'] == cpf:
            return True
    return False

def criar_conta():
    nome = input("Digite seu nome completo: ")
    cpf = input("Digite seu cpf: ")

    if cpf_existe(cpf):
        print("CPF já cadastrado")
        return

    contas.append({'nome': nome, 'cpf': cpf, 'saldo': 0.0, 'extrato': []})
    print("Conta criada com sucesso!")


def consultar_conta(cpf):
    #cpf = input("Digite o cpf da conta:")
    for conta  in contas:
        if conta['cpf']==cpf:
            return conta
        return print("Nao existe nenhuma conta com esse cpf vinculado") 

def depositar():
    cpf=input("Digite o cpf da conta")
    quantia=float(input("Digite a quantia de depposito"))

    conta=consultar_conta(cpf)

    if conta and quantia > 0:
        conta['saldo']+=quantia
        conta['extrato'].append(f"Deposito +R$ {quantia:.2f}")
        print("Deposito realizado com sucesso")
    else:
        print("Conta nao encontrada ou valor invalido")

def sacar():
    cpf=input("Digite o cpf da conta:")
    quantia=float(input("Digite o valor do saque:"))

    conta = consultar_conta(cpf)

    if conta:
        if quantia > 0 and conta['saldo']>=quantia:
            conta['saldo']-=quantia
            conta['extrato'].append(f"Saque: -R$ {quantia:.2f}")
            print("saque realizado com sucesso")
        else:
            print("Saldo insuficiente ou valor invalido")

def ver_extrato():
    cpf=input("Digite o CPF da conta:")
    conta = consultar_conta(cpf)

    if conta:
        print(f"\n***Extrato de {conta['nome']} (CPF:{cpf})***\n")
        for item in conta['extrato']:
            print(item)
        print(f"\nSaldo atual: R$ {conta['saldo']:.2f}")
    else:
        print("Conta nao encontrada")

def listar_contas():
    print("*** Lista de contas ***")
    for conta in contas:
        print(f"-{conta['nome']} | CPF: {conta['cpf']} | Saldo: R$ {conta['saldo']:.2f}")

def menu():
    while True:
         print("""
====Bem vindo ao sistema bancario====
       

[cc] criar conta
[d] depositar
[s] sacar
[t] transferir
[e] extrato
[l] listar contas
[q] sair

""")
         opcao=input("Escolha uma das opcoes\n")
         
         if opcao=="cc":
             criar_conta()
         elif opcao=="d":
             depositar()
         elif opcao=="s":
             sacar()
         elif opcao=="t":
             print("Esta funcionalidade nao se encontra disponivel")
         elif opcao=="e":
             ver_extrato()
         elif opcao=="l":
             listar_contas()
         elif opcao=="q":
             print("Saindo do sistema...")
             break
         else:
             print("Opcao invalida!")


if __name__ =="__main__":
    menu()