import sys, json
from tool import solve
if __name__ == "__main__":
    print(json.dumps(solve(sys.stdin.read()), ensure_ascii=False))
