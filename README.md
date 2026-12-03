# DIO-Agent-especializa-o-em-cibersegurança

Extensão educacional do DIO Agent, voltada à análise defensiva de vulnerabilidades. Nenhum modelo é treinado: a especialização utiliza arquivos Markdown.
Arquivos e melhoria
- skills/vulnerability-analysis/SKILL.md e README.md: roteiro e documentação da skill.
- agent/knowledge/security-basics.md: conceitos de segurança.
- agent/persona.md e AGENTS.md: ampliados pelo integrador para preservar o conteúdo original.
- labs/app.py: laboratório local com consulta parametrizada e senhas fictícias.
- tests/test_security_lab.py: regressão automatizada.
- docs/security-validation.md: roteiro de evidências.
A melhoria escolhida é uma matriz de risco 3 × 3, didática e distinta de CVSS, com justificativa obrigatória e classificação indeterminada quando faltam evidências.
Executar
Instale o Hermes pela documentação oficial. Abra a pasta do clone que contém AGENTS.md no VS Code. No terminal dessa pasta, execute hermes. Peça uma revisão de segurança de labs/app.py ou apresente um cenário autorizado. Rode também python -m unittest discover -s tests -v.
Estado da validação
O código corrigido tem testes locais automatizados. A execução no Hermes, a comparação prática com a versão vulnerável e as capturas de tela ainda estão pendentes. Não representa uma auditoria completa ou autenticação de produção.
