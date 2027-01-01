#!/usr/bin/env python3
"""Verify packaged observations, not historical execution or original file authenticity."""
import json, hashlib, math
from pathlib import Path
E=Path(__file__).resolve().parent/'evidence'
def load(n):return json.loads((E/n).read_text())
def require(ok,label):
    if not ok:raise SystemExit('FAIL: '+label)
    print('PASS: '+label)
for n,h in load('integrity.json').items():
    if hashlib.sha256((E/n).read_bytes()).hexdigest()!=h:raise SystemExit('FAIL: '+n)
print('PASS: evidence integrity')
x=load('recovery.json');r=x['per_group_receipt_excerpts'];a=x['assembly_receipt']
require(x['directory_counts']=={'receipt_named_json':228,'wav_files':228},'228 WAV files and 228 receipt-named files counted')
require(len(r)==len({q['wavsha256'] for q in r})==228,'228 distinct recorded WAV hashes')
require(all(q['sampleratehz']==24000 for q in r),'consistent 24 kHz sample rate')
require(sum(q['pcmframes'] for q in r)==a['totalframes']==332977920,'individual receipt frame sum matches assembly')
require(math.isclose(a['totalframes']/a['sampleratehz'],a['durationseconds']),'duration recalculated from sample count')
require(all(q['groupcount']==228 for q in x['alignment_receipts']),'alignment receipts report 228 groups')
require(not a['ownerlisteningapproved'] and not a['productionreleaseapproved'],'approval limitations preserved')
