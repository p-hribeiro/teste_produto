# src/models/produto.py
from __future__ import annotations


class Produto:
    """
    Entidade de domínio que representa um Produto.
    Demonstra:
    - __init__
    - __str__
    - Encapsulamento
    - Propriedades com validação
    """

    def __init__(self, id_: int, nome: str, preco: float, ativo: bool = True) -> None:
        self._id: int = id_
        self.nome: str = nome
        self._preco: float = 0.0
        self.preco = preco
        self.ativo: bool = ativo

    def __str__(self) -> str:
        return f"Produto(id={self._id}, nome={self.nome}, preco={self._preco:.2f}, ativo={self.ativo})"

    @property
    def id(self) -> int:
        """ID é somente leitura."""
        return self._id

    @property
    def preco(self) -> float:
        return self._preco

    @preco.setter
    def preco(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O preço não pode ser negativo.")
        self._preco = valor

    def aplicar_desconto(self, percentual: float) -> None:
        if not (0 <= percentual <= 100):
            raise ValueError("Percentual de desconto deve estar entre 0 e 100.")
        desconto = self._preco * (percentual / 100)
        self._preco -= desconto

    def ativar(self) -> None:
        self.ativo = True

    def desativar(self) -> None:
        self.ativo = False