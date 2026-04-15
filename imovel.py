"""
Imobiliária R.M - Sistema de Orçamento de Aluguel
Orientação a Objetos - Python
"""
 
 
class Imovel:
    """Classe base que representa um imóvel para locação."""
 
    VALOR_CONTRATO = 2000.00
    MAX_PARCELAS = 5
 
    def __init__(self, quartos: int = 1):
        self.quartos = quartos
        self._valor_base = 0.0
 
    def calcular_aluguel(self) -> float:
        raise NotImplementedError("Subclasses devem implementar calcular_aluguel()")
 
    def calcular_parcela_contrato(self, parcelas: int) -> float:
        if parcelas < 1 or parcelas > self.MAX_PARCELAS:
            raise ValueError(f"Parcelas devem ser entre 1 e {self.MAX_PARCELAS}.")
        return self.VALOR_CONTRATO / parcelas
 
    def gerar_orcamento(self, parcelas: int) -> dict:
        aluguel = self.calcular_aluguel()
        parcela = self.calcular_parcela_contrato(parcelas)
        return {
            "tipo": self.__class__.__name__,
            "aluguel_mensal": aluguel,
            "parcelas_contrato": parcelas,
            "valor_parcela_contrato": parcela,
            "total_primeiro_mes": aluguel + parcela,
            "itens": self.detalhar_itens(),
        }
 
    def detalhar_itens(self) -> list:
        raise NotImplementedError("Subclasses devem implementar detalhar_itens()")
 
 
class Apartamento(Imovel):
    """Apartamento: R$700/quarto, +R$200 no 2º quarto, garagem +R$300, desconto 5% sem crianças."""
 
    VALOR_POR_QUARTO = 700.00
    ADICIONAL_SEGUNDO_QUARTO = 200.00
    VALOR_GARAGEM = 300.00
    DESCONTO_SEM_CRIANCAS = 0.05
 
    def __init__(self, quartos: int = 1, garagem: bool = False, tem_criancas: bool = True):
        super().__init__(quartos)
        self.garagem = garagem
        self.tem_criancas = tem_criancas
 
    def calcular_aluguel(self) -> float:
        valor = self.VALOR_POR_QUARTO * self.quartos
        if self.quartos == 2:
            valor += self.ADICIONAL_SEGUNDO_QUARTO
        if self.garagem:
            valor += self.VALOR_GARAGEM
        if not self.tem_criancas:
            valor -= valor * self.DESCONTO_SEM_CRIANCAS
        return round(valor, 2)
 
    def detalhar_itens(self) -> list:
        itens = []
        base = self.VALOR_POR_QUARTO * self.quartos
        itens.append({"descricao": f"Apartamento ({self.quartos} quarto(s))", "valor": base})
        if self.quartos == 2:
            itens.append({"descricao": "Adicional 2º quarto", "valor": self.ADICIONAL_SEGUNDO_QUARTO})
        if self.garagem:
            itens.append({"descricao": "Vaga de garagem", "valor": self.VALOR_GARAGEM})
        if not self.tem_criancas:
            subtotal = base + (self.ADICIONAL_SEGUNDO_QUARTO if self.quartos == 2 else 0) + (self.VALOR_GARAGEM if self.garagem else 0)
            desconto = round(subtotal * self.DESCONTO_SEM_CRIANCAS, 2)
            itens.append({"descricao": "Desconto sem crianças (5%)", "valor": -desconto})
        return itens
 
 
class Casa(Imovel):
    """Casa: R$900/quarto, +R$250 no 2º quarto, garagem +R$300."""
 
    VALOR_POR_QUARTO = 900.00
    ADICIONAL_SEGUNDO_QUARTO = 250.00
    VALOR_GARAGEM = 300.00
 
    def __init__(self, quartos: int = 1, garagem: bool = False):
        super().__init__(quartos)
        self.garagem = garagem
 
    def calcular_aluguel(self) -> float:
        valor = self.VALOR_POR_QUARTO * self.quartos
        if self.quartos == 2:
            valor += self.ADICIONAL_SEGUNDO_QUARTO
        if self.garagem:
            valor += self.VALOR_GARAGEM
        return round(valor, 2)
 
    def detalhar_itens(self) -> list:
        itens = []
        base = self.VALOR_POR_QUARTO * self.quartos
        itens.append({"descricao": f"Casa ({self.quartos} quarto(s))", "valor": base})
        if self.quartos == 2:
            itens.append({"descricao": "Adicional 2º quarto", "valor": self.ADICIONAL_SEGUNDO_QUARTO})
        if self.garagem:
            itens.append({"descricao": "Vaga de garagem", "valor": self.VALOR_GARAGEM})
        return itens
 
 
class Estudio(Imovel):
    """Estúdio: R$1200 fixo, estacionamento R$250 (2 vagas), vagas extras R$60 cada."""
 
    VALOR_FIXO = 1200.00
    VALOR_ESTACIONAMENTO_BASE = 250.00
    VALOR_VAGA_EXTRA = 60.00
    VAGAS_BASE = 2
 
    def __init__(self, vagas_estacionamento: int = 0):
        super().__init__(quartos=0)
        self.vagas_estacionamento = vagas_estacionamento
 
    def calcular_aluguel(self) -> float:
        valor = self.VALOR_FIXO
        if self.vagas_estacionamento > 0:
            valor += self.VALOR_ESTACIONAMENTO_BASE
            vagas_extras = max(0, self.vagas_estacionamento - self.VAGAS_BASE)
            valor += vagas_extras * self.VALOR_VAGA_EXTRA
        return round(valor, 2)
 
    def detalhar_itens(self) -> list:
        itens = [{"descricao": "Estúdio (valor fixo)", "valor": self.VALOR_FIXO}]
        if self.vagas_estacionamento > 0:
            itens.append({"descricao": f"Estacionamento (2 vagas base)", "valor": self.VALOR_ESTACIONAMENTO_BASE})
            extras = max(0, self.vagas_estacionamento - self.VAGAS_BASE)
            if extras > 0:
                itens.append({"descricao": f"{extras} vaga(s) extra(s)", "valor": extras * self.VALOR_VAGA_EXTRA})
        return itens
 