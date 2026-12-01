"""Evaluate the fixed 12-pair benchmark using reviewed rule mappings."""
import argparse
import csv
import json
import re
from pathlib import Path

BANDIT = dict(zip([1,2,3,4,5,6,7,8,9,11], ['B608','B602','B106','B324','B301','B311','B501','B506','B307','B306']))
SEMGREP = {2:'subprocess-shell-true',5:'avoid-pickle',7:'disabled-cert-validation',8:'avoid-pyyaml-load',9:'eval-detected'}

def sample(path):
    match = re.search(r'(?:^|/)TC(\d+)[^/]*/(secure|vulnerable)\.py$', path.replace('\\','/'))
    if not match:
        raise ValueError(f'Unexpected sample path: {path}')
    return int(match[1]), match[2]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bandit', default='results/bandit.json')
    p.add_argument('--semgrep', default='results/semgrep.json')
    p.add_argument('--ground-truth', default='ground_truth.csv')
    p.add_argument('--output', default='results/summary.csv')
    a = p.parse_args()
    b, s = [json.loads(Path(x).read_text(encoding='utf-8-sig')) for x in (a.bandit,a.semgrep)]
    with open(a.ground_truth, newline='', encoding='utf-8-sig') as f:
        truth = {int(r['test_case'][2:]):r for r in csv.DictReader(f, skipinitialspace=True)}
    if set(truth) != set(range(1,13)):
        raise ValueError('Expected TC01 through TC12 in ground truth')
    expected = {(i,v) for i in truth for v in ('secure','vulnerable')}
    scans = {'Bandit': {sample(x) for x in b['metrics'] if x != '_totals'}, 'Semgrep': {sample(x) for x in s['paths']['scanned']}}
    if b['errors'] or s['errors'] or any(x != expected for x in scans.values()):
        raise ValueError('Scan errors or incomplete benchmark coverage; inspect raw output')
    findings = {'Bandit':{}, 'Semgrep':{}}
    for tool, data, pathkey, rulekey in [('Bandit',b,'filename','test_id'),('Semgrep',s,'path','check_id')]:
        for r in data['results']:
            findings[tool].setdefault(sample(r[pathkey]), []).append(r[rulekey])
    rows = []
    for tool in findings:
        for i, variant in sorted(expected):
            rules = findings[tool].get((i,variant), [])
            target = (BANDIT if tool=='Bandit' else SEMGREP).get(i)
            matched = bool(target and any(r==target or (tool=='Semgrep' and r.split('.')[-1]==target) for r in rules))
            # Reviewed precautionary alerts associated with TC02, not confirmed shell injection.
            broad = matched or (tool=='Bandit' and i==2 and bool(set(rules)&{'B404','B603','B607'}))
            for policy, flagged in [('category_warning',broad),('specific_mechanism',matched)]:
                positive = variant=='vulnerable'
                outcome = ('TP' if flagged else 'FN') if positive else ('FP' if flagged else 'TN')
                rows.append(dict(tool=tool,policy=policy,test_case=f'TC{i:02}',vulnerability=truth[i]['vulnerability'],cwe=truth[i]['cwe'],variant=variant,expected_vulnerable=int(positive),flagged=int(flagged),outcome=outcome,rule_ids=';'.join(rules)))
    out=Path(a.output); out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    def ratio(n,d): return n/d if d else 0
    for tool in findings:
        for policy in ('category_warning','specific_mechanism'):
            subset=[r['outcome'] for r in rows if r['tool']==tool and r['policy']==policy]
            tp,tn,fp,fn=[subset.count(x) for x in ('TP','TN','FP','FN')]
            print(f'{tool} / {policy}: TP={tp} TN={tn} FP={fp} FN={fn}')
            print('  Precision={:.2%} Recall={:.2%} F1={:.2%} Accuracy={:.2%} FPR={:.2%}'.format(ratio(tp,tp+fp),ratio(tp,tp+fn),ratio(2*tp,2*tp+fp+fn),ratio(tp+tn,len(subset)),ratio(fp,fp+tn)))
    print(f'Wrote {out}')

if __name__=='__main__': main()
