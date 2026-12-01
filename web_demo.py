"""Local, dependency-free visual demo. The browser is the codemaker."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from strategy import solve

class NextMove(Exception):
    def __init__(self, guess):
        self.guess=guess

def next_move(n,k,history):
    """Re-run the deterministic solver against a feedback transcript, not a secret."""
    index=0
    def feedback(guess):
        nonlocal index
        if index==len(history):
            raise NextMove(guess)
        row=history[index]
        index+=1
        if list(guess)!=row["guess"]:
            raise ValueError("Transcript does not match strategy")
        b,w=row["exact"],row["misplaced"]
        if not isinstance(b,int) or not isinstance(w,int) or min(b,w)<0 or b+w>n:
            raise ValueError("Invalid feedback")
        return b,w
    try:
        trace=solve(n,k,feedback)
    except NextMove as nxt:
        return {"guess":nxt.guess,"solved":False}
    if index!=len(history):
        raise ValueError("Extra feedback after solution")
    return {"solved":True,"reasons":[r[3] for r in trace]}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path!="/":
            self.send_error(404)
            return
        body=Path(__file__).with_name("demo.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        if self.path!="/next":
            self.send_error(404)
            return
        try:
            length=int(self.headers["Content-Length"])
            if length>10000: raise ValueError("Transcript too long")
            data=json.loads(self.rfile.read(length))
            result=next_move(data["n"],data["k"],data["history"])
            status=200
        except (ValueError,TypeError,KeyError,AssertionError,StopIteration):
            result={"error":"Invalid or inconsistent feedback transcript."}
            status=400
        body=json.dumps(result).encode()
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--port",type=int,default=8000)
    args=p.parse_args()
    print(f"Open http://127.0.0.1:{args.port} in a browser.")
    ThreadingHTTPServer(("127.0.0.1",args.port),Handler).serve_forever()
