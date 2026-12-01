"""Play along with an automatic or real-world codemaker."""
import argparse
import random
from strategy import solve, score

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--classic',action='store_true')
    p.add_argument('--manual',action='store_true',help='Enter exact and misplaced feedback yourself')
    p.add_argument('--secret',help='Optional secret using letters A-H (A-F for classic)')
    p.add_argument('--seed',type=int)
    args=p.parse_args()
    n,k=(4,6) if args.classic else (5,8)
    if args.secret and args.manual:
        p.error('Choose --secret or --manual, not both')
    if args.secret:
        secret=tuple(ord(c)-65 for c in args.secret.upper())
    else:
        rng=random.Random(args.seed)
        secret=tuple(rng.randrange(k) for _ in range(n))
    if len(secret)!=n or any(c<0 or c>=k for c in secret):
        p.error('Invalid secret')
    turn=0
    def feedback(g):
        nonlocal turn
        turn+=1
        print(f'{turn:2}. '+''.join(chr(c+65) for c in g),end=' ')
        if args.manual:
            while True:
                try:
                    b,w=map(int,input('exact misplaced: ').split())
                    if b>=0 and w>=0 and b+w<=n:
                        return b,w
                except ValueError: pass
                print('Enter two nonnegative integers whose sum is no greater than the number of positions.')
        result=score(secret,g)
        print(f'→ {result[0]} exact, {result[1]} misplaced')
        if not args.secret: input('    [Enter for next move]')
        return result
    try:
        trace=solve(n,k,feedback)
    except (AssertionError,ValueError,StopIteration):
        p.error('Feedback is inconsistent with the strategy; check previous entries.')
    print(f'Solved in {len(trace)} guesses.')
    for i,(_,_,_,why) in enumerate(trace,1):
        print(f'{i:2}. {why}')

if __name__=='__main__':main()
