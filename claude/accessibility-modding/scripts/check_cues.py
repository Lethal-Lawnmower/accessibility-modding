#!/usr/bin/env python3
"""Check a local timing sheet. No recordings, text or game files are needed.
Columns: scene,id,kind,start,end,duration. All times in seconds on one playback clock.
Use kind=description for a window and measured take, or dialogue for a blocked interval.
Exit 0 means no timing conflicts, 1 means conflicts, 2 means unusable input.
"""
import argparse
import csv
from decimal import Decimal,InvalidOperation
import sys


def seconds(value):
    try:
        num = Decimal(value)
        if num.is_finite() and 0 <= num <= 86400:
            return num
    except (InvalidOperation,TypeError):
        pass
    raise ValueError("Expected a finite number of seconds from 0 to 86400")


def check(rows,gap):
    by_scene,seen,errors={},set(),[]
    count=0
    for number,row in enumerate(rows,2):
        if len(row)!=6:
            raise ValueError(f"Line {number} needs six columns")
        scene,key,kind,a,b,d=(x.strip() for x in row)
        if not scene or not key or (scene,key) in seen:
            raise ValueError(f"Line {number} needs a scene and a unique ID in that scene")
        seen.add((scene,key))
        start,end=seconds(a),seconds(b)
        if end<=start:
            raise ValueError(f"Line {number} needs end after start")
        if kind=="description":
            length=seconds(d)
            if length==0:
                raise ValueError(f"Line {number} needs a positive take length")
            finish=start+length
            if finish>end:
                errors.append(f"{scene} / {key} exceeds its window by {finish-end} s")
            count+=1
        elif kind=="dialogue" and not d:
            finish=end
        else:
            raise ValueError(f"Line {number} needs description with duration or dialogue with empty duration")
        by_scene.setdefault(scene,[]).append((start,finish,kind,key))
    if not count:
        raise ValueError("No descriptions to check")
    for scene,events in by_scene.items():
        active=[]
        for start,end,kind,key in sorted(events):
            active=[x for x in active if x[0]+gap>start]
            for prev,other,name in active:
                if kind==other=="dialogue":
                    continue
                msg=f"overlap {prev-start} s" if prev>start else f"gap {start-prev} s below {gap} s"
                errors.append(f"{scene} / {name} and {key}: {msg}")
            active.append((end,kind,key))
    print(f"{count} descriptions in {len(by_scene)} scenes. {len(errors)} conflicts.")
    for problem in errors:
        print(problem)
    print("Timing only. Verify the actual picture, dialogue, skip, pause and audible mix separately.")
    return int(bool(errors))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("sheet")
    ap.add_argument("--gap",default="0",help="minimum separation between events in seconds")
    args=ap.parse_args()
    try:
        with open(args.sheet,encoding="utf-8-sig",newline="") as f:
            rows=csv.reader(f,strict=True)
            if next(rows,None)!=["scene","id","kind","start","end","duration"]:
                raise ValueError("Expected header scene,id,kind,start,end,duration")
            return check(rows,seconds(args.gap))
    except (ValueError,OSError,csv.Error) as e:
        print("Timing check incomplete:",e)
        return 2


if __name__=="__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.exit(main())
