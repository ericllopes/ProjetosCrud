# LISTA DE CONTROLES

controles = []


# CADASTRAR CONTROLE

def cadastrar_controle():
    marca = input("Digite a marca: ")
    tipo = input("Digite o tipo: ")

    controle = {
        "marca": marca,
        "tipo": tipo,
        "volume": 10,
        "canal": 1,
        "ligado": False
    }

    controles.append(controle)

    print("Controle cadastrado!")


# VISUALIZAR CONTROLES

def visualizar_controles():
    if len(controles) > 0:

        print("\\n--- CONTROLES CADASTRADOS ---")

        for i in range(len(controles)):
            print("\\nControle", i + 1)
            print("Marca:", controles[i]["marca"])
            print("Tipo:", controles[i]["tipo"])
            print("Volume:", controles[i]["volume"])
            print("Canal:", controles[i]["canal"])
            print("Status:", controles[i]["ligado"])

    else:
        print("Nenhum controle cadastrado!")


# SELECIONAR CONTROLE

def selecionar_controle():
    if len(controles) > 0:

        print("\\n--- CONTROLES CADASTRADOS ---")

        for i in range(len(controles)):
            print(i + 1, "-", controles[i]["marca"])

        numero = int(input("\\nEscolha o controle: "))

        if numero >= 1 and numero <= len(controles):
            return numero - 1
        else:
            print("Controle inválido!")
            return None

    else:
        print("Nenhum controle cadastrado!")
        return None


# ATUALIZAR CONTROLE

def atualizar_controle():
    indice = selecionar_controle()

    if indice is not None:
        controles[indice]["marca"] = input("Digite a nova marca: ")
        controles[indice]["tipo"] = input("Digite o novo tipo: ")

        print("Controle atualizado!")


# EXCLUIR CONTROLE

def excluir_controle():
    indice = selecionar_controle()

    if indice is not None:
        controles.pop(indice)

        print("Controle excluído!")


# USAR CONTROLE

def usar_controle():
    indice = selecionar_controle()

    if indice is not None:

        while True:

            print("\\n===== FUNÇÕES DO CONTROLE =====")
            print("1 - Ligar/Desligar")
            print("2 - Aumentar volume")
            print("3 - Diminuir volume")
            print("4 - Próximo canal")
            print("5 - Canal anterior")
            print("0 - Voltar")

            comando = input("Escolha: ")

            match comando:

                case "1":
                    controles[indice]["ligado"] = not controles[indice]["ligado"]

                    if controles[indice]["ligado"] == True:
                        print("Estado da TV: ligado")
                    else:
                        print("Estado da TV: desligado")

                case "2":
                    if controles[indice]["ligado"] == True:
                        if controles[indice]["volume"] < 100:
                            controles[indice]["volume"] += 10

                        print("Volume:", controles[indice]["volume"])
                    else:
                        print("A TV está desligada!")

                case "3":
                    if controles[indice]["ligado"] == True:
                        if controles[indice]["volume"] > 0:
                            controles[indice]["volume"] -= 10

                        print("Volume:", controles[indice]["volume"])
                    else:
                        print("A TV está desligada!")

                case "4":
                    if controles[indice]["ligado"] == True:
                        controles[indice]["canal"] += 1

                        print("Canal:", controles[indice]["canal"])
                    else:
                        print("A TV está desligada!")

                case "5":
                    if controles[indice]["ligado"] == True:
                        if controles[indice]["canal"] > 1:
                            controles[indice]["canal"] -= 1

                        print("Canal:", controles[indice]["canal"])
                    else:
                        print("A TV está desligada!")

                case "0":
                    break

                case _:
                    print("Opção inválida!")


# MENU PRINCIPAL

while True:

    print("\\n===== CONTROLE REMOTO =====")
    print("1 - Cadastrar controle")
    print("2 - Ver controles")
    print("3 - Atualizar controle")
    print("4 - Excluir controle")
    print("5 - Usar controle")
    print("0 - Sair")

    opcao = input("\\nEscolha uma ação: ")

    match opcao:

        case "1":
            cadastrar_controle()

        case "2":
            visualizar_controles()

        case "3":
            atualizar_controle()

        case "4":
            excluir_controle()

        case "5":
            usar_controle()

        case "0":
            print("Saindo do programa...")
            break

        case _:
            print("Opção inválida!")
