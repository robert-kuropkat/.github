#!/usr/bin/env python3
"""Synchronize marked Mermaid diagrams in studio/demo wikis from one source."""
import argparse
from pathlib import Path
import re

def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--demo-wiki',type=Path,default=root.parent/'boogie-woogie-woof-demo.wiki')
    p.add_argument('--studio-wiki',type=Path,default=root.parent/'Doers-of-Stuff.wiki')
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    source=(root/'docs/document-hierarchy.mmd').read_text(encoding='utf-8').rstrip()
    block='<!-- studio-hierarchy:start -->\n```mermaid\n'+source+'\n```\n<!-- studio-hierarchy:end -->'
    pattern=r'<!-- studio-hierarchy:start -->.*?<!-- studio-hierarchy:end -->'
    paths=[args.demo_wiki/'Home.md',args.demo_wiki/'Document-Diagram.md',args.studio_wiki/'Studio-Hierarchy-and-Traceability.md']
    stale=[]
    for path in paths:
        text=path.read_text(encoding='utf-8')
        if len(re.findall(pattern,text,re.S))!=1:raise ValueError(f'{path}: expected one managed diagram block')
        updated=re.sub(pattern,lambda m:block,text,flags=re.S)
        if updated!=text:
            stale.append(str(path))
            if not args.check:path.write_text(updated,encoding='utf-8',newline='\n')
    if stale and args.check:
        print('Out-of-date diagrams: '+'; '.join(stale));return 1
    print(f'{"Checked" if args.check else "Synchronized"} {len(paths)} diagrams from docs/document-hierarchy.mmd.');return 0
if __name__=='__main__':raise SystemExit(main())
