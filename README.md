# Aula 9 — Levantamento, exemplos e testes de aceitação

Repositório de treino da Aula 9. O exemplo de domínio utilizado é a gestão de reservas de equipamento multimédia.

## Requisitos
- Python 3.10 ou superior
- pytest

## Preparação no Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
```

## Estrutura
- `exemplos.md`: exemplos e regras observáveis.
- `tests/aceitacao/`: testes de aceitação.
- `src/reservas.py`: implementação mínima exercitada pelos testes.
- `RETRO.md`: reflexão sobre o trabalho.

**Nota sobre TDD e commits:** os testes e a implementação incluídos representam o estado final funcional. Para cumprir a evidência de commits pedida pela docente, regista no teu Git os passos reais: primeiro o teste (RED), depois cada correção (GREEN) e, se necessário, a refatoração (REFACTOR). Não cries commits retroativos nem afirmes que fizeste experiências que não realizaste.
