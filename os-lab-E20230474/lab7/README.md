# OS Lab 7 — Bash Scripting, Permissions & Server Automation

- **Account:** `gic-kriya-mustafa` (`uid=1028`, `gid=1028`)
- **Student ID:** `E20230474`
- **Personal values (`oslab values lab7`):**
  - `file1` = `forest maple silver.txt` (5 words)
  - `file2` = `-ocean.txt` (2 words)

## Core 1 — `count_words.sh`

Implemented [count_words.sh](count_words.sh) with `chmod u+x count_words.sh`:
- Uses `#!/usr/bin/env bash` and `set -u`.
- With no arguments (`$# -eq 0`), prints a usage message to stderr (`>&2`) and exits `1`.
- Loops over `"$@"` so spaces in filenames are preserved intact.
- Checks `[[ ! -f "$file" ]]` to reject missing files and non-regular files (such as directories) with an error on stderr, sets `status=1`, and continues processing remaining arguments.
- Calls `wc -w -- "$file"` so leading-dash filenames are never parsed as options (no `eval`).
- Reads the first token with `read -r count _ <<< "$raw"` and prints `<file>: <count>`.
- Ends with `exit "$status"` so an earlier failure is never overwritten by a later successful file.

## Core 2 — Tests & Evidence

### 1. Normal run with both files (`evidence/normal.txt`)
```text
input/forest maple silver.txt: 5
input/-ocean.txt: 2
```

### 2. Missing file before valid file (`evidence/edge.txt`)
```text
Error: missing.txt: not a regular file or missing
input/forest maple silver.txt: 5
status=1
```

### 3. Leading-dash file from inside `input/` (`evidence/dash.txt`)
```text
-ocean.txt: 2
```

### 4. `oslab check lab7` Result (Core Milestones)
```text
PASS: count_words.sh runs directly (./count_words.sh) on `forest maple silver.txt` and reports 5 words
PASS: two files at once: `forest maple silver.txt` (5) and `-ocean.txt` (2), names intact
PASS: run inside input/: `-ocean.txt` (a leading dash) is counted, not read as an option
PASS: no argument: usage on stderr; a missing file: message on stderr, the next file is still counted, final status not 0
milestones: 4/4
```

## What Each Test Contradicts

| Faulty Design | Test That Contradicts It | Why It Fails |
| --- | --- | --- |
| Looping over unquoted `$@` | `evidence/normal.txt` (and guided `bash show_args.sh forest maple silver.txt`) | Word splitting breaks `forest maple silver.txt` into three separate tokens (`forest`, `maple`, `silver.txt`), none of which exist as files. |
| Missing `--` before filename in `wc -w` | `evidence/dash.txt` (and guided `wc -w -ocean.txt`) | `wc` treats `-ocean.txt` as option `-o` (`error: unexpected argument '-o' found`) instead of a file path. |
| Relying on the last command's exit status | `evidence/edge.txt` (`missing.txt` followed by `input/forest maple silver.txt`) | Because the valid second file succeeds, the last command returns `0`, hiding the earlier missing-file error instead of exiting with `status=1`. |

## Plus & Challenge (Optional)

Saved in [evidence/plus.txt](evidence/plus.txt):
- **Plus (directory input):** `bash count_words.sh input/folder` prints `Error: input/folder: not a regular file or missing` on stderr and exits with `status=1`. `[[ ! -f "$file" ]]` treats a directory like a missing file because it is not a regular file.
- **Challenge (`*` vs `./*`):** Inside `input/`, `*` expands to `folder`, `forest maple silver.txt`, and `-ocean.txt`, whereas `./*` expands to `./folder`, `./forest maple silver.txt`, and `./-ocean.txt`. `./*` is safer when filenames start with `-` because the leading `./` prevents commands from misinterpreting them as flags even without `--`.

## Pending Student-Only Steps (No AI)
- [ ] `oslab prelab lab7` (if not already done)
- [ ] `oslab predict lab7`
- [ ] `oslab checkpoint lab7` (when opened by instructor) + verify `checkpoint` milestone shows `PASS`
- [ ] `oslab debrief lab7`
- [ ] Update this section with prediction/debrief reflection, then commit and push.
