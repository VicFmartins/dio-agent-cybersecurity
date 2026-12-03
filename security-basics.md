# Fundamentos de segurança

- Vulnerabilidade: fraqueza em código, configuração ou processo.
- Ameaça: circunstância ou agente capaz de causar dano.
- Risco: combinação contextual de probabilidade e impacto de um evento adverso.
- Confidencialidade: acesso apenas por pessoas autorizadas.
- Integridade: proteção contra alterações indevidas.
- Disponibilidade: acesso ao recurso quando necessário.

## Boas práticas
Privilégio mínimo, atualização de dependências, autenticação forte, segmentação, backups testados, registro de eventos, proteção de segredos e revisão de código. Valide entradas e use parâmetros vinculados para consultas SQL. Senhas devem ser armazenadas com hash apropriado para senhas, nunca em texto puro.

## Referências
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK T1190 (exploração de aplicação pública): https://attack.mitre.org/techniques/T1190/ — associação contextual, não sinônimo de SQL injection.
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
