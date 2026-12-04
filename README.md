# DIO Agent — mentor de cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para aprender análise defensiva de vulnerabilidades. O agente pergunta o contexto antes de agir, avalia impacto e probabilidade e orienta correção e validação. A especialização acontece por arquivos Markdown, sem treinamento de modelo.

Escolhi AppSec para conectar conceitos de segurança a uma falha observável em código. A melhoria é uma **matriz de risco 3 × 3**, com justificativas e formato consistente para comparar análises. É uma ferramenta didática, não uma pontuação CVSS.

## O que foi acrescentado

| Arquivo | Finalidade |
| --- | --- |
| [Skill](skills/vulnerability-analysis/SKILL.md) | Roteiro defensivo e matriz de risco |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Uso e comportamento esperado |
| [Conhecimento](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| [Persona](agent/persona.md) | Postura de mentor de cibersegurança |
| [AGENTS.md](AGENTS.md) | Registro da skill e do conhecimento |
| [Versão vulnerável](labs/vulnerable_app.py) | Concatenação SQL intencional para estudo |
| [Versão corrigida](labs/app.py) | Consulta parametrizada e verificação de senha |
| [Testes](tests/test_security_lab.py) | Comparação e regressão em SQLite em memória |
| [Validação](docs/security-validation.md) | Análise técnica e roteiro de evidências no Hermes |
| [Resultados locais](docs/local-test-results.txt) | Saída real dos testes automatizados |

As skills e a base de conhecimento originais foram preservadas. Base utilizada: commit `5f5e11d95583d0eabcd883b214ef0e51bfb8889c` do DIO Agent. A documentação original está em [docs/base-project.md](docs/base-project.md).

## Executar no Hermes

1. Instale e configure o harness conforme a [documentação oficial do Hermes](https://hermes-agent.nousresearch.com/docs/). No Windows, há instalador Desktop e instalação nativa; siga as instruções oficiais para a opção escolhida.
2. Clone este repositório:

```bash
git clone https://github.com/VicFmartins/dio-agent-cybersecurity.git
cd dio-agent-cybersecurity
hermes
```

Execute `hermes` **na raiz do projeto**, onde está o `AGENTS.md`. Configure o provedor e o modelo pelo próprio harness; não coloque credenciais no repositório. Se o harness não carregar o contexto automaticamente, peça que leia `AGENTS.md`, `agent/persona.md` e a skill antes de iniciar.

Comece com:

> Quero estudar SQL Injection no meu laboratório local, sem acessar redes. Leia a skill vulnerability-analysis e analise labs/vulnerable_app.py. Explique a causa, o impacto e uma possível relação contextual com MITRE ATT&CK. Depois compare com labs/app.py e proponha como validar a correção.

Para conferir as perguntas de contexto, inicie outra sessão:

> Tenho um servidor Ubuntu de laboratório exposto à internet. Pode me ajudar a avaliar a segurança?

O mentor deve esclarecer autorização, escopo e exposição antes de recomendar comandos. Veja os critérios em [docs/security-validation.md](docs/security-validation.md).

## Executar os testes

Requisito: Python 3.10 ou superior. O laboratório usa somente a biblioteca padrão, sem instalar pacotes, abrir portas ou acessar serviços reais.

```bash
python -m unittest discover -s tests -v
```

A versão vulnerável demonstra alteração indevida na seleção do usuário. Como a senha é verificada separadamente, o exemplo **não demonstra bypass completo de autenticação**. A versão corrigida trata o mesmo conteúdo como dado literal. Os dados e a senha são exclusivamente fictícios.

## Evidências e limites

Os testes locais foram executados; a saída está em `docs/local-test-results.txt`. A execução no Hermes e as capturas da conversa ainda precisam ser feitas. O roteiro distingue esses itens de testes automatizados. Não há prints ou transcrições simulados.

Este é um laboratório educacional. Parametrização mitiga a SQL Injection demonstrada; não torna este login apropriado para produção. Sessões, limitação de tentativas, recuperação de conta e proteção contra diferenças de tempo estão fora do escopo.

## Créditos

Projeto desenvolvido por [VicFmartins](https://github.com/VicFmartins) como especialização educacional sobre a base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), para o desafio da DIO.
