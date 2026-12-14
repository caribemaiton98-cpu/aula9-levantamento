from datetime import date

import pytest

from src.reservas import (
    encontrar_conflitos,
    pode_reservar,
    pode_reservar_varias,
    validar_periodo,
)


def test_dado_camara_reservada_5_a_8_quando_reservo_7_a_10_entao_recusa():
    assert pode_reservar(
        date(2026, 11, 5), date(2026, 11, 8),
        date(2026, 11, 7), date(2026, 11, 10),
    ) is False


def test_dado_camara_reservada_5_a_8_quando_reservo_8_a_10_entao_aceita():
    assert pode_reservar(
        date(2026, 11, 5), date(2026, 11, 8),
        date(2026, 11, 8), date(2026, 11, 10),
    ) is True


def test_dado_data_fim_anterior_quando_valido_periodo_entao_lanca_erro():
    with pytest.raises(ValueError, match="posterior"):
        validar_periodo(date(2026, 11, 10), date(2026, 11, 8))


def test_dado_periodo_com_mesmo_inicio_e_fim_quando_valido_entao_lanca_erro():
    with pytest.raises(ValueError, match="posterior"):
        validar_periodo(date(2026, 11, 8), date(2026, 11, 8))


def test_dado_varias_reservas_quando_nova_reserva_colide_com_uma_entao_recusa():
    reservas_existentes = [
        (date(2026, 11, 5), date(2026, 11, 8)),
        (date(2026, 11, 12), date(2026, 11, 15)),
    ]
    nova_reserva = (date(2026, 11, 7), date(2026, 11, 10))

    assert pode_reservar_varias(reservas_existentes, nova_reserva) is False


def test_dado_varias_reservas_quando_nova_reserva_nao_colide_entao_aceita():
    reservas_existentes = [
        (date(2026, 11, 5), date(2026, 11, 8)),
        (date(2026, 11, 12), date(2026, 11, 15)),
    ]
    nova_reserva = (date(2026, 11, 8), date(2026, 11, 12))

    assert pode_reservar_varias(reservas_existentes, nova_reserva) is True


def test_dado_varias_reservas_quando_procuro_conflitos_entao_devolve_so_os_colidentes():
    reservas_existentes = [
        (date(2026, 11, 5), date(2026, 11, 8)),
        (date(2026, 11, 12), date(2026, 11, 15)),
    ]
    nova_reserva = (date(2026, 11, 7), date(2026, 11, 10))

    assert encontrar_conflitos(reservas_existentes, nova_reserva) == [
        (date(2026, 11, 5), date(2026, 11, 8))
    ]


def test_dado_periodo_novo_invalido_quando_procuro_conflitos_entao_lanca_erro():
    with pytest.raises(ValueError, match="posterior"):
        encontrar_conflitos(
            [],
            (date(2026, 11, 10), date(2026, 11, 9)),
        )
