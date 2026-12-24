#!/usr/bin/env python3
"""Read-only validation of configured pilot issues and canonical Project fields."""
from pathlib import Path
import argparse,json,re,subprocess

def gql(query,variables=None):
    result=json.loads(subprocess.check_output(['gh','api','graphql','--input','-'],input=json.dumps({'query':query,'variables':variables or {}}),text=True,encoding='utf-8'))
    if result.get('errors'): raise RuntimeError(result['errors'])
    return result['data']

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--config',type=Path,default=Path(__file__).resolve().parents[1]/'config/project-fields.json')
    ap.add_argument('--output',type=Path)
    ap.add_argument('--require-complete',action='store_true',help='Also fail when canonical Project issues have not been registered for normalization')
    args=ap.parse_args()
    cfg=json.loads(args.config.read_text(encoding='utf-8'))
    fields='fieldValues(first:50){nodes{... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2FieldCommon{name}}} ... on ProjectV2ItemFieldDateValue{date field{... on ProjectV2FieldCommon{name}}}}}'
    q='''query($id:ID!,$after:String){
      node(id:$id){... on ProjectV2{
        fields(first:50){nodes{... on ProjectV2FieldCommon{name}}}
        items(first:100,after:$after){
          pageInfo{hasNextPage endCursor}
          nodes{id FIELD_VALUES content{... on Issue{
            id number title url body state stateReason issueType{name} repository{nameWithOwner}
            labels(first:50){nodes{name}} assignees(first:10){totalCount}
            parent{number repository{nameWithOwner}} subIssues{totalCount}
          }}}
        }
      }}
    }'''.replace('FIELD_VALUES',fields)
    items={};cursor=None;active_fields=set()
    while True:
        node=gql(q,{'id':cfg['project']['id'],'after':cursor})['node']
        active_fields.update(f['name'] for f in node['fields']['nodes'])
        page=node['items']
        for i in page['nodes']:
            content=i.get('content') or {}
            if content.get('url'):items[content['url']]=i
        if not page['pageInfo']['hasNextPage']:break
        cursor=page['pageInfo']['endCursor']
    errors=[];gaps=[];seen=set();results=[]
    forbidden=active_fields & set(cfg.get('retired_planning_fields',[]))
    if forbidden:errors.append({'url':cfg['project']['url'],'errors':['Retired scoring fields must not be recreated: '+', '.join(sorted(forbidden))]})
    lookup={w['url']:w for w in cfg['items']}
    for w in cfg['items']:
        url=w['url'];e=[];g=[]
        if url not in items:
            errors.append({'url':url,'errors':['Missing canonical Project item']});continue
        item=items[url];issue=item['content']
        vals={v['field']['name']:v.get('name',v.get('date')) for v in item['fieldValues']['nodes'] if 'field' in v}
        for k,v in w['expected_values'].items():
            # Classification is a configured expectation. Workflow is checked against policy,
            # not frozen to the initial Draft/Inbox state on subsequent reviews.
            if k not in ['Document state','Status','Traceability'] and vals.get(k)!=v:e.append(f'{k}: expected {v!r}, got {vals.get(k)!r}')
        task=w['record_class']=='Task'
        label='kind:task' if task else 'kind:document'
        kinds={v['name'] for v in issue['labels']['nodes']} & {'kind:task','kind:document'}
        if kinds!={label}:e.append('Task/Document kind labels are not exclusive/correct')
        native_type=(issue.get('issueType') or {}).get('name')
        if native_type and native_type!=w['record_class']:e.append('Native issue type conflicts with the configured Task/Document class')
        if w.get('native_type_adopted') and native_type!=w['record_class']:e.append('Adopted native issue type is missing or differs')
        body=issue['body'] or ''
        if not re.search(r'^\*\*Stable ID:\*\*\s*'+re.escape(w['stable_id'])+r'\s*$',body,re.M):e.append('Stable ID missing or differs from allocated ID')
        if w['stable_id'] in seen:e.append('Duplicate Stable ID')
        seen.add(w['stable_id'])
        parent=issue['parent']
        if w['parent'] is None:
            if parent is not None:e.append('Repository Vision must be parentless')
            if 'https://github.com/robert-kuropkat/Doers-of-Stuff/wiki/Core-Values' not in body:e.append('Vision lacks canonical Core Value reference')
        elif not parent or parent['number']!=w['parent'] or parent['repository']['nameWithOwner']!='robert-kuropkat/'+w['repo']:e.append('Native parent differs from configured repository ancestry')
        if task:
            if issue['subIssues']['totalCount']:e.append('Task must remain a leaf')
            if vals.get('Document state'):e.append('Task must not have Document state')
            if vals.get('Status') not in ['Inbox','Ready','In progress','Blocked','Review','Done','Cancelled']:e.append('Missing or invalid task Status')
            if vals.get('Traceability') not in ['Unchecked','Valid','Gap','Stale']:e.append('Missing or invalid Traceability')
            if vals.get('Status')=='Done' and (issue['state']!='CLOSED' or issue['stateReason']!='COMPLETED'):e.append('Done Task must be closed as completed')
            if vals.get('Status')=='Cancelled' and (issue['state']!='CLOSED' or issue['stateReason']!='NOT_PLANNED'):e.append('Cancelled Task must be closed as not planned')
            # Walk actual Project-loaded issue ancestors to this repository Vision.
            current=issue;chain=[];visited=set()
            while current:
                if current['url'] in visited:e.append('Parent cycle');break
                visited.add(current['url']);chain.append(current['url'])
                p=current['parent']
                if not p:break
                pu='https://github.com/'+p['repository']['nameWithOwner']+'/issues/'+str(p['number'])
                current=(items.get(pu) or {}).get('content')
                if not current:e.append('Ancestor absent from validation Project');break
            if not any(lookup.get(u,{}).get('document_kind')=='Mission' for u in chain):e.append('Task chain lacks Mission')
            if not chain or lookup.get(chain[-1],{}).get('document_kind')!='Vision':e.append('Task chain does not end at repository Vision')
            for u in chain[1:]:
                av={v['field']['name']:v.get('name') for v in items[u]['fieldValues']['nodes'] if 'field'in v}
                if av.get('Document state')!='Accepted':g.append('Ancestor revision not Accepted: '+u)
            if issue['assignees']['totalCount']!=1:g.append('Exactly one accountable assignee required before Ready')
            if vals.get('Traceability')!='Valid':g.append('Traceability has not been semantically approved')
            named_reviewer=re.search(r'^\*\*(?:Reviewer|Approval / reviewer):\*\*\s*@[-\w]+',body,re.M)
            ready_decision=re.search(r'^\*\*Ready decision:\*\*\s*Approved\b',body,re.M|re.I)
            if not named_reviewer:g.append('Named reviewer is missing from the review record')
            if not ready_decision:g.append('Explicit Ready decision is missing; human review of accepted source revisions is required')
            if vals.get('Status')=='Ready' and g:e.append('Task marked Ready with unresolved review gates')
        else:
            if vals.get('Status'):e.append('Document must leave task Status blank')
            if vals.get('Document state') not in ['Draft','In review','Accepted','Superseded']:e.append('Missing or invalid Document state')
            if vals.get('Traceability'):e.append('Document has task Traceability value')
            if not w['document_kind'] or w['document_kind'] not in body:e.append('Document kind missing in body')
            if issue['assignees']['totalCount']!=1:g.append('Document maintainer not assigned')
            if vals.get('Document state') in ['Draft','In review']:g.append('Document revision not yet accepted')
        results.append({'url':url,'record_class':w['record_class'],'stable_id':w['stable_id'],'values':vals,'configuration_errors':e,'review_gaps':g})
        if e:errors.append({'url':url,'errors':e})
        if g:gaps.append({'url':url,'gaps':g})
    # Explicit ownership contracts guard against a wrong branch being copied into
    # both live data and the general registration manifest. Scope only opted-in repos.
    for relative in cfg.get('hierarchy_contracts',[]):
        contract_path=(args.config.parent/relative).resolve()
        if not contract_path.is_relative_to(args.config.parent.resolve()):raise ValueError('Hierarchy contract escapes config directory')
        contract=json.loads(contract_path.read_text(encoding='utf-8'))
        expected=contract['parents'];repo=contract['repository']
        scoped={str(i['content']['number']):i['content'] for i in items.values() if i['content']['repository']['nameWithOwner']==repo}
        if set(scoped)!=set(expected):errors.append({'url':'https://github.com/'+repo,'errors':['Hierarchy contract coverage differs from Project repository items']})
        for number,issue in scoped.items():
            if number not in expected:continue
            parent=issue.get('parent');wanted=expected[number]
            actual=parent['number'] if parent else None
            if actual!=wanted or (parent and parent['repository']['nameWithOwner']!=repo):errors.append({'url':issue['url'],'errors':['Native parent differs from the explicit hierarchy contract']})
            for header in ('Informed by','Contributes to / informs'):
                if '**'+header+':**' not in issue['body']:errors.append({'url':issue['url'],'errors':['Missing relationship header: '+header]})
    unmapped=[{'url':u,'title':i['content']['title'],'repository':i['content']['repository']['nameWithOwner']} for u,i in items.items() if u not in lookup]
    report={'project':cfg['project']['url'],'project_issue_items':len(items),'checked':len(results),'configuration_errors':errors,'review_gap_items':len(gaps),'unmapped_items':unmapped,'items':results,'limitations':'Read-only structural/field check of registered items; unregistered Project issues are separately reported, not silently counted as normalized. Cannot approve relevance, evidence, reviewer decisions, or source acceptance. No fields/statuses changed.'}
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(f'Checked {len(results)} registered issues of {len(items)} Project issues; {len(errors)} configuration errors; {len(gaps)} registered items with review gates still open; {len(unmapped)} unregistered intake items.')
    for error in errors:print(error['url'],error['errors'])
    return bool(errors or (args.require_complete and unmapped))
if __name__=='__main__':raise SystemExit(main())
