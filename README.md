# Aula 9 — Levantamento, exemplos e testes de aceitação

Exercício de treino sobre regras de reservas de equipamento multimédia.

## Preparar no Windows 11

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
```

## Estrutura

- `exemplos.md` — cenários em linguagem Dado/Quando/Então.
- `src/reservas.py` — regras de validação e deteção de conflitos.
- `tests/aceitacao/test_reservas.py` — testes de aceitação.
- `RETRO.md` — retrospetiva de treino.
- `docs/COMO_REGISTAR_TDD.md` — orientação para documentar os ciclos TDD.

## Importante sobre os commits

Este ZIP contém o estado final funcional. Não cria nem simula commits anteriores. Os commits `red:`, `green:` e `refactor:` têm de ser feitos no teu repositório Git, durante as etapas reais de teste e implementação. Consulta `docs/COMO_REGISTAR_TDD.md`.
