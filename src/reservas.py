"""Regras temporais para reservas de equipamento multimédia."""

from datetime import date
from collections.abc import Iterable


Periodo = tuple[date, date]


def validar_periodo(data_inicio: date, data_fim: date) -> None:
    """Valida um período [início, fim), exigindo fim posterior ao início."""
    if data_fim <= data_inicio:
        raise ValueError("A data de fim tem de ser posterior à data de início.")


def existe_conflito(
    inicio_existente: date,
    fim_existente: date,
    novo_inicio: date,
    novo_fim: date,
) -> bool:
    """Indica se dois períodos [início, fim) se sobrepõem."""
    validar_periodo(inicio_existente, fim_existente)
    validar_periodo(novo_inicio, novo_fim)
    return novo_inicio < fim_existente and novo_fim > inicio_existente


def pode_reservar(
    inicio_existente: date,
    fim_existente: date,
    novo_inicio: date,
    novo_fim: date,
) -> bool:
    """Devolve True quando o novo período não colide com o existente."""
    return not existe_conflito(
        inicio_existente, fim_existente, novo_inicio, novo_fim
    )


def encontrar_conflitos(
    reservas_existentes: Iterable[Periodo],
    nova_reserva: Periodo,
) -> list[Periodo]:
    """Devolve todas as reservas existentes que colidem com a nova reserva."""
    novo_inicio, novo_fim = nova_reserva
    validar_periodo(novo_inicio, novo_fim)

    conflitos = []
    for inicio, fim in reservas_existentes:
        if existe_conflito(inicio, fim, novo_inicio, novo_fim):
            conflitos.append((inicio, fim))
    return conflitos


def pode_reservar_varias(
    reservas_existentes: Iterable[Periodo],
    nova_reserva: Periodo,
) -> bool:
    """Devolve True se a nova reserva não colidir com nenhuma existente."""
    return len(encontrar_conflitos(reservas_existentes, nova_reserva)) == 0
