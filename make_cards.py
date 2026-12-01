"""Generate printable pair-card reference tables, independent of secret."""
from pathlib import Path
from strategy import cards

def render(n):
    lines=[f'# Pair cards: {n} positions', '',
           'A = first color in pair, B = second, . = any other color.',
           'Copy just the group matching the opening feedback (exact, total).',
           'Each card represents one possible placement of this pair only.','']
    for total in range(n+1):
        for exact in range(total+1):
            deck=cards(n,exact,total)
            if not deck: continue
            lines += [f'## Exact {exact}, total {total} ({len(deck)} cards)','',
                      '| Card | A count | B count | Pair count |',
                      '|---|---:|---:|---:|']
            for p in deck:
                lines.append(f"| `{''.join('AB.'[x] for x in p)}` | {p.count(0)} | {p.count(1)} | {n-p.count(2)} |")
            lines.append('')
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    for n in (4,5): Path(f'docs/cards-{n}.md').write_text(render(n))
