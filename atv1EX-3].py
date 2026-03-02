class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return True
        return False

    def devolver(self):
        self.disponivel = True

    def __str__(self):
        status = "disponível" if self.disponivel else "emprestado"
        return f"titulo: {self.titulo} | autor: {self.autor} | status: {status}"


class Usuario:
    def __init__(self, ra, nome):
        self.ra = ra
        self.nome = nome
        self.livros_emprestados = []

    def emprestar_livro(self, livro):
        self.livros_emprestados.append(livro)

    def devolver_livro(self, livro):
        if livro in self.livros_emprestados:
            self.livros_emprestados.remove(livro)
            return True
        return False

    def listar_livros(self):
        if not self.livros_emprestados:
            print("nenhum livro emprestado")
        else:
            for livro in self.livros_emprestados:
                print(livro)


class Biblioteca:
    def __init__(self):
        self.lista_livros = []
        self.lista_usuarios = []

    def cadastrar_livro(self, livro):
        for l in self.lista_livros:
            if l.titulo == livro.titulo:
                print("livro já cadastrado")
                return
        self.lista_livros.append(livro)
        print("livro cadastrado com sucesso")

    def cadastrar_usuario(self, usuario):
        for u in self.lista_usuarios:
            if u.ra == usuario.ra:
                print("usuário já cadastrado")
                return
        self.lista_usuarios.append(usuario)
        print("usuário cadastrado com sucesso")

    def realizar_emprestimo(self, ra, titulo_livro):
        usuario = None
        livro = None

        for u in self.lista_usuarios:
            if u.ra == ra:
                usuario = u

        for l in self.lista_livros:
            if l.titulo == titulo_livro:
                livro = l

        if not usuario:
            print("usuário não encontrado")
            return

        if not livro:
            print("livro não encontrado")
            return

        if not livro.disponivel:
            print("livro indisponível")
            return

        livro.emprestar()
        usuario.emprestar_livro(livro)
        print("empréstimo realizado com sucesso")

    def realizar_devolucao(self, ra, titulo_livro):
        usuario = None
        livro = None

        for u in self.lista_usuarios:
            if u.ra == ra:
                usuario = u

        for l in self.lista_livros:
            if l.titulo == titulo_livro:
                livro = l

        if not usuario or not livro:
            print("usuário ou livro não encontrado")
            return

        if usuario.devolver_livro(livro):
            livro.devolver()
            print("devolução realizada com sucesso")
        else:
            print("usuário não possui esse livro emprestado")

    def listar_livros_disponiveis(self):
        for livro in self.lista_livros:
            if livro.disponivel:
                print(livro)

    def listar_livros_emprestados_usuario(self, ra):
        for u in self.lista_usuarios:
            if u.ra == ra:
                u.listar_livros()
                return
        print("usuário não encontrado")

biblioteca = Biblioteca()

while True:
    print("\n1- Cadastrar livro")
    print("2- Cadastrar usuário")
    print("3- Realizar empréstimo")
    print("4- Realizar devolução")
    print("5- Listar livros disponíveis")
    print("6- Listar livros emprestados ao usuário")
    print("7- Finalizar")

    opcao = input("O que você deseja?: ")

    if opcao == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        livro = Livro(titulo, autor)
        biblioteca.cadastrar_livro(livro)

    elif opcao == "2":
        ra = input("RA: ")
        nome = input("Nome: ")
        usuario = Usuario(ra, nome)
        biblioteca.cadastrar_usuario(usuario)

    elif opcao == "3":
        ra = input("RA do usuário: ")
        titulo = input("Título do livro: ")
        biblioteca.realizar_emprestimo(ra, titulo)

    elif opcao == "4":
        ra = input("RA do usuário: ")
        titulo = input("Título do livro: ")
        biblioteca.realizar_devolucao(ra, titulo)

    elif opcao == "5":
        biblioteca.listar_livros_disponiveis()

    elif opcao == "6":
        ra = input("RA do usuário: ")
        biblioteca.listar_livros_emprestados_usuario(ra)

    elif opcao == "7":
        print("Sistema finalizado.")
        break

    else:
        print("Opção inválida.")