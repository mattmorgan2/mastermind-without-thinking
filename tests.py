import unittest
from strategy import solve, score, cards
from verify import oracle
from itertools import product

class StrategyTests(unittest.TestCase):
    def test_duplicate_feedback(self):
        self.assertEqual(score((0,1,1,0,2),(1,1,1,2,2)),(3,0))
        self.assertEqual(score((0,0,0,0,0),(0,0,1,1,1)),(2,0))
        self.assertEqual(score((1,0,1,0),(0,1,0,1)),(0,4))

    def test_card_bounds(self):
        for n,maximum in [(4,16),(5,36)]:
            self.assertEqual(max(len(cards(n,b,t)) for t in range(n+1)
                                 for b in range(t+1)),maximum)

    def test_feedback_only_examples(self):
        for secret,k in [((0,0,0,0,0),8),((7,7,7,7,7),8),
                         ((0,1,2,5,6),8),((0,0,2,5,6),8),
                         ((1,3,5,7,7),8),((5,5,5,5),6),
                         ((0,2,4,4),6)]:
            with self.subTest(secret=secret):
                guesses=[]
                def feedback(guess):
                    guesses.append(guess)
                    return oracle(secret,guess)
                result=solve(len(secret),k,feedback)
                self.assertEqual(guesses[-1],secret)
                self.assertEqual(len(guesses),len(result))
                self.assertLessEqual(len(result),12 if k==8 else 10)

    def test_every_classic_secret(self):
        for secret in product(range(6),repeat=4):
            trace=solve(4,6,lambda g:oracle(secret,g))
            self.assertEqual(trace[-1][0],secret)
            self.assertLessEqual(len(trace),8)

if __name__=='__main__': unittest.main()
