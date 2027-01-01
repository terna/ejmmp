"""Read the independent map source without rewriting it."""
import json, yaml
from pathlib import Path

def build_maps(cards):
    base = Path(__file__).resolve().parent
    records = yaml.safe_load((base/'modelEU27_maps.yaml').read_text(encoding='utf8'))
    nodes = {a['id']: a for a in records if 'id' in a}
    maps = {a['map'] for a in records if 'map' in a}
    if not maps or len(nodes) != sum('id' in a for a in records):
        raise ValueError('Missing map or duplicate node')
    for a in records:
        if 'id' in a:
            if a['page'] not in maps or a['card'] not in cards or (a['jump'] and a['jump'] not in maps):
                raise ValueError(a)
        elif 'src' in a:
            if nodes[a['src']]['page'] != nodes[a['dst']]['page']:
                raise ValueError(a)
    data = json.dumps(records,ensure_ascii=False).replace('<',r'\u003c')
    return (base/'explore.html').read_text(encoding='utf8').replace('/*MAPS*/',data)
