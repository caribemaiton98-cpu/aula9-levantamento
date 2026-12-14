# Como registar o TDD no Git

Este ZIP contém a versão final funcional. O histórico Git existente no teu computador tem um único commit inicial, por isso não é correto afirmar que os ciclos RED/GREEN já ficaram registados.

Para demonstrar TDD de forma autêntica, usa esta sequência numa alteração futura ou repete o desenvolvimento a partir de uma cópia limpa da versão anterior:

1. Escreve um teste para uma regra ainda não implementada.
2. Executa `python -m pytest -v` e confirma a falha esperada.
3. Regista o teste com `git add tests` e `git commit -m "red: ..."` (se a docente exigir commits RED).
4. Implementa apenas o necessário.
5. Executa os testes até passarem.
6. Regista a implementação com `git add src tests` e `git commit -m "green: ..."`.
7. Se refatorares, volta a executar os testes e regista `git commit -m "refactor: ..."`.

Para este exercício, as duas funcionalidades adicionais são:
- `encontrar_conflitos`: identifica todas as reservas que colidem com o período pedido.
- `pode_reservar_varias`: aceita apenas quando não existe qualquer conflito.

Não cries commits com datas falsas nem alteres o histórico para dar a impressão de que os testes falharam antes se isso não aconteceu.
