# Exemplos — Gestão de reservas de equipamento multimédia

Os períodos são representados como intervalos [início, fim): a data final não está incluída. Assim, uma reserva pode começar no dia em que termina a anterior.

## Exemplo 1 — Recusar sobreposição

- **Dado** que uma câmara está reservada de 5 a 8 de novembro
- **Quando** outro utilizador tenta reservá-la de 7 a 10 de novembro
- **Então** o sistema recusa a nova reserva.

## Exemplo 2 — Aceitar reservas consecutivas

- **Dado** que uma câmara está reservada de 5 a 8 de novembro
- **Quando** outro utilizador tenta reservá-la de 8 a 10 de novembro
- **Então** o sistema aceita a nova reserva.

## Exemplo 3 — Rejeitar período inválido

- **Dado** que a data de início é 10 de novembro
- **Quando** a data de fim é 8 de novembro
- **Então** o sistema rejeita o período.

## Exemplo 4 — Verificar várias reservas

- **Dado** que existem reservas de 5 a 8 e de 12 a 15 de novembro
- **Quando** é pedida uma nova reserva de 7 a 10 de novembro
- **Então** o sistema identifica a primeira reserva como conflito e recusa o pedido.

## Exemplo 5 — Aceitar pedido sem conflito

- **Dado** que existem reservas de 5 a 8 e de 12 a 15 de novembro
- **Quando** é pedida uma nova reserva de 8 a 12 de novembro
- **Então** o sistema aceita o pedido, porque não há sobreposição.

## Pressupostos

- As datas são objetos `datetime.date`.
- O equipamento é identificado fora destas funções.
- Os exemplos isolam as regras temporais; não representam uma aplicação completa de gestão de empréstimos.
