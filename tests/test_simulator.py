import random,unittest
from simulator import *
class MechanicsTests(unittest.TestCase):
    def board(self): return [[COLORS[(r+c)%5] for c in range(N)] for r in range(N)]
    def test_no_moves(self): self.assertEqual(legal_moves(self.board()),[])
    def test_group(self):
        b=self.board();b[0][1]='R';self.assertTrue(any({(0,0),(0,1)}<=x.cells for x in legal_moves(b)))
    def test_corner_bomb(self): self.assertEqual(len(blast((0,0),'B')),4)
    def test_rocket(self): self.assertEqual(len(blast((4,4),'H')),9)
    def test_chain(self):
        b=self.board();b[4][4]='H';b[4][7]='V';self.assertEqual(len(expand(b,blast((4,4),'H'))),17)
    def test_combo(self):
        b=self.board();b[4][4]='H';b[4][5]='B';self.assertEqual(len(next(x for x in legal_moves(b) if x.kind=='rocket + bomb').cells),45)
    def test_double_bomb(self):
        b=self.board();b[4][4]=b[4][5]='B';self.assertEqual(len(next(x for x in legal_moves(b) if x.kind=='double bomb').cells),25)
    def test_gravity(self):
        b=self.board();m=Move((8,0),'group',frozenset({(8,0)}));a=apply_move(b,m,random.Random(1));self.assertEqual([a[r][0] for r in range(1,9)],[b[r][0] for r in range(8)]);self.assertEqual(b,self.board())
    def test_goal(self):
        b=self.board();b[0][1]='R';m=legal_moves(b);self.assertEqual(score(b,recommend(b,m)),max(score(b,x) for x in m))
    def test_reproducible(self): self.assertEqual(play(42,'goal'),play(42,'goal'))
    def test_budget(self): self.assertLessEqual(play(42,'random',budget=2)['turns'],2)
if __name__=='__main__': unittest.main()
