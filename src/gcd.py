#!/usr/bin/env python3
import subprocess, sys, json

HELP='''
GitCommitDashboard
Usage:
  gcd last N          # show last N commits
  gcd range A B       # show commits between two dates (ISO)
'''

def run(cmd):
    return subprocess.check_output(cmd, text=True).strip()

def log_format():
    return "%H|%an|%ad|%s"

def last(n):
    out = run(["git","log","-n",str(n),f"--pretty=format:{log_format()}"])
    rows=[l.split('|') for l in out.splitlines() if l]
    return rows

def between(a,b):
    out = run(["git","log",f"--since={a}",f"--until={b}",f"--pretty=format:{log_format()}"])
    rows=[l.split('|') for l in out.splitlines() if l]
    return rows

def by_author(author, limit=30):
    out = run(["git","log","-n",str(limit),f"--author={author}",f"--pretty=format:{log_format()}"])
    rows=[l.split('|') for l in out.splitlines() if l]
    return rows

def main():
    if len(sys.argv)<2:
        print(HELP); return 0
    if sys.argv[1]=="last" and len(sys.argv)==3:
        data=last(int(sys.argv[2]))
        print(json.dumps(data, ensure_ascii=False, indent=2)); return 0
    if sys.argv[1]=="range" and len(sys.argv)==4:
        data=between(sys.argv[2], sys.argv[3])
        print(json.dumps(data, ensure_ascii=False, indent=2)); return 0
    if sys.argv[1]=="by" and len(sys.argv)==3:
        data=by_author(sys.argv[2])
        print(json.dumps(data, ensure_ascii=False, indent=2)); return 0
    print(HELP); return 1

if __name__=="__main__":
    sys.exit(main())
