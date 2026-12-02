# OS Lab 2 Submission

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Ubuntu username on the server:** `gic-kriya-mustafa`
- **My values** (`oslab values lab2`): `file1 = sales north.txt`, `file2 = travel claims.txt`, `owner = Finance`, `reader = Marketing`, `third = HR`, `amount1 = 387`, `amount2 = 454`

---

## Core 1: Build the Company Folders

Created the `TechCorp` directory structure with `mkdir -p "TechCorp/$owner/archive" "TechCorp/$reader" "TechCorp/$third"` and verified the tree with `find TechCorp -type d`:

```text
TechCorp
TechCorp/Marketing
TechCorp/HR
TechCorp/Finance
TechCorp/Finance/archive
```

Checked the contents of both incoming reports before moving them:
- `incoming/sales north.txt`: `amount,387`
- `incoming/travel claims.txt`: `amount,454`

---

## Core 2: Move and Copy With Your Own Paths

All commands were verified with `pwd` and recorded in `evidence/paths.txt`:

1. Moved `sales north.txt` from `incoming/` into `reports/` using a relative destination (`mv -- "$file1" ../reports/`).
2. Moved `travel claims.txt` from `incoming/` into `reports/` using absolute paths for both source and destination.
3. Copied both reports from `reports/` into `TechCorp/Finance/` while keeping the originals in `reports/`.
   - **Decision:** Used relative paths (`"reports/$file1"`, `"reports/$file2"`, `"TechCorp/$owner/"`) because the current working directory was already `lab2`. Absolute paths are better in scripts or when the working directory may change unpredictably.
4. Copied `sales north.txt` into `TechCorp/Finance/archive/first-original.txt`.
5. Read `TechCorp/Finance/sales north.txt` from `TechCorp/Marketing/` using both a relative path (`../Finance/sales north.txt`) and an absolute path (`$OSLAB_WORKSPACE/lab2/TechCorp/Finance/sales north.txt`).

---

## Core 3: Prove It

1. Verified byte-for-byte identity between `reports/` and `TechCorp/Finance/` copies using `cmp --`; both comparisons exited with no output, confirming identical contents.
2. Reproduced a relative path error from `TechCorp/Marketing/` (`cat "reports/$file1"` -> `cat: 'reports/sales north.txt': No such file or directory`) and fixed it by navigating up two parent directories (`../../reports/sales north.txt`).
3. Saved the final file listing (`find incoming reports TechCorp -type f | sort | tee evidence/tree.txt`) and verified `oslab check lab2` reported `milestones: 5/5`.

---

## Plus / Challenge

- **Plus (`evidence/plus.txt`):** Moved and renamed `mess/a/b/lost file.txt` to `found.txt` from inside `mess/c`, then copied `found.txt` from `mess/a/b` into `TechCorp/HR/` using `../../../TechCorp/$third/` (`3` levels of `..`).
- **Challenge (`evidence/challenge.txt`):** Copied all `.txt` files from `reports/` into `TechCorp/HR/` using `cp -- reports/*.txt "TechCorp/$third/"`. Quoting `*.txt` prevents shell globbing so `cp` looks for a literal `*.txt` file, and `*.txt` does not match dotfiles such as `reports/.hidden.txt`.
