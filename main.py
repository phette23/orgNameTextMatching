#!/usr/bin/env python
import csv
from difflib import SequenceMatcher

csv_file: str = "active_scelc_institutions.csv"
# compare_file: str = "aspace.txt"
compare_file: str = "calisphere.txt"
out_filename: str = "matches.csv"
threshold: float = 0.9

with (
    open(csv_file, "r") as fh,
    open(out_filename, "w") as out_file,
    open(compare_file, "r") as text,
):
    reader = csv.reader(fh)
    writer = csv.writer(out_file)
    orgs: list[str] = [l.strip() for l in text]
    for row in reader:
        for org in orgs:
            # we're testing the header row too but who cares
            if SequenceMatcher(None, row[0], org).ratio() >= threshold:
                writer.writerow([row[0], org.strip(), row[1]])
