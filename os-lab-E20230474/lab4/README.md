# OS Lab 4 Submission

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Ubuntu username on the server:** `gic-kriya-mustafa`
- **My values** (`oslab values lab4`): `status = clear`, `other = paid`

---

## Core 1: Select, Extract and Count

Built the pipeline in stages using `grep '^clear,' data/events.csv`:
1. `grep '^clear,' data/events.csv | tee evidence/selected.txt` — filters full rows whose first field is exactly `clear` (`clear,9`, `clear,4`, `clear,8`), ignoring `clear-late,65`.
2. `grep '^clear,' data/events.csv | cut -d, -f2 | tee evidence/fields.txt` — extracts the second comma-delimited field (`9`, `4`, `8`) from the selected rows.
3. `grep '^clear,' data/events.csv | wc -l > evidence/normal.txt` — counts the matching lines (`3`), matching `data/expected.txt`.

---

## Core 2: Changed Inputs and Missing Files

- **Changed & No-Match Inputs (`evidence/edge.txt`):**
  - `data/no-match.csv` (`paid,2`) gave `0`, verifying that non-matching statuses produce zero matches.
  - `data/changed.csv` added `clear,7` and `clear-late,99` to `events.csv` and gave `4`, proving that `^clear,` avoids prefix matching on `clear-late`, `wc -l` counts records (`+1`) rather than adding quantities (`+7`), and `>>` appends without overwriting the earlier `0` result.
- **Missing File Streams (`stdout.txt`, `stderr.txt`, `status.txt`):**
  - `cat data/missing.csv > evidence/stdout.txt 2> evidence/stderr.txt` left `stdout.txt` empty, captured `cat: data/missing.csv: No such file or directory` on `stderr` (stream `2`), and exited with status `1`.

---

## Plus / Challenge

- **Plus (`no-match.csv` exit status):** `grep '^clear,' data/no-match.csv` prints no output and exits with status `1` (no lines selected), whereas `cat data/missing.csv` prints a missing-file error to `stderr` and exits with status `1`.
- **Challenge (`2>&1 | tee`):** `cat data/events.csv data/missing.csv 2>&1 | tee evidence/challenge.txt` redirects `stderr` (`2`) into `stdout` (`1`) before the pipe so `tee` displays and saves both normal lines and the error message. Without `2>&1`, `stderr` bypasses the pipe and is not written to the file.
