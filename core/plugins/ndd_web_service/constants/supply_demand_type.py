from enum import Enum


class SupplyDemandType(int, Enum):
    SEGURANCA = 1
    PROGRAMACAO = 2
    ACABANDO = 3
    PORTAL_DE_SERVICOS = 4