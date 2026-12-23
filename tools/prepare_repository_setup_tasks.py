#!/usr/bin/env python3
"""Prepare bounded Task proposals from the private wiki backlog without GitHub calls."""
import argparse,hashlib,json,re,sys
from pathlib import Path

def build(wiki):
    path=wiki/'Repository-Setup-Backlog.md'
    data=path.read_bytes();text=data.decode('utf-8-sig')
    matches=list(re.finditer(r'^## Task (\d+) (.+)$',text,re.MULTILINE))
    if len(matches)!=9 or [int(m.group(1)) for m in matches]!=list(range(9)):
        raise ValueError('Expected exactly one Task section for each draft 0 through 8')
    expected={};records=[]
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else text.find('\n## References',m.end())
        if end<0:end=len(text)
        body=text[m.end():end].strip()
        for section in ['### Outcome and scope','### Parent contribution and ancestry','### Acceptance and evidence','### Current preparation and next step']:
            if section not in body:raise ValueError(f'Task {m.group(1)} is missing {section}')
        key=f'REPO-{int(m.group(1)):02d}'
        prefix=f'''<!-- Generated from the wiki backlog for initial issue seeding. Edit that source and regenerate. -->
# {m.group(2)}

**Record class:** Task  
**Stable ID:** Pending allocation; `{key}` is a local draft key only  
**True parent / Mission / repository Vision:** Pending actual issue URLs and accepted revisions  
**Core Value reference:** https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Core-Values  
**Source:** https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Repository-Setup-Backlog  
**Source SHA256:** `{hashlib.sha256(data).hexdigest()}`

This proposal is not Ready. Establish its native parent and reviewed Mission-to-Vision chain, then record the actual assignee/reviewer and acceptance decision. Generation does not create an issue or establish a parent.

'''
        filename='TASK-'+key+'.md';content=(prefix+body+'\n').encode('utf-8');expected[filename]=content
        records.append({'draft_key':key,'title':m.group(2),'body_file':filename,'body_sha256':hashlib.sha256(content).hexdigest(),'parent_issue_url':None,'mission_issue_url':None,'vision_issue_url':None,'ready':False})
    expected['manifest.json']=(json.dumps({'schema_version':1,'source':path.name,'source_sha256':hashlib.sha256(data).hexdigest(),'records':records},indent=2)+'\n').encode()
    return expected

def main():
    repo=Path(__file__).resolve().parents[1]
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wiki',type=Path,default=repo.parent/'Doers-of-Stuff.wiki')
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args();output=repo/'.local-output/repository-setup-tasks'
    try:
        expected=build(args.wiki.resolve())
        if not output.resolve().is_relative_to((repo/'.local-output').resolve()):raise ValueError('Output path escapes local output')
        if args.check:
            stale=[n for n,c in expected.items() if not (output/n).is_file() or (output/n).read_bytes()!=c]
            extras=[p.name for p in output.glob('*.md') if p.name not in expected]
            if stale or extras:raise ValueError('Task drafts need regeneration/review: '+', '.join(stale+extras))
            print('Checked 9 current Task proposals and source manifest; no writes or GitHub calls.')
        else:
            output.mkdir(parents=True,exist_ok=True)
            for n,c in expected.items():(output/n).write_bytes(c)
            print(f'Prepared 9 local Task proposals in {output}; all require actual parents and Ready review.')
        return 0
    except (OSError,ValueError) as exc:
        print(f'Error: {exc}',file=sys.stderr);return 1

if __name__=='__main__':raise SystemExit(main())
