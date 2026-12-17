# Cybersecurity Executive Simulator

## Quanto custa reduzir o orçamento de prevenção?

A liderança quer entender o efeito de reduzir o teto de investimento. O modelo enumera todas as combinações de controles sobre três eventos fictícios. Os valores estão em dólares por ano.

### Como executar

1. Use **Code → Download ZIP** no GitHub e extraia a pasta. Também é possível clonar o repositório.
2. Abra o terminal na pasta que contém `run.py`. Confira a versão com `python --version`. Use Python 3.11 ou superior. Se necessário, substitua `python` por `py -3` no Windows ou `python3` no Linux e no macOS.
3. Execute os comandos abaixo em ordem. A demonstração principal usa só a biblioteca padrão e dados fictícios.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

A primeira verificação deve exibir `Verified`. O reteste imprime a comparação e cria [o relatório local](#como-ler-o-resultado). A suíte termina com `OK`. Encontrar uma decisão de bloqueio no exemplo é compatível com um teste bem-sucedido.

### Como ler o resultado

Abra `local/retest/index.html` no navegador. Compare a tabela inicial e a lista de mudanças. Nos cartões abaixo, filtre por decisão e abra os detalhes para ver evidência, responsável e ação. O arquivo `local/retest/comparison.json` permite conferir os dados usados no relatório.

O orçamento cai de US$ 90 mil para US$ 65 mil. A opção selecionada passa a custar US$ 50 mil. A despesa com controles diminui US$ 40 mil, mas o custo anual total esperado sobe de US$ 179 mil para US$ 191,8 mil. A chance simulada de ultrapassar US$ 300 mil de perda passa de 15,67% para 29,73%.

| Resultado | Como interpretar |
|---|---|
| HOLD | Interromper ou escalar a decisão indicada. |
| REVIEW | Pedir evidência ou uma avaliação humana. |
| CLEAR | O item atendeu ao critério específico na simulação. |
| Missing on retest | O item anterior sumiu. Conferir escopo e coleta antes de concluir. |
| Details changed | A classificação permaneceu igual, mas algum detalhe mudou. |

### Como testar outra hipótese

Compare a [entrada inicial](examples/input.json) e o [reteste](examples/retest.json). Depois dos comandos acima, faça uma cópia do segundo arquivo.

```sh
python -c "from shutil import copyfile; copyfile('examples/retest.json', 'local/variante.json')"
```

Mantenha o orçamento de 65000 e inclua `"objective": "tail"` no nível principal do JSON. A combinação de exercícios de recuperação e verificações de qualidade passa ao primeiro lugar. Confira a probabilidade de 23,74% e o total de US$ 196.600.

```sh
python retest.py --before examples/retest.json --after local/variante.json --out local/variante
```

Confira `local/variante/index.html`. Para voltar à demonstração, rode `python retest.py`. Use uma pasta diferente a cada comparação que queira preservar. O comando de cópia substitui uma variante anterior de mesmo nome.

### Como usar a evidência

Leve ao comitê o custo dos controles, a origem das probabilidades, a incerteza e a dependência entre eventos. O modelo supõe independência e uma ocorrência anual por cenário. Valide as premissas e descarte a estimativa se elas não forem defensáveis.

Registre a revisão do código, o escopo, os dois hashes de entrada, a decisão, a justificativa, o responsável e a data do próximo teste. O hash identifica os arquivos usados. A origem e a autorização precisam de confirmação separada.

### Diagnóstico rápido

- Se faltar um arquivo, confira a pasta atual e os caminhos passados na linha de comando.
- Se `--check` falhar, compare as entradas e o código com uma cópia limpa da mesma revisão antes de alterar qualquer referência.
- Se o comando retornar 2, confira a mensagem e a estrutura do JSON. Use UTF-8, chaves únicas e até 16 MiB por entrada. Desconsidere relatórios de uma execução anterior.
- Para estudar um cenário isolado, rode `python run.py` e abra `local/index.html`. A opção `--require-clear` devolve 1 quando pelo menos uma decisão exige análise ou bloqueio. Essa regra inclui todas as alternativas do exemplo.

Os arquivos gerados podem conter informações do cenário. Trabalhe com dados fictícios ou devidamente autorizados e minimizados. Mantenha entradas e saídas privadas fora do controle de versão.
