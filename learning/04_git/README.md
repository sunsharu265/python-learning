# 4. Git - save, share and undo your work safely

> Status: Done - revision. Use the cheat sheet to revise, then do the practice exercises.

## Why it matters (real life)

Without Git, your project folder looks like `final.py`, `final2.py`, `final_REAL.py`.
Git keeps every version for you, tells you exactly what changed and who changed it,
and lets a whole team work on the same code without overwriting each other.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | Version control idea | Save points in a video game - you can always go back | (the idea: snapshots of your folder) |
| 2 | Start a repo: init / clone | `init` = open a new register; `clone` = photocopy a friend's full register | `git init`, `git clone <url>` |
| 3 | status / add / commit | Packing a courier box: `add` puts items in the box, `commit` seals and labels it | `git status`, `git add`, `git commit -m` |
| 4 | log / diff / show | The bank passbook: every entry with date and amount | `git log --oneline`, `git diff`, `git show` |
| 5 | Branches | A draft copy of a document - try changes without spoiling the original | `git branch`, `git switch -c` |
| 6 | Merge and conflicts | Two people edit the same line of a shared document - someone must decide | `git merge`, fix `<<<<<<<` markers |
| 7 | Remotes: push / pull / fetch | Uploading your photos to Google Drive and downloading your friend's | `git push`, `git pull`, `git fetch` |
| 8 | .gitignore | The do-not-pack list before a trip | `.gitignore` file |
| 9 | Undo: restore / reset / revert | Restore = rub out with an eraser; revert = write a correction entry in the passbook | `git restore`, `git reset`, `git revert` |
| 10 | Stash | Putting unfinished work in a drawer to handle an urgent job | `git stash`, `git stash pop` |
| 11 | GitHub pull request flow | Submitting your homework to the teacher for checking before it goes on the notice board | branch -> push -> PR -> review -> merge |

## Syntax cheat sheet

Commands work the same in **Git Bash** and **PowerShell**.

```bash
# ---------- 1. One-time setup (your name goes into every commit) ----------
git config --global user.name "Your Name"        # who you are
git config --global user.email "you@example.com" # your email
git config --global init.defaultBranch main      # new repos start on "main"

# ---------- 2. Start a repo ----------
git init                          # turn the current folder into a Git repo
git clone https://github.com/user/repo.git   # download a full copy of a repo

# ---------- 3. The everyday loop ----------
git status                        # what changed? what is staged?
git add file.py                   # stage one file (put it in the box)
git add .                         # stage everything in this folder
git commit -m "Add cart total"    # save a snapshot with a message
git commit -am "Fix typo"         # stage tracked files AND commit in one step

# ---------- 4. Look at history ----------
git log --oneline                 # one line per commit
git log --oneline --graph --all   # history as a tree, with all branches
git diff                          # changes NOT yet staged
git diff --staged                 # changes staged, not yet committed
git show <commit-id>              # what one commit changed

# ---------- 5. Branches ----------
git branch                        # list branches (* = the one you are on)
git switch -c feature/login       # create a new branch and move to it
git switch main                   # go back to main
git branch -d feature/login       # delete a branch that is already merged

# ---------- 6. Merge ----------
git switch main                   # go to the branch that RECEIVES the work
git merge feature/login           # bring feature/login into main
# On a conflict: open the file, keep the right lines, delete the
# <<<<<<< ======= >>>>>>> markers, then:
git add file.py                   # mark the conflict as solved
git commit                        # finish the merge

# ---------- 7. Remotes ----------
git remote -v                     # which online repo is "origin"?
git remote add origin <url>       # connect a local repo to GitHub
git push -u origin main           # first push; sets the default upstream
git push                          # later pushes
git fetch                         # download new commits, do NOT change your files
git pull                          # fetch + merge into your current branch

# ---------- 8. .gitignore (a plain text file in the repo root) ----------
# __pycache__/        <- ignore Python cache folders
# *.pyc               <- ignore compiled Python files
# .env                <- never commit passwords
git rm -r --cached __pycache__    # stop tracking a folder that was committed by mistake

# ---------- 9. Undo ----------
git restore file.py               # throw away unstaged changes in a file
git restore --staged file.py      # unstage (keep the changes in the file)
git commit --amend -m "Better msg"  # fix the LAST commit (only if not pushed)
git reset --soft HEAD~1           # undo last commit, keep changes staged
git reset --hard HEAD~1           # undo last commit AND delete its changes (careful!)
git revert <commit-id>            # new commit that undoes an old one (safe after push)

# ---------- 10. Stash ----------
git stash                         # put unfinished changes in the drawer
git stash list                    # see what is in the drawer
git stash pop                     # take the latest changes back out

# ---------- 11. Pull request flow ----------
git switch -c fix/cart-total      # 1. new branch for one change
git commit -am "Fix cart total"   # 2. commit on that branch
git push -u origin fix/cart-total # 3. push the branch
# 4. open a Pull Request on GitHub, 5. get it reviewed, 6. merge, 7. then:
git switch main
git pull                          # bring the merged work into your local main
```

### Remember

| Situation | Safe command |
|-----------|--------------|
| Made a mess, not committed yet | `git restore <file>` |
| Committed, NOT pushed | `git reset --soft HEAD~1` or `git commit --amend` |
| Committed AND pushed | `git revert <commit-id>` (never rewrite shared history) |
| Need to switch branch with half-done work | `git stash`, switch, come back, `git stash pop` |

## Practice

Open [practice_exercises.md](practice_exercises.md). The exercises run in a
**separate practice folder outside this repo** (so you do not create a repo inside a
repo), except the last one, which fixes a real problem in this repo.

Write your answers to the "Check yourself" questions in
`learning/04_git/my_solutions/answers.md`.

## Final projects

1. **Push the shop to GitHub properly** - this repo already has a remote. Make a
   branch, add your first file to `learning/shop_project/` (for example
   `products_crud.py`), push the branch, and open a Pull Request to `main`. Merge it
   yourself after reading the diff.
2. **Team simulation** - clone your own repo into a second folder (`Desktop\teammate`).
   Make different changes to the same line of `learning/shop_project/README.md` in both
   folders, push from one, pull from the other, and solve the conflict.
3. **Undo drill** - in the practice folder, make 5 commits, then: amend the last one,
   revert the 3rd one, and reset the last one. Draw the `git log --oneline --graph`
   output before and after each step on paper.
