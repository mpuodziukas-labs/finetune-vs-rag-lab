# Controls

This is a control template, not an operating control. Each row names a NIST control this repo supports and the command that shows it. "Supports" means the repo is evidence toward the control. It does not mean that any system has put the control in place or that the control works there.

<!-- controls:begin sha=5cf33760 -->
| framework | control | control title | what this repo does | proving command |
|---|---|---|---|---|
| NIST SP 800-53 Rev 5 | SA-11 | Developer Testing and Evaluation | Runs the test that proves the audit flags planted leakage, wrong seed and no-op adapter. | `python3 scripts/spec_run.py R07` |
| NIST SP 800-53 Rev 5 | SI-7 | Software, Firmware, and Information Integrity | Checks that every README number matches the committed receipt files. | `python3 scripts/spec_run.py R12` |
| NIST SP 800-53 Rev 5 | SR-4 | Provenance | Checks the SBOM component list against the pinned dependency freeze file. | `python3 scripts/spec_run.py R17` |
| NIST SSDF (SP 800-218) | PW.8 | Test Executable Code to Identify Vulnerabilities | Applies planted mutants and requires each one to turn the tests red. | `python3 scripts/spec_run.py R22` |
| NIST AI RMF 1.0 | MEASURE 2.1 | AI systems evaluated for trustworthy characteristics | Tests the exact McNemar comparison used to rank fine-tune against retrieval on one task. | `python3 scripts/spec_run.py R05` |
<!-- controls:end -->

The OSCAL file [controls/assessment-results.json](controls/assessment-results.json) also holds the 4 SP 800-53 and AI RMF rows. The receipts-to-oscal tool wrote it in OSCAL 1.1.x from one run of each command. It leaves out the CSF 2.0, SSDF and AI 600-1 rows, because the tool reads only SP 800-53 and AI RMF ids. A script writes this page. To change it, edit the row source and rebuild.
