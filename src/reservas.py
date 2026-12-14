"""Regras temporais mínimas para reservas de equipamento."""

from datetime import date


def validar_periodo(data_inicio: date, data_fim: date) -> None:
    """Valida um período de reserva [início, fim)."""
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
