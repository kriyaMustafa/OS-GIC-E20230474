# OS Lab 6 — Linux Security, Users, Groups & File Permissions

- **Account:** `gic-kriya-mustafa` (`uid=1028`, `gid=1028`, groups: `gic-kriya-mustafa`, `osclass`)
- **Student ID:** `E20230474`
- **Notice policy (`oslab values lab6`):**
  > The owner may change the file. The owner's group may read it and list the folder. Others have no access.
- **Demo folder (`box`):** `sealed-tiger` (`demo/sealed-tiger`)

## Core 1 — Modes Applied

| Path | Policy | Octal | Symbolic | Owner:Group |
| --- | --- | --- | --- | --- |
| `private` | Owner only (`rwx`) | `700` | `drwx------` | `gic-kriya-mustafa:gic-kriya-mustafa` |
| `private/record.txt` | Owner read/write only (`rw-`) | `600` | `-rw-------` | `gic-kriya-mustafa:gic-kriya-mustafa` |
| `shared` | Owner `rwx`, group `r-x` (list & enter), others none | `750` | `drwxr-x---` | `gic-kriya-mustafa:gic-kriya-mustafa` |
| `shared/notice.txt` | Owner `rw-`, group `r--`, others none | `640` | `-rw-r-----` | `gic-kriya-mustafa:gic-kriya-mustafa` |

Commands executed:

```bash
chmod 700 private
chmod 600 private/record.txt
chmod 750 shared
chmod 640 shared/notice.txt
stat -c '%A %a %U:%G %n' private private/record.txt shared shared/notice.txt | tee evidence/policy.txt
```

See [evidence/policy.txt](evidence/policy.txt).

## Core 2 — Verification & Traversal Test

### 1. Owner access on `private/record.txt` (tested)
- Read initial content: `student-owned record`
- Appended `owner update` as owner (`gic-kriya-mustafa`).
- Confirmed non-executable with `test -x private/record.txt` -> `not executable`.

### 2. Directory without search (`x`) bit on `demo/sealed-tiger` (tested)
- With `chmod 600 demo/sealed-tiger` (`drw-------`):
  - `ls demo/sealed-tiger` succeeded and printed `item.txt` because the directory has read (`r`) permission.
  - `cat demo/sealed-tiger/item.txt` failed with `cat: demo/sealed-tiger/item.txt: Permission denied` because the directory lacks execute/search (`x`) permission needed to traverse into it and resolve `item.txt`.
- After restoring `chmod 700 demo/sealed-tiger` (`drwx------`):
  - `cat demo/sealed-tiger/item.txt` succeeded and printed `inside`.

See [evidence/traversal.txt](evidence/traversal.txt).

### 3. `oslab check lab6` Result (Core Milestones)
```text
PASS: private/ is 700 and private/record.txt is 600
PASS: shared/ and shared/notice.txt follow your notice policy (750 and 640)
PASS: demo/sealed-tiger: the read failed, the mode is back to 700 and the file is read again
PASS: evidence/policy.txt lists the four modes as they are now, and the record has your update
milestones: 4/4
```

## Hypothetical Peer Analysis (`namei -l "$PWD/shared/notice.txt"`)

```text
f: /home/gic-kriya-mustafa/oslab-work/lab6/shared/notice.txt
drwxr-xr-x root              root              /
drwxr-xr-x root              root              home
drwxr-x--- gic-kriya-mustafa gic-kriya-mustafa gic-kriya-mustafa
drwx------ gic-kriya-mustafa gic-kriya-mustafa oslab-work
drwx------ gic-kriya-mustafa gic-kriya-mustafa lab6
drwxr-x--- gic-kriya-mustafa gic-kriya-mustafa shared
-rw-r----- gic-kriya-mustafa gic-kriya-mustafa notice.txt
```

- **Which parents decide:** Even though `shared` is `750` and `shared/notice.txt` is `640`, the parent directories decide reachability:
  - `/` (`755`) and `/home` (`755`) allow traversal by everyone.
  - `/home/gic-kriya-mustafa` (`750`) blocks **others** (`---`).
  - `/home/gic-kriya-mustafa/oslab-work` (`700`) and `/home/gic-kriya-mustafa/oslab-work/lab6` (`700`) block **both group members and others**.
- **Conclusion:** Another student cannot read `shared/notice.txt` right now because `oslab-work` and `lab6` deny traversal (and the home directory denies others).
- **What was tested vs. what was reasoned:**
  - **Tested directly:** Owner read/append and non-executable check on `private/record.txt`; `demo/sealed-tiger` mode `600` (`ls` succeeded, `cat` failed with `Permission denied`) and mode `700` recovery (`cat` succeeded); symbolic `chmod` on `shared/notice.txt`; `umask 077` subshell creation.
  - **Reasoned only (not tested as a second user):** Whether a peer account could read `shared/notice.txt`. That conclusion comes from inspecting the full path modes with `namei -l`, not from logging in as another user.

## Plus & Challenge (Optional)

Saved in [evidence/plus.txt](evidence/plus.txt):
- **Plus (symbolic mode):** `chmod u=rw,g=r,o= shared/notice.txt` resulted in `-rw-r----- 640 shared/notice.txt` (unchanged).
- **Challenge (`umask 077` in subshell):** `( umask 077; touch demo/umask-test.txt; stat -c '%A %a %n' demo/umask-test.txt )` produced `-rw------- 600 demo/umask-test.txt`.

## Pending Student-Only Steps (No AI)
- [ ] `oslab predict lab6`
- [ ] `oslab checkpoint lab6` (when opened by instructor) + verify `checkpoint` milestone shows `PASS`
- [ ] `oslab debrief lab6`
- [ ] Update this section with prediction/debrief reflection, then commit and push.
