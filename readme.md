# SCELC Institutions Text List Matching

Point the `compare_file` var in [main.py](./main.py) at a text file with one institution name per line, get a CSV of matches with org name and whether they're a member or affiliate. Uses python stdlib `SequenceMatcher`; the threshold may need to be tuned up or down depending on whether you're seeing mismatches or missing matches.

I think I got the "active_scelc_institutions.csv" by exporting a Salesforce report but I did not write it down 😕.

## ArchivesSpace

Already did some work [in this spreadsheet](https://docs.google.com/spreadsheets/d/1A-wiVHusyz6fvhnScjZtejOQWg-DI4JUdw8shPlH0jE/edit?gid=2039440083#gid=2039440083) based on organizations that have expressed interest or responded to our interest survey.

The full list of [users from the AS website](https://archivesspace.org/about/whos-using-archivesspace).

## Calisphere

Apply the same logic to [the list of non-UC Calisphere institutions](https://calisphere.org/institutions/statewide-partners/).

## License

[MIT](https://opensource.org/license/mit)
