"""Print surefire totals and every skipped test with its reason (last output of the job)."""
import glob
import xml.etree.ElementTree as ET

total = failures = errors = skipped = 0
skips = []
for path in sorted(glob.glob("*/target/surefire-reports/TEST-*.xml")):
    root = ET.parse(path).getroot()
    total += int(root.get("tests", 0))
    failures += int(root.get("failures", 0))
    errors += int(root.get("errors", 0))
    skipped += int(root.get("skipped", 0))
    for case in root.iter("testcase"):
        skip = case.find("skipped")
        if skip is not None:
            reason = skip.get("message") or (skip.text or "").strip() or "no message"
            name = case.get("classname") + ("." + case.get("name") if case.get("name") else " (whole class)")
            skips.append("%s: %s" % (name, reason))

print("=== SEAL TEST SUMMARY: tests=%d passed=%d failures=%d errors=%d skipped=%d ===" % (
    total, total - failures - errors - skipped, failures, errors, skipped))
for line in skips:
    print("SKIPPED " + line)
