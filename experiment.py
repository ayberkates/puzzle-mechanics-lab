"""Seeded Monte Carlo comparison of three policies."""
import argparse,csv,json,math,statistics
from pathlib import Path
from simulator import play
POLICIES=('random','clear','goal')
def run(n=500,budgets=(10,15,20),goal=45,special_rate=.06):
    rows=[]; summaries=[]
    for budget in budgets:
        block={p:[play(seed,p,budget,goal,special_rate) for seed in range(n)] for p in POLICIES}
        for p,group in block.items():
            rows.extend(group)
            wins=sum(r['won'] for r in group); phat=wins/n; z=1.96
            den=1+z*z/n; center=(phat+z*z/(2*n))/den; half=z*math.sqrt(phat*(1-phat)/n+z*z/(4*n*n))/den
            diffs=[a['won']-b['won'] for a,b in zip(group,block['random'])]
            lift=statistics.mean(diffs); se=statistics.stdev(diffs)/math.sqrt(n)
            summaries.append(dict(budget=budget,policy=p,n=n,win_rate=phat,ci_low=max(0,center-half),ci_high=min(1,center+half),lift_vs_random=lift,lift_ci_low=max(-1,lift-z*se),lift_ci_high=min(1,lift+z*se),targets_per_move=sum(r['collected'] for r in group)/max(1,sum(r['turns'] for r in group)),tiles_per_move=sum(r['cleared'] for r in group)/max(1,sum(r['turns'] for r in group)),mean_moves=statistics.mean(r['turns'] for r in group),combo_rate=sum(r['combos'] for r in group)/max(1,sum(r['turns'] for r in group))))
    return rows,summaries

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=500);ap.add_argument('--goal',type=int,default=45);ap.add_argument('--special-rate',type=float,default=.06);ap.add_argument('--output',default='results');args=ap.parse_args()
    if args.n<2 or args.goal<1 or not 0<=args.special_rate<=1: ap.error('n >= 2, goal >= 1, special rate in [0,1]')
    rows,summary=run(args.n,goal=args.goal,special_rate=args.special_rate);out=Path(args.output);out.mkdir(exist_ok=True,parents=True)
    for name,data in [('episodes',rows),('summary',summary)]:
        with (out/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    for s in summary: print(f"{s['budget']:2} moves | {s['policy']:6} | win {s['win_rate']:.1%} | targets/move {s['targets_per_move']:.2f}")
if __name__=='__main__': main()
