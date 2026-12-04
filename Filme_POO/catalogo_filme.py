import csv
from filme import Filme

class CatalogoFilmes:
    def __init__(self):
        self._filmes = []
        self._filme_atual = None
        self._reproducoes = {}
        self._favoritos = []
        self._avaliacoes = {}

#===========================================================================
    @staticmethod
    def _normalizar(texto):
            return texto.strip().lower()

    def verificar_duplicidade(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme.")

        for cadastrado in self._filmes:
            if (self._normalizar(cadastrado.titulo) == self._normalizar(filme.titulo) and
                self._normalizar(cadastrado.diretor) == self._normalizar(filme.diretor) and
                self._normalizar(cadastrado.genero) == self._normalizar(filme.genero) and
                self._normalizar(cadastrado.pais_origem) == self._normalizar(filme.pais_origem) and
                self._normalizar(cadastrado.produtora) == self._normalizar(filme.produtora) and
                cadastrado.duracao == filme.duracao and
                cadastrado.ano == filme.ano):
                return True
            return False

    def adicionar_filme(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme.")

        if self.verificar_duplicidade(filme):
            print("Cadastro não realizado: filme duplicado!")
            return False

        self._filmes.append(filme)
        self._reproducoes[filme] = 0
        print(f"O filme '{filme.titulo}' foi adicionado ao catálogo de filmes!")
        return True

    def remover_filme(self, filme):
        if filme not in self._filmes:
            return False

        if self._filme_atual is filme:
            self._filme_atual = None

        if filme in self._favoritos:
            self._favoritos.remove(filme)

        self._reproducoes.pop(filme, None)
        self._avaliacoes.pop(filme, None)
        self._filmes.remove(filme)
        return True

#===========================================================================
    # Aqui vamos implementar os métodos de reprodução e pausa de filmes
    def reproduzir(self, filme):
        if filme not in self._filmes:
            print("O filme não está cadastrado no catálogo!")
            return False

        if self._filme_atual is filme:
            print(f"O filme '{filme.titulo}' já está sendo reproduzido!")
            return False

        self._filme_atual = filme
        self._reproducoes[filme] += 1
        print(f"Reproduzindo: {filme.titulo}")
        return True

    def pausar(self):
        if self._filme_atual is None:
            print("Nenhum filme está sendo reproduzido!")
            return False

        print(f"Reprodução pausada: {self._filme_atual.titulo}")
        self._filme_atual = None
        return True 

#===========================================================================
   # Aqui vamos implementar os métodos de favoritar e desfavoritar filmes
    def favoritar_filme(self, filme):
        if filme not in self._filmes or filme in self._favoritos:
            return False
        
        self._favoritos.append(filme)
        print(f"O filme '{filme.titulo}' foi adicionado á sua lista de filmes favoritos!")
        return True

    def desfavoritar_filme(self, filme):
        if filme not in self._favoritos:
            return False

        self._favoritos.remove(filme)
        print(f"O filme '{filme.titulo}' foi removido da sua lista de filmes favoritos!")
        return True

#===========================================================================
     # Aqui vamos implementar os métodos de avaliar filmes
    def avaliar_filme(self, filme, nota):
        if filme not in self._filmes:
            print("O filme não está cadastrado no catálogo!")
            return False

        self._avaliacoes[filme] = Filme._validar_avaliacao(nota)
        print(f"Você avaliou '{filme.titulo}' com nota {nota}.")
        return True

#===========================================================================
     # Aqui vamos implementar os métodos de listar filmes e favoritos

    def listar_filmes(self):
        for filme in self._filmes:
            print(filme)

    def listar_favoritos(self):
        for filme in self._favoritos:
            print(filme)

#===========================================================================
    # Aqui vamos filtrar pelos atributos do filme, como gênero, diretor, país de origem, produtora ,classificação , duração e ano de lançamento
    def filtrar_por_titulo(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.titulo)]
    
    def filtrar_por_genero(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.genero)]

    def filtrar_por_diretor(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.diretor)]
    
    def filtrar_por_pais_origem(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.pais_origem)]

    def filtrar_por_produtora(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.produtora)]

    def filtrar_por_classificacao(self, termo):
        termo = self._normalizar(termo)
        return [filme for filme in self._filmes
                if termo in self._normalizar(filme.classificacao)]

    def filtrar_por_duracao(self, min_duracao, max_duracao):

        return [filme for filme in self._filmes
                if min_duracao <= filme.duracao <= max_duracao]

    def filtrar_por_ano(self, ano):
            return [filme for filme in self._filmes
                    if filme.ano == ano]
    
    