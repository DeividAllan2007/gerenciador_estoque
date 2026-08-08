from database import inserir_dados, tabela_produtos, listar_produtos, excluir_produto, buscar_produto, editar_produtos

def menu():
    print("Sistema de Estoque")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Editar Produto")
    print("4 - Buscar Produto")
    print("5 - Excluir Produtos")
    print("0 - Sair")

def procurar_produto():
    nome = input("Digite o nome do produto que deseja buscar: ")
    produto = buscar_produto(nome)
    if produto:
        print(("-"*30))
        print(f"ID: {produto[0]}")
        print(f"Nome: {produto[1]}")
        print(f"Categoria: {produto[2]}")
        print(f"Quantidade: {produto[3]}")
        print(f"Preço: R$ {produto[4]:.2f}")
        print(f"Fornecedor: {produto[5]}")
    else:
        print("Produto não encontrado.")

def cadastrar_produto():
    nome = input("Nome do produto: ")
    categoria = input("Categoria do produto: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preço : "))
    fornecedor = input("Fornecedor: ")
    inserir_dados(nome, categoria, quantidade, preco, fornecedor)
    print("\nProduto cadastrado com sucesso!")

def exclusao_produto():
    id = int(input("Digite o ID do produto que deseja excluir: "))
    excluir_produto(id)

def editar():
    produto_id = int(input("Digite o ID do produto que deseja editar: "))
    quantidade = int(input("Digite a nova quantidade"))
    preco = float(input("Digite o novo preço: "))
    editar_produtos(produto_id, quantidade, preco)

def main():
    tabela_produtos()

    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            editar()
        elif opcao == "4":
            procurar_produto()
        elif opcao == "5":
            exclusao_produto()
        elif opcao == "0":
            print("Encerrando Sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main() 