"""Regenerate the plain-text URL directory in Annex D from report sources.

Run from any directory: python scripts/build_link_annex.py
The generated directory is excluded from the scan to keep the result repeatable.
"""
from collections import OrderedDict
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ANNEX = ROOT / 'report/80-annexes/81-annexes.md'
MARKER = '<!-- BEGIN GENERATED URL DIRECTORY -->'
END = '<!-- END GENERATED URL DIRECTORY -->'
URL = re.compile(r'https?://[^\s<>"{}\[\]`)*]+')


def scan():
    files = re.findall(r'^\s*-\s+(report/.*\.md)\s*$',
                       (ROOT / 'config/defaults.yaml').read_text(encoding='utf-8'), re.M)
    entries = OrderedDict()
    for filename in files:
        text = (ROOT / filename).read_text(encoding='utf-8').split(MARKER)[0]
        heading = filename
        headings = {}
        for line in text.splitlines():
            title = re.match(r'^(#{1,6})\s+(.+)', line)
            if title:
                level = len(title[1])
                headings = {key: value for key, value in headings.items() if key < level}
                headings[level] = title[2]
                numbered = [value for value in headings.values() if re.match(r'^(\d+\.|Anexo )', value)]
                heading = title[2]
                if numbered and numbered[-1] != heading:
                    heading = numbered[-1] + ' — ' + heading
            for match in URL.finditer(line):
                url = match[0].rstrip(').,;').replace(r'\&', '&').replace(r'\%', '%')
                if url not in entries:
                    label = None
                    for link in re.finditer(r'!?\[([^\]]+)\]\(([^)]+)\)', line):
                        if link[2] == url and not link[1].startswith(('http:', 'https:')):
                            label = link[1].replace('`', '').replace('*', '')
                            break
                    entries[url] = dict(url=url, label=label, references=[])
                ref = dict(file=filename, section=heading)
                if ref not in entries[url]['references']:
                    entries[url]['references'].append(ref)
    return list(entries.values())


def group(url):
    host = urlsplit(url).hostname or ''
    if host in ('localhost', '127.0.0.1'):
        return 'Entornos locales de referencia'
    if any(host.endswith(suffix) for suffix in ('sharepoint.com', 'onedrive.live.com', '1drv.ms', 'youtu.be', 'youtube.com')):
        return 'Videos, entrevistas y grabaciones'
    if '/user-attachments/' in url:
        return 'Recursos visuales externos'
    if host in ('github.com', 'api.github.com'):
        return 'Repositorios, revisiones, commits y Pull Requests'
    if host.endswith('onrender.com') or host == 'codebrokers-vitalink.github.io':
        return 'Productos desplegados y documentación de la API'
    if any(part in host for part in ('trello', 'figma', 'miro', 'uxpressia', 'lucidchart', 'structurizr')):
        return 'Tableros y herramientas de diseño'
    return 'Documentación, bibliografía y páginas de referencia'


def render(entries):
    order = ['Productos desplegados y documentación de la API', 'Videos, entrevistas y grabaciones',
             'Repositorios, revisiones, commits y Pull Requests', 'Tableros y herramientas de diseño',
             'Documentación, bibliografía y páginas de referencia', 'Recursos visuales externos',
             'Entornos locales de referencia']
    parts = [MARKER, '', r'\newpage', '', '## Anexo D. Directorio de URL completas para copiar y pegar', '',
             f'Este directorio reúne las **{len(entries)} URL distintas** citadas en las fuentes del informe, '
             'incluidos los anexos A a C. Cada dirección se presenta completa y como texto visible, '
             'sin depender del destino de un hipervínculo. Las URL repetidas se reúnen en una sola entrada con sus referencias.', '',
             'Para abrir un recurso, copiar la dirección completa y pegarla en la barra del navegador. '
             'Si ocupa varias líneas, seleccionar todas y eliminar los saltos de línea que agregue el visor. '
             'Conservar los caracteres %, &, ?, =, guiones y guiones bajos tal como aparecen; no añadir espacios.', '',
             'Las direcciones conservan los permisos de sus servicios: un enlace de SharePoint o OneDrive puede '
             'requerir inicio de sesión. Este directorio permite recuperar las URL; no modifica permisos ni '
             'declara comprobados todos los destinos. Los enlaces aún no proporcionados, como la exposición final '
             'indicada en el Anexo B, no se sustituyen por direcciones inventadas.', '']
    number = 0
    for category in order:
        selected = [entry for entry in entries if group(entry['url']) == category]
        if not selected:
            continue
        parts.extend(['### ' + category, ''])
        if category == 'Entornos locales de referencia':
            parts.extend(['Estas URL son ejemplos para ejecutar servicios en el equipo local; no son despliegues públicos.', ''])
        for entry in selected:
            number += 1
            entry['id'] = f'URL-D{number:03d}'
            entry['category'] = category
            label = entry['label'] or entry['references'][0]['section']
            refs = list(dict.fromkeys(ref['section'] for ref in entry['references']))
            parts.extend(['::: {.url-entry}', '', f"**{entry['id']} · {label}**", '',
                          '**Referencias en el informe:** ' + '; '.join(refs) + '.', '',
                          '```{.copyable-url}', entry['url'], '```', '', ':::', ''])
    parts.extend([END, ''])
    return '\n'.join(parts)


if __name__ == '__main__':
    entries = scan()
    source = ANNEX.read_text(encoding='utf-8')
    original = source.split(MARKER)[0].rstrip()
    ANNEX.write_text(original + '\n\n' + render(entries), encoding='utf-8')
    target = ROOT / 'docs/link-directory.json'
    target.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Annex D regenerated: {len(entries)} unique URLs.')
