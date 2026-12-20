"""Interactive terminal demonstration of board and suggested moves."""
import argparse,random
from simulator import new_board,legal_moves,recommend,score,apply_move

def main():
    p=argparse.ArgumentParser();p.add_argument('--seed',type=int,default=42);args=p.parse_args();rng=random.Random(args.seed);b=new_board(rng);total=0
    for turn in range(15):
        if total>=45: break
        print('\n'.join(' '.join(row) for row in b));moves=legal_moves(b)
        if not moves: print('No legal moves.');break
        m=recommend(b,moves);print(f'Turn {turn+1}/15 | collected {total}/45 | recommended {m.kind}, anchor {m.anchor}, targets {score(b,m)}, tiles {len(m.cells)}')
        if input('Enter to apply recommendation; q to quit: ').strip().lower()=='q': break
        total+=score(b,m);b=apply_move(b,m,rng)
    print(f'Collected {total}/45')
if __name__=='__main__':main()
