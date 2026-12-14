# Exemplos — Gestão de reservas de equipamento multimédia

## Exemplo 1 — Impedir sobreposição de reservas

**Contexto:** uma câmara está reservada de 5 a 8 de novembro.

- Dado que a câmara está reservada de 5 a 8 de novembro
- Quando um utilizador tenta reservá-la de 7 a 10 de novembro
- Então o sistema deve recusar a nova reserva por existir sobreposição.

**Regra:** dois períodos sobrepõem-se quando o início de um é anterior ao fim do outro e o fim é posterior ao início do outro. Consideram-se intervalos [início, fim), isto é, uma reserva pode começar no mesmo dia em que termina a anterior.

## Exemplo 2 — Aceitar reservas consecutivas

**Contexto:** uma câmara está reservada de 5 a 8 de novembro.

- Dado que a câmara está reservada de 5 a 8 de novembro
- Quando outro utilizador a tenta reservar de 8 a 10 de novembro
- Então o sistema deve aceitar a reserva, porque os períodos são consecutivos e não se sobrepõem.

## Exemplo 3 — Rejeitar um período inválido

- Dado que um utilizador indica 10 de novembro como início
- Quando indica 8 de novembro como fim
- Então o sistema deve rejeitar o período, porque a data final não pode ser anterior à data inicial.

## Pressupostos deste exercício

- As datas são recebidas como objetos `date` do Python.
- O equipamento é identificado fora destas funções; aqui testa-se apenas a regra temporal.
- A data final é exclusiva para permitir reservas consecutivas.
