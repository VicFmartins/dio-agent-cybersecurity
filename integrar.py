"""Integra os arquivos ao clone original sem substituir a documentação existente."""
from pathlib import Path
import shutil
import sys

src = Path(__file__).resolve().parent
if len(sys.argv) != 2:
    raise SystemExit('Uso: python integrar.py CAMINHO_DO_CLONE')
dst = Path(sys.argv[1]).resolve()
for name in ['README.md', 'AGENTS.md', 'agent/persona.md']:
    if not (dst / name).is_file(): raise SystemExit(f'Arquivo base ausente: {name}')
changes = {
 'AGENTS.md': ('| Análise de vulnerabilidades | quer analisar uma falha de segurança em ambiente autorizado | `skills/vulnerability-analysis/SKILL.md` |', 'Se nenhuma skill se aplicar'),
 'README.md': ('| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia riscos e orienta correções defensivas | “Analise meu laboratório de segurança.” |', 'A pesquisa na web usa'),
}
for name, (row, marker) in changes.items():
    path = dst / name
    content = path.read_text(encoding='utf-8')
    if row not in content:
        if marker not in content: raise SystemExit(f'Layout diferente em {name}; revise manualmente')
        content = content.replace(marker, row + '\n\n' + marker, 1)
        # Remove a linha em branco entre a tabela existente e a linha nova.
        content = content.replace('\n\n' + row, '\n' + row, 1)
    if name == 'AGENTS.md':
        entry = '- `agent/knowledge/security-basics.md`: fundamentos de segurança e análise de risco.'
        if entry not in content:
            content = content.replace('Leia o arquivo relevante', entry + '\n\nLeia o arquivo relevante', 1)
    else:
        section = '\n## Especialização em cibersegurança\n\n' + (src / 'README.md').read_text(encoding='utf-8').split('\n', 1)[1]
        if '## Especialização em cibersegurança' not in content: content += section
    path.write_text(content, encoding='utf-8')
path = dst / 'agent/persona.md'
content = path.read_text(encoding='utf-8')
if '## Mentoria em cibersegurança' not in content:
    content += '\n## Mentoria em cibersegurança\n\nAtue como mentor defensivo: confirme contexto e autorização antes de sugerir comandos, diferencie evidências de hipóteses e explique risco, correção e validação sem inventar resultados.\n'
path.write_text(content, encoding='utf-8')
for folder in ['skills', 'agent', 'labs', 'tests', 'docs']:
    for p in (src / folder).rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            target = dst / p.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists() and target.read_bytes() != p.read_bytes(): raise SystemExit(f'Conflito: {target}')
            shutil.copy2(p, target)
print('Integração concluída. Revise git diff e execute os testes.')
