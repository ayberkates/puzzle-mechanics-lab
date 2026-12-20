"""Independent simplified blast-puzzle model."""
from dataclasses import dataclass
import random
N=9
COLORS='RGUYP'
SPECIAL='HVB'
@dataclass(frozen=True)
class Move:
    anchor: tuple
    kind: str
    cells: frozenset

def neighbors(p):
    r,c=p
    return [(a,b) for a,b in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)) if 0<=a<N and 0<=b<N]

def area(p,radius):
    r,c=p
    return {(a,b) for a in range(max(0,r-radius),min(N,r+radius+1)) for b in range(max(0,c-radius),min(N,c+radius+1))}

def cross(p,width=0):
    r,c=p
    return {(a,b) for a in range(N) for b in range(N) if abs(a-r)<=width or abs(b-c)<=width}

def blast(p,t):
    r,c=p
    if t=='B': return area(p,1)
    if t=='H': return {(r,b) for b in range(N)}
    return {(a,c) for a in range(N)}

def expand(board,cells):
    cells=set(cells); fired=set()
    while True:
        pending=[p for p in cells-fired if board[p[0]][p[1]] in SPECIAL]
        if not pending: return frozenset(cells)
        for p in pending:
            fired.add(p); cells.update(blast(p,board[p[0]][p[1]]))

def legal_moves(board):
    seen=set(); out=[]
    for r in range(N):
        for c in range(N):
            p=(r,c); t=board[r][c]
            if t in SPECIAL:
                out.append(Move(p,t,expand(board,blast(p,t))))
                for q in neighbors(p):
                    u=board[q[0]][q[1]]
                    if q<=p or u not in SPECIAL: continue
                    if t==u=='B': shape=area(p,2); kind='double bomb'
                    elif 'B' in (t,u): shape=cross(p,1); kind='rocket + bomb'
                    else: shape=cross(p); kind='double rocket'
                    out.append(Move(p,kind,expand(board,shape|{q})))
            elif p not in seen:
                group={p}; todo=[p]; seen.add(p)
                while todo:
                    for q in neighbors(todo.pop()):
                        if q not in seen and board[q[0]][q[1]]==t:
                            seen.add(q); group.add(q); todo.append(q)
                if len(group)>=2: out.append(Move(p,'group',frozenset(group)))
    return out

def tile(rng,special_rate):
    return rng.choice(SPECIAL) if rng.random()<special_rate else rng.choice(COLORS)

def new_board(rng,special_rate=.06):
    return [[tile(rng,special_rate) for _ in range(N)] for _ in range(N)]

def score(board,move,target='R'):
    return sum(board[r][c]==target for r,c in move.cells)

def apply_move(board,move,rng,special_rate=.06):
    result=[row[:] for row in board]
    for c in range(N):
        keep=[board[r][c] for r in range(N) if (r,c) not in move.cells]
        col=[tile(rng,special_rate) for _ in range(N-len(keep))]+keep
        for r,t in enumerate(col): result[r][c]=t
    return result

def recommend(board,moves,target='R',policy='goal'):
    if policy=='clear': return max(moves,key=lambda m:(len(m.cells),score(board,m,target)))
    return max(moves,key=lambda m:(score(board,m,target),len(m.cells)))

def play(seed,policy,budget=15,goal=45,special_rate=.06,target='R'):
    rng=random.Random(seed); decision_rng=random.Random(seed+10000000)
    board=new_board(rng,special_rate); collected=cleared=turns=combos=0
    for _ in range(budget):
        if collected>=goal: break
        moves=legal_moves(board)
        if not moves: break
        move=decision_rng.choice(moves) if policy=='random' else recommend(board,moves,target,policy)
        collected+=score(board,move,target); cleared+=len(move.cells); turns+=1
        combos+=int(move.kind in ('double bomb','rocket + bomb','double rocket'))
        board=apply_move(board,move,rng,special_rate)
    return dict(seed=seed,policy=policy,budget=budget,goal=goal,special_rate=special_rate,won=int(collected>=goal),turns=turns,collected=collected,cleared=cleared,combos=combos)
