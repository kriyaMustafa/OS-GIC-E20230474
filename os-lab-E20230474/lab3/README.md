# OS Lab 3 Submission

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Ubuntu username on the server:** `gic-kriya-mustafa`
- **My values** (`oslab values lab3`): `name = lemon`, `tag = draft`, `v1 = 861`, `v2 = 917`

---

## Task 1: Wildcards

I practiced using Linux wildcard patterns to match filenames.

- `*` matches zero or more characters.
- `?` matches exactly one character.
- Character classes such as `[abc]` match one character from the specified set.

The three wildcard expansions are recorded in `evidence/wildcards.txt`.

---

## Task 2: Hard Links and Symbolic Links

I created and examined hard links and symbolic links.

- A **hard link** is another directory entry referring to the same inode as the original file. Both names refer to the same file data.
- A **symbolic link** stores a path to another file. It can become broken if its target is renamed or removed.

I verified the inode numbers and link counts and recorded the operations in `evidence/links.txt`.

---

## Task 3: Rename, Replacement, and Link Repair

I investigated what happens to hard links and symbolic links when files are renamed and replaced.

- A hard link continues to refer to the original inode even when another filename is created.
- A symbolic link stores its target path. If that target path no longer exists, the symbolic link becomes broken.
- I repaired the symbolic link and verified that it reached the intended file.

The observations and repair evidence are recorded in `evidence/replacement.txt` and `evidence/links.txt`.

**Decision about relative paths:**

I used a relative symbolic-link target so the link can still work when the folder is moved. An absolute path could break if the folder is moved to another location.

---

## Live Checkpoint: Ocean

I created the checkpoint files and tested a chain of symbolic links and a hard link.

- `first.txt` was repaired to point to `../forest-draft.txt`.
- `second.txt` points to `first.txt`.
- `hard.txt` shares the inode of `forest-draft.txt`.
- Both the symbolic-link chain and hard link successfully displayed `checkpoint ocean forest`.

The checkpoint output is recorded in `evidence/checkpoint.txt`.

---

## Final Verification

I ran:

```bash
oslab check lab3

## Step 2 — Verify all five required files

Run:

```bash
cd "$HOME/os-gic-E20230474"

echo "=== Lab 3 submission ==="
find os-lab-E20230474/lab3 -maxdepth 2 -type f -printf '%P\n' | sort

echo
echo "=== Check README ==="
head -15 os-lab-E20230474/lab3/README.md

echo
echo "=== Git status ==="
git status --short
cd "$HOME/os-gic-E20230474"

git pull --rebase origin main

git add os-lab-E20230474/lab3/

git diff --cached --check

git commit -m "Submit OS Lab 3"

git push origin main
git status
git log -1 --oneline
cd "$HOME/os-gic-E20230474"

cat > os-lab-E20230474/lab3/README.md <<'EOF'
# OS Lab 3 Submission

- **Student Name:** Kriya Mustafa
- **Student ID:** E20230474
- **Ubuntu username:** `gic-kriya-mustafa`
- **Values:** `name=lemon`, `tag=draft`, `v1=861`, `v2=917`

## Task 1: Wildcards

I practiced wildcard expansion using `*`, `?`, and character classes. The results are recorded in `evidence/wildcards.txt`.

## Task 2: Hard Links and Symbolic Links

I created and inspected hard links and symbolic links. Hard links share the same inode, while symbolic links store a target path. The evidence is in `evidence/links.txt`.

## Task 3: Rename, Replacement, and Repair

I examined how renaming and replacing files affects hard links and symbolic links. I observed a broken symbolic link and repaired it. The evidence is in `evidence/replacement.txt` and `evidence/links.txt`.

**Relative path decision:** I used a relative symbolic-link target so the link can continue to work when the folder is moved. An absolute path could break if the folder is moved to another location.

## Live Checkpoint: Ocean

I repaired `first.txt` to point to `../forest-draft.txt`. The `second.txt` symbolic link follows `first.txt`, and `hard.txt` shares the inode of `forest-draft.txt`. Both links successfully displayed `checkpoint ocean forest`. Evidence is in `evidence/checkpoint.txt`.

## Final Verification

The command `oslab check lab3` reported:

- Wildcards: PASS
- Hard link: PASS
- Symbolic link: PASS
- New file: PASS
- Link evidence: PASS
- Live checkpoint: PASS

**Result: 6/6 milestones passed.**

## Prediction and Debrief Note

The prediction was not saved before the practical experiment. The debrief command later reported that a prediction needed to be saved first. Therefore, the required prediction/debrief sequence was not completed.

## Evidence Files

- `evidence/wildcards.txt`
- `evidence/links.txt`
- `evidence/replacement.txt`
- `evidence/checkpoint.txt`
