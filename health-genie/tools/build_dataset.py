"""Write the reference SVGs and the LoRA seed dataset (SVG + caption) for Health Genie.

Run:  python3 build_dataset.py      (then: node render_png.js to turn SVGs into PNGs)
"""
import os
from characters import build_svg, caption

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
CHARS = ['sprout', 'mochi', 'gen']
EXPRS = ['calm', 'happy', 'sleepy', 'cheer', 'caring']

# 1) clean reference sheet images: one per character and expression, oat background
ref_dir = os.path.join(OUT, 'references', 'svg')
os.makedirs(ref_dir, exist_ok=True)
for ch in CHARS:
    for ex in EXPRS:
        with open(os.path.join(ref_dir, f'{ch}_{ex}.svg'), 'w') as f:
            f.write(build_svg(ch, ex))

# 2) LoRA seed dataset: two framings per image so the model learns the look, not one layout
VARIANTS = [
    ('a', None, 'warm oat', 0.70, 0.00),
    ('b', 'tint', None, 0.52, 0.05),
]
# second framing sits on each character's own pale tint (a white cloud vanishes on white)
TINTS = {'sprout': ('#E9F0E2', 'pale sage green'), 'mochi': ('#F3E6D8', 'pale peach'), 'gen': ('#E6EBF8', 'pale lavender')}
ds_dir = os.path.join(OUT, 'lora-dataset', 'svg')
cap_dir = os.path.join(OUT, 'lora-dataset', 'images')
os.makedirs(ds_dir, exist_ok=True)
os.makedirs(cap_dir, exist_ok=True)
n = 0
for ch in CHARS:
    for ex in EXPRS:
        for tag, bg, bg_name, fill, dy in VARIANTS:
            if bg is None:
                bg = '#F6F3EC'
            elif bg == 'tint':
                bg, bg_name = TINTS[ch]
            name = f'{ch}_{ex}_{tag}'
            with open(os.path.join(ds_dir, name + '.svg'), 'w') as f:
                f.write(build_svg(ch, ex, bg=bg, fill=fill, dy=dy))
            with open(os.path.join(cap_dir, name + '.txt'), 'w') as f:
                f.write(caption(ch, ex, bg_name) + '\n')
            n += 1
print(f'references: {len(CHARS) * len(EXPRS)}  dataset: {n}')
