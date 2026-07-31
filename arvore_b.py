# ============================================================
# Classe do Nó da Árvore B
# ============================================================

class NoB:

    def __init__(self, folha=False):

        # Indica se o nó é folha
        self.folha = folha

        # Pessoas armazenadas no nó
        self.chaves = []

        # Nós filhos
        self.filhos = []


# ============================================================
# Classe da Árvore B
# ============================================================

class ArvoreB:

    def __init__(self):

        # Ordem da árvore
        self.ordem = 4

        # Número máximo de chaves por nó
        self.max_chaves = self.ordem - 1

        # Raiz da árvore
        self.raiz = NoB(True)

    # ========================================================
    # BUSCAR PESSOA PELO CPF
    # ========================================================

    def buscar(self, cpf, no=None):

        if no is None:
            no = self.raiz

        i = 0

        # Procura a posição onde o CPF deveria estar
        while i < len(no.chaves) and cpf > no.chaves[i].cpf:
            i += 1

        # Encontrou
        if i < len(no.chaves) and cpf == no.chaves[i].cpf:
            return no.chaves[i]

        # Se chegou em uma folha, não existe
        if no.folha:
            return None

        # Continua procurando no filho correspondente
        return self.buscar(cpf, no.filhos[i])

    # ========================================================
    # INSERÇÃO
    # ========================================================

    def inserir(self, pessoa):

        # Não permite CPF repetido
        if self.buscar(pessoa.cpf) is not None:

            print("\nCPF já cadastrado.")
            return

        raiz = self.raiz

        # Se a raiz estiver cheia,
        # cria uma nova raiz
        if len(raiz.chaves) == self.max_chaves:

            nova_raiz = NoB(False)

            nova_raiz.filhos.append(raiz)

            self.dividir_filho(nova_raiz, 0)

            self.raiz = nova_raiz

        self.inserir_nao_cheio(self.raiz, pessoa)

    # ========================================================
    # INSERÇÃO EM NÓ NÃO CHEIO
    # ========================================================

    def inserir_nao_cheio(self, no, pessoa):

        i = len(no.chaves) - 1

        # ----------------------------
        # Se for folha
        # ----------------------------

        if no.folha:

            no.chaves.append(None)

            while i >= 0 and pessoa.cpf < no.chaves[i].cpf:

                no.chaves[i + 1] = no.chaves[i]

                i -= 1

            no.chaves[i + 1] = pessoa

        # ----------------------------
        # Se não for folha
        # ----------------------------

        else:

            while i >= 0 and pessoa.cpf < no.chaves[i].cpf:
                i -= 1

            i += 1

            # Filho cheio
            if len(no.filhos[i].chaves) == self.max_chaves:

                self.dividir_filho(no, i)

                if pessoa.cpf > no.chaves[i].cpf:
                    i += 1

            self.inserir_nao_cheio(no.filhos[i], pessoa)

    # ========================================================
    # DIVISÃO DE NÓ
    # ========================================================

    def dividir_filho(self, pai, indice):

        filho_cheio = pai.filhos[indice]

        novo_no = NoB(filho_cheio.folha)

        # Para ordem 4, a chave central fica na posição 1
        meio = 1

        chave_central = filho_cheio.chaves[meio]

        # Novo nó recebe as chaves da direita
        novo_no.chaves = filho_cheio.chaves[meio + 1:]

        # Nó antigo permanece com as chaves da esquerda
        filho_cheio.chaves = filho_cheio.chaves[:meio]

        # Se possuir filhos,
        # eles também precisam ser divididos
        if not filho_cheio.folha:

            novo_no.filhos = filho_cheio.filhos[meio + 1:]

            filho_cheio.filhos = filho_cheio.filhos[:meio + 1]

        # Insere no pai
        pai.chaves.insert(indice, chave_central)

        pai.filhos.insert(indice + 1, novo_no)

        # ========================================================
    # LISTAR PESSOAS EM ORDEM
    # ========================================================

    def listar(self):

        pessoas = []

        self._listar(self.raiz, pessoas)

        return pessoas

    def _listar(self, no, pessoas):

        for i in range(len(no.chaves)):

            # Visita o filho da esquerda
            if not no.folha:
                self._listar(no.filhos[i], pessoas)

            # Visita a chave
            pessoas.append(no.chaves[i])

        # Visita o último filho
        if not no.folha:
            self._listar(no.filhos[-1], pessoas)

    # ========================================================
    # IMPRIMIR ÁRVORE
    # ========================================================

    def imprimir(self, no=None, nivel=0):

        if no is None:
            no = self.raiz

        espacos = "   " * nivel

        print(f"{espacos}" + "=" * 40)
        print(f"{espacos}Nível {nivel}")
        print(f"{espacos}" + "=" * 40)

        if len(no.chaves) == 0:
            print(f"{espacos}(vazio)")

        for pessoa in no.chaves:

            print(f"{espacos}CPF: {pessoa.cpf}")
            print(f"{espacos}Nome: {pessoa.nome}")
            print(f"{espacos}Empresa: {pessoa.empresa}")
            print(f"{espacos}Cargo: {pessoa.cargo}")
            print(f"{espacos}Telefone: {pessoa.telefone}")
            print(f"{espacos}Cidade: {pessoa.cidade}")
            print()

        # Imprime os filhos recursivamente
        if not no.folha:

            for filho in no.filhos:

                self.imprimir(filho, nivel + 1)