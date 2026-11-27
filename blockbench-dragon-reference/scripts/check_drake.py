"""Validate the Blockbench source and report the immutable reference used for comparison."""
import argparse, base64, hashlib, json, math
from pathlib import Path

def audit(path, reference):
    source = json.loads(path.read_text(encoding='utf8'))
    assert reference.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), 'reference must be a PNG'
    assert source['meta']['model_format'] == 'geckolib_model'
    cubes = {e['uuid']: e for e in source['elements'] if e.get('type') == 'cube'}
    assert len(cubes) == len(source['elements']) and cubes
    bones, claimed = {}, set()
    def visit(node):
        name = node['name']
        assert name not in bones, f'duplicate bone {name}'
        owned = []
        for child in node.get('children', []):
            if isinstance(child, dict):
                owned.extend(visit(child))
            else:
                assert child in cubes and child not in claimed, f'orphan or repeated cube {child}'
                claimed.add(child)
                owned.append(cubes[child])
        bones[name] = owned
        return owned
    for node in source['outliner']: visit(node)
    assert set(cubes) == claimed
    for c in cubes.values():
        assert all(math.isfinite(v) for k in ('from','to','rotation') for v in c[k])
        assert all(b>a for a,b in zip(c['from'],c['to']))
    paws = {}
    for side in ('l','r'):
        for part in ('fore','hind'):
            key=f'{part}_paw_{side}'; items=bones.get(key,[])
            assert items, f'missing paw {key}'
            paws[key] = [round(sum(c['origin'][i] for c in items)/len(items),2) for i in range(3)]
        assert bones.get('wing_'+side), 'missing wing geometry'
        assert abs(paws['fore_paw_'+side][2]-paws['hind_paw_'+side][2])>3, 'fore/hind overlap'
    assert bones.get('jaw'), 'missing articulated jaw'
    assert paws['fore_paw_l'][0]*paws['fore_paw_r'][0] < 0
    assert paws['hind_paw_l'][0]*paws['hind_paw_r'][0] < 0
    assert any(base64.b64decode(t['source'].split(',')[1]).startswith(b'\x89PNG') for t in source['textures'])
    assert {'walk','idle','strike'} <= {a['name'] for a in source['animations']}
    return dict(model=path.name,cubes=len(cubes),bones=len(bones),paws=paws,
                reference=reference.name,reference_sha256=hashlib.sha256(reference.read_bytes()).hexdigest())
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('model',type=Path);p.add_argument('reference',type=Path)
    args=p.parse_args();print(json.dumps(audit(args.model,args.reference),ensure_ascii=False,indent=2))
