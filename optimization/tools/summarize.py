#!/usr/bin/env python3
"""Recompute historical evidence figures only; no network, writes or hardware changes."""
import json
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'evidence'
def load(name):return json.loads((E/name).read_text())
d=load('recovery.json')
a=d['assembly_receipt'];frames=sum(g['pcmframes'] for g in d['per_group_receipt_excerpts'])
assert frames==a['totalframes']
seconds=frames/a['sampleratehz'];assert abs(seconds-a['durationseconds'])<1e-6
print(json.dumps({'receipts':len(d['per_group_receipt_excerpts']),'frames':frames,'sample_rate_hz':a['sampleratehz'],'duration_seconds':seconds,'physical_audio_reverified':False},indent=2))
