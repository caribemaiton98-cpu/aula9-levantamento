from datetime import date

import pytest

from src.reservas import pode_reservar, validar_periodo


def test_dado_camara_reservada_5_a_8_quando_reservo_7_a_10_entao_recusa():
    assert pode_reservar(
        date(2026, 11, 5),
        date(2026, 11, 8),
        date(2026, 11, 7),
        date(2026, 11, 10),
    ) is False


def test_dado_camara_reservada_5_a_8_quando_reservo_8_a_10_entao_aceita():
    assert pode_reservar(
        date(2026, 11, 5),
        date(2026, 11, 8),
        date(2026, 11, 8),
        date(2026, 11, 10),
    ) is True


def test_dado_data_fim_anterior_quando_valido_periodo_entao_lanca_erro():
    with pytest.raises(ValueError, match="posterior"):
        validar_periodo(date(2026, 11, 10), date(2026, 11, 8))


def test_dado_periodo_com_mesmo_inicio_e_fim_quando_valido_entao_lanca_erro():
    with pytest.raises(ValueError, match="posterior"):
        validar_periodo(date(2026, 11, 8), date(2026, 11, 8))
