
import json
from pathlib import Path
from ratingtest.harness import campaign
out=Path("diagnostic_output");out.mkdir(exist_ok=True)
r=campaign(50000)
report={"evidence_mode":"controlled_documented_rating_rules",
        "actual_rating_rules_found":False,"actual_quote_engine_exercised":False,**r,
        "interpretation":"Controlled documented rule corpus and deliberately defective engine. Mismatches validate the framework, not the user's production quote engine."}
(out/"rating_property_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ("minimized_examples",)},indent=2))
