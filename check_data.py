import json, os

static = r'D:\AiSpace\影像系统\static-viewer\studies'
original = r'D:\AiSpace\影像系统\local_viewer\public\studies'

# Check series descriptions
for label in ['study1', 'study2', 'study3', 'study4', 'study5']:
    sp = os.path.join(static, label, 'study-data.json')
    op = os.path.join(original, label, 'study-data.json')
    with open(sp, 'r', encoding='utf-8') as f:
        sd = json.load(f)
    with open(op, 'r', encoding='utf-8') as f:
        od = json.load(f)
    
    print(f'{label}: static series count={len(sd["series"])}, orig series count={len(od["series"])}')
    for s in sd['series']:
        desc = s.get('seriesDescription', '')
        num = s.get('seriesNumber', '')
        if not desc:
            print(f'  Ser#{num}: EMPTY description!')
    for s in od['series']:
        desc = s.get('seriesDescription', '')
        num = s.get('seriesNumber', '')
        if not desc:
            print(f'  Orig Ser#{num}: EMPTY description!')
    print()
