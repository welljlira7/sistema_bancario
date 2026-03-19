from datetime import datetime

class Cliente:
    def _init_(self, nome, cpf, data_nascimento, endereco):
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.endereco = endereco

class Conta:
    contador = 1001

    def _init_(self, cliente, tipo="corrente", saldo=0, limite=1000):
        self.numero = Conta.contador
        Conta.contador += 1
        self.agencia = "0001"
        self.cliente = cliente
        self.tipo = tipo
        self.saldo = saldo
        self.limite = limite
        self.historico = []

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.historico.append(f"Depósito: +{valor} | {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
            print(f"Depósito de R${valor} realizado com sucesso.")
        else:
            print("Valor inválido para depósito.")

    def sacar(self, valor):
        if valor > self.limite:
            print(f"Erro: valor excede o limite de saque de R${self.limite}.")
        elif valor > self.saldo:
            print("Erro: saldo insuficiente.")
        else:
            self.saldo -= valor
            self.historico.append(f"Saque: -{valor} | {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
            print(f"Saque de R${valor} realizado com sucesso.")

    def extrato(self):
        print(f"\n=== Extrato da Conta {self.numero} ===")
        for item in self.historico:
            print(item)
        print(f"Saldo atual: R${self.saldo}")
        print("=============================\n")

class Banco:
    def _init_(self, nome):
        self.nome = nome
        self.clientes = []
        self.contas = []

    def registrar_cliente(self, nome, cpf, data_nascimento, endereco):
        cliente = Cliente(nome, cpf, data_nascimento, endereco)
        self.clientes.append(cliente)
        print(f"Cliente {nome} registrado com sucesso.")
        return cliente

    def criar_conta(self, cliente, tipo="corrente"):
        conta = Conta(cliente, tipo)
        self.contas.append(conta)
        print(f"Conta {conta.numero} criada para {cliente.nome}.")
        return conta

    def listar_contas(self):
        print("\n=== Contas do Banco ===")
        for conta in self.contas:
            print(f"Agência: {conta.agencia} | Conta: {conta.numero} | Cliente: {conta.cliente.nome} | Saldo: R${conta.saldo}")
        print("======================\n")

# ====== INTERFACE SIMPLES ======
def main():
    banco = Banco("Magalu Bank")

    while True:
        print("\n--- Sistema Bancário ---")
        print("1 - Registrar cliente")
        print("2 - Criar conta")
        print("3 - Depositar")
        print("4 - Sacar")
        print("5 - Extrato")
        print("6 - Listar contas")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            cpf = input("CPF: ")
            data_nascimento = input("Data de nascimento (DD/MM/AAAA): ")
            endereco = input("Endereço: ")
            banco.registrar_cliente(nome, cpf, data_nascimento, endereco)

        elif opcao == "2":
            if not banco.clientes:
                print("Nenhum cliente registrado ainda!")
                continue
            print("Clientes disponíveis:")
            for i, c in enumerate(banco.clientes):
                print(f"{i} - {c.nome}")
            idx = int(input("Escolha o cliente pelo número: "))
            tipo = input("Tipo de conta (corrente/poupança): ").lower()
            banco.criar_conta(banco.clientes[idx], tipo)

        elif opcao == "3":
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do depósito: "))
            conta = next((c for c in banco.contas if c.numero == numero), None)
            if conta:
                conta.depositar(valor)
            else:
                print("Conta não encontrada.")

        elif opcao == "4":
            numero = int(input("Número da conta: "))
            valor = float(input("Valor do saque: "))
            conta = next((c for c in banco.contas if c.numero == numero), None)
            if conta:
                conta.sacar(valor)
            else:
                print("Conta não encontrada.")

        elif opcao == "5":
            numero = int(input("Número da conta: "))
            conta = next((c for c in banco.contas if c.numero == numero), None)
            if conta:
                conta.extrato()
            else:
                print("Conta não encontrada.")

        elif opcao == "6":
            banco.listar_contas()

        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "_main_":
    main()
    