
class Filme:
     
    def __init__(self, titulo, genero, diretor, pais_origem, produtora, classificacao, avaliacao, duracao, ano):
        self._titulo = self._validar_string(titulo,"titulo")
        self._genero = self._validar_string(genero,"genêro")
        self._diretor= self._validar_string(diretor,"diretor")
        self._pais_origem = self._validar_string(pais_origem,"pais de origem")
        self._produtora = self._validar_string(produtora, "produtora")
        self._classificacao = self._validar_string(classificacao,"classificação")
        self._avaliacao = self._validar_avaliacao(avaliacao)
        self._duracao = self._validar_int(duracao,"duração")
        self._ano = self._validar_int(ano,"ano")
        

    @staticmethod
    def _validar_string(valor,atributo): 
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O atributo {atributo} deve ser um texto não vazio!")
        return valor.strip()

    @staticmethod
    def _validar_int(valor,atributo):
            if type(valor) is not int or valor <=0:
                raise ValueError(f"o atributo {atributo} deve ser um numero não vazio")
            return valor

    @staticmethod
    def _validar_avaliacao(valor):
        if type(valor) not in (int, float) or not 0 <= valor <= 10:
            raise ValueError("A avaliação deve ser um número entre 0 e 10.")
        return valor

    
#================================================================================================

#=========================================================================================#
    # Propriedades de leitura (@property)

    @property
    def titulo(self):
        return self._titulo
    
    @property
    def genero(self):
        return self._genero
    
    @property
    def diretor(self):
        return self._diretor
    
    @property
    def pais_origem(self):
        return self._pais_origem
        
    @property
    def produtora(self):
        return self._produtora

    @property
    def classificacao(self):
        return self._classificacao

    @property
    def duracao(self):
            return self._duracao

    @property
    def ano(self):
            return self._ano

    @property
    def avaliacao(self):
        return self._avaliacao

    # Representação textual do objeto (__str__)
    def __str__(self):
        horas = self._duracao // 60
        minutos = self._duracao % 60
        return (f"{self._titulo} ({self._ano}) - Diretor:{self._diretor} | "
            f"{self._genero} - {horas}h{minutos:02d}min | Nota: {self._avaliacao}")

    #=========================================================================================#
        
    #=========================================================================================#
    # Métodos de exibição de atributos   
    def mostrar_titulo(self):
        print(f"Nome do filme: {self._titulo}.") 

    def mostrar_genero(self):
        print(f"Gênero: {self._genero}.")  
        
    def mostrar_diretor(self):
        print(f"Diretor: {self._diretor}.")
        
    def mostrar_pais_origem(self):
        print(f"País de origem: {self._pais_origem}.")

    def mostrar_produtora(self):
        print(f"Produtora: {self._produtora}.")
        
    def mostrar_classificacao(self):
        print(f"Classificação: {self._classificacao}.")

    def mostrar_duracao(self):
            print(f"Duração: {self._duracao} minutos.")

    def mostrar_ano(self):
            print(f"Ano de lançamento: {self._ano}.")

    def mostrar_avaliacao(self):
        print(f"Avaliação: {self._avaliacao}.")
            
    # Método para mostrar todas as informações
    def mostrar_detalhe(self):
        self.mostrar_titulo()
        self.mostrar_genero()
        self.mostrar_diretor()
        self.mostrar_pais_origem()
        self.mostrar_produtora()
        self.mostrar_classificacao()
        self.mostrar_avaliacao()
        self.mostrar_duracao()
        self.mostrar_ano()
        
   
    #=========================================================================================#  
    #=========================================================================================#

     # Métodos de Alterações
        
    def alterar_titulo(self, novo_titulo):
        self._titulo = self._validar_string(novo_titulo, "título")
        print(f"Título atualizado para: {self._titulo}")

    def alterar_genero(self, novo_genero):
        self._genero = self._validar_string(novo_genero, "gênero")
        print(f"Gênero atualizado para: {self._genero}")  

    def alterar_diretor(self, novo_diretor):
        self._diretor = self._validar_string(novo_diretor, "diretor")
        print(f"Diretor atualizado para: {self._diretor}")  

    def alterar_pais_origem(self, novo_pais):
        self._pais_origem = self._validar_string(novo_pais, "país de origem")
        print(f"País de origem atualizado para: {self._pais_origem}")  

    def alterar_produtora(self, nova_produtora):
        self._produtora = self._validar_string(nova_produtora, "produtora")
        print(f"Produtora atualizada para: {self._produtora}")

    def alterar_classificacao(self, nova_classificacao):
        self._classificacao = self._validar_string(nova_classificacao, "classificação")
        print(f"Classificação atualizada para: {self._classificacao}") 

    def alterar_duracao(self, nova_duracao):
        self._duracao = self._validar_int(nova_duracao, "duração")
        print(f"Duração atualizada para: {self._duracao} minutos.")  

    def alterar_ano(self, novo_ano):
        self._ano = self._validar_int(novo_ano, "ano")
        print(f"Ano de lançamento atualizado para: {self._ano}") 

    def alterar_avaliacao(self, nova_avaliacao):
        self._avaliacao = self._validar_avaliacao(nova_avaliacao)
        print(f"Avaliação atualizada para: {self._avaliacao}")

    #=========================================================================================#