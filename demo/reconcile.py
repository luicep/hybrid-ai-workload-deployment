"""Recalculate historical exported receipts. Does not launch cloud workers or read original audio."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=json.loads((root/"evidence/recovery.json").read_text())
r=d["per_group_receipt_excerpts"];a=d["assembly_receipt"]
frames=sum(x["pcmframes"] for x in r)
distinct=len({x["wavsha256"] for x in r})
assert len(r)==distinct==d["directory_counts"]["receipt_named_json"]==228
assert all(x["sampleratehz"]==a["sampleratehz"] for x in r)
assert frames==a["totalframes"]
seconds=frames/a["sampleratehz"]
assert abs(seconds-a["durationseconds"])<0.001
print(json.dumps({"receipt_count":len(r),"distinct_recorded_wav_hashes":distinct,"sample_frames":frames,"seconds":seconds,"scope":"Receipt arithmetic only; original physical WAVs not rehashed."},indent=2))
