# Git Practice Exercises - The Recipe Book

**Story:** You and your friend Meena are writing a recipe book for a small chai shop.
You will use Git to save every version, try ideas on branches, solve fights over the
same line, and share the book.

## Before you start

- Use **Git Bash** for every exercise (in VS Code: Terminal -> New Terminal -> pick
  "Git Bash" from the dropdown). The `echo "..." > file` commands below behave
  differently in Windows PowerShell, so stay in Git Bash.
- Exercises 1-12 run in a **practice folder on your Desktop, outside this repo**.
  Never run `git init` inside `pythonLearning` - that would make a repo inside a repo.
- Exercise 13 is a real fix on **this** repo.
- Each exercise ends with **Check yourself** questions. Write your answers in
  `learning/04_git/my_solutions/answers.md`, then ask Claude: `/review-practice`.
- "You should see" shows the important part of the output, not every line.

---

## Exercise 1 - Open a new register (init)

**Scenario:** The recipe book starts today. Create its folder and make it a Git repo.

```bash
git config --global init.defaultBranch main     # new repos start on "main"
mkdir -p ~/Desktop/git-practice/recipe-book
cd ~/Desktop/git-practice/recipe-book
git init
git status
ls -a
```

**You should see:** `Initialized empty Git repository in .../recipe-book/.git/`,
then `On branch main`, `No commits yet`. `ls -a` shows a `.git` folder.

### Check yourself

1. What is stored inside the `.git` folder? What happens if you delete it?
2. Why does `ls` (without `-a`) not show `.git`?

---

## Exercise 2 - The first save point (add + commit)

**Scenario:** Write the first recipe and save it.

```bash
echo "# Masala Chai" > chai.md
git status                       # 1st look
git add chai.md
git status                       # 2nd look
git commit -m "Add masala chai recipe title"
git status                       # 3rd look
```

**You should see:** first `Untracked files: chai.md` (red), then
`Changes to be committed: new file: chai.md` (green), then `nothing to commit,
working tree clean`.

### Check yourself

1. Name the three states `chai.md` went through, in order.
2. Why does Git have a "staging" step instead of committing straight away?
   (Think of packing a courier box before sealing it.)

---

## Exercise 3 - What changed? (diff)

**Scenario:** Add the ingredients and check your work before saving.

```bash
echo "- 2 cups milk" >> chai.md
echo "- 2 spoons sugar" >> chai.md
echo "- 1 spoon tea powder" >> chai.md
git diff                         # before add
git add chai.md
git diff                         # after add
git diff --staged                # after add, staged view
git commit -m "Add chai ingredients"
```

**You should see:** the first `git diff` shows three lines starting with `+`. The
second `git diff` shows nothing. `git diff --staged` shows the three lines again.

### Check yourself

1. Why was the second `git diff` empty?
2. What does `>>` do differently from `>`? What would `>` have done to `chai.md`?

---

## Exercise 4 - Read the passbook (log + show)

**Scenario:** Add two more recipes in two separate commits, then read the history.

```bash
echo "# Samosa" > samosa.md
git add samosa.md
git commit -m "Add samosa recipe"

echo "- Boil for 3 minutes" >> chai.md
git commit -am "Add chai boiling time"

git log
git log --oneline
git show HEAD~1
```

**You should see:** 4 commits, newest on top. `git show HEAD~1` shows the samosa commit.

### Check yourself

1. What does `HEAD` mean? What does `HEAD~1` mean?
2. Why did `git commit -am` work for `chai.md` but would NOT work for a brand-new file?

---

## Exercise 5 - A draft copy (branches)

**Scenario:** Meena wants to try a Cold Coffee recipe. She is not sure it is good, so
she works on a draft copy (a branch) and keeps `main` clean.

```bash
git switch -c cold-coffee
echo "# Cold Coffee" > cold-coffee.md
git add cold-coffee.md
git commit -m "Add cold coffee recipe"
ls
git switch main
ls
git log --oneline --graph --all
```

**You should see:** `cold-coffee.md` is listed on the `cold-coffee` branch, and it is
**gone** when you switch to `main`. The graph shows `cold-coffee` one commit ahead.

### Check yourself

1. The file disappeared when you switched to `main`. Is it deleted? Where is it?
2. Which branch are you on right now, and which command tells you?

---

## Exercise 6 - Accept the draft (merge, fast-forward)

**Scenario:** Everybody liked the Cold Coffee. Bring it into `main`.

```bash
git switch main
git merge cold-coffee
git log --oneline --graph --all
git branch -d cold-coffee
```

**You should see:** `Fast-forward` in the merge output and no new merge commit.

### Check yourself

1. Why was this merge a "fast-forward" with no merge commit?
2. Why is it safe to delete the `cold-coffee` branch now?

---

## Exercise 7 - Two cooks, one line (merge conflict)

**Scenario:** You and Meena both change the sugar line at the same time. Git cannot
decide who is right, so it asks you.

```bash
git switch -c less-sugar
# open chai.md (code chai.md) and change "- 2 spoons sugar" to "- 1 spoon sugar"
git commit -am "Less sugar for health"

git switch main
# open chai.md again and change "- 2 spoons sugar" to "- 3 spoons sugar"
git commit -am "More sugar, customers like it sweet"

git merge less-sugar
git status
```

**You should see:** `CONFLICT (content): Merge conflict in chai.md`. Open `chai.md`:

```text
<<<<<<< HEAD
- 3 spoons sugar
=======
- 1 spoon sugar
>>>>>>> less-sugar
```

Fix it: keep the line you want (or write `- 2 spoons sugar (ask the customer)`),
**delete all three marker lines**, save, then:

```bash
git add chai.md
git commit -m "Merge less-sugar: let the customer choose"
git log --oneline --graph --all
```

### Check yourself

1. What does the part between `<<<<<<< HEAD` and `=======` mean? And the part
   after `=======`?
2. Why did Exercise 6 merge cleanly but this one did not?
3. Look at the graph. How is this merge different from the fast-forward one?

---

## Exercise 8 - The do-not-pack list (.gitignore)

**Scenario:** The shop's payment password and your rough notes should never go into
the book.

```bash
echo "UPI_PIN=1234" > secrets.env
echo "rough idea: masala tea bags?" > notes.tmp
git status                       # both files are untracked

printf "*.env\n*.tmp\n" > .gitignore
git status                       # what is listed now?
git add .gitignore
git commit -m "Ignore secrets and temp notes"
```

**You should see:** after creating `.gitignore`, only `.gitignore` is untracked;
`secrets.env` and `notes.tmp` are no longer listed.

### Check yourself

1. If `secrets.env` had **already been committed** before you wrote `.gitignore`,
   would Git stop tracking it? (Exercise 13 answers this in a real repo.)
2. Should `.gitignore` itself be committed? Why?

---

## Exercise 9 - The eraser (restore, before commit)

**Scenario:** You accidentally wipe the chai recipe, and also stage a wrong file.

```bash
echo "oops" > chai.md            # whole recipe replaced by "oops"!
cat chai.md
git restore chai.md
cat chai.md                      # recipe is back

echo "# Wrong recipe" > wrong.md
git add wrong.md
git status
git restore --staged wrong.md
git status
rm wrong.md
```

### Check yourself

1. What is the difference between `git restore chai.md` and
   `git restore --staged wrong.md`?
2. `git restore chai.md` threw away your change for ever. When could that be a
   problem?

---

## Exercise 10 - Correction entries (revert vs reset)

**Scenario:** Two bad commits went in. One was already shared with Meena, one was not.

```bash
echo "- Add salt" >> chai.md
git commit -am "Add salt (bad idea, already shared)"
git revert --no-edit HEAD        # --no-edit: use the default message, no editor
git log --oneline

echo "- Add chilli" >> chai.md
git commit -am "Add chilli (bad idea, not shared yet)"
git reset --soft HEAD~1
git status
git restore --staged chai.md
git restore chai.md
git log --oneline
```

**You should see:** `revert` adds a NEW commit `Revert "Add salt ..."`. `reset --soft`
removes the chilli commit, but its change is still staged.

### Check yourself

1. After `git push`, which one is safe to use, `revert` or `reset`? Why?
2. What would `git reset --hard HEAD~1` have done differently from `--soft`?

---

## Exercise 11 - The drawer (stash)

**Scenario:** You are halfway through improving the chai recipe when the shop owner
says: "Urgent! The samosa recipe has a spelling mistake, fix it now."

```bash
echo "- Add ginger (half done...)" >> chai.md
git status                       # chai.md is modified
git stash
git status                       # clean!

git switch -c fix-samosa
echo "- Fry till golden brown" >> samosa.md
git commit -am "Fix samosa recipe"
git switch main
git merge fix-samosa

git stash list
git stash pop
git status                       # your half-done chai change is back
```

### Check yourself

1. Git lets you switch branches with uncommitted changes, and they come along with
   you. If you had NOT stashed, and used `git commit -am` on `fix-samosa`, what would
   have ended up inside the "Fix samosa recipe" commit?
2. Create a brand-new file `paneer.md`, run `git stash`, and look at `git status`.
   Was `paneer.md` stashed? What does `git stash -u` do?

---

## Exercise 12 - Sharing the book (remotes: push, fetch, pull)

**Scenario:** Meena works from her own laptop. You will fake "GitHub" with a folder,
so this works without internet.

```bash
cd ~/Desktop/git-practice
git init --bare recipe-remote.git            # this folder plays the role of GitHub

cd recipe-book
git remote add origin ../recipe-remote.git
git push -u origin main                      # upload your book

cd ..
git clone recipe-remote.git meena-laptop     # Meena downloads it
cd meena-laptop
echo "# Bun Butter Jam" > bun.md
git add bun.md
git commit -m "Meena: add bun butter jam"
git push                                     # Meena uploads

cd ../recipe-book
git fetch
git log --oneline --all                      # Meena's commit is on origin/main
ls                                           # but bun.md is not here yet!
git pull
ls                                           # now it is
```

### Check yourself

1. After `git fetch`, why was `bun.md` still missing from your folder?
2. `git pull` = which two commands together?
3. **Optional, with a GitHub account:** create an empty `recipe-book` repo on GitHub,
   point `origin` at it with `git remote set-url origin <url>`, push, then make a
   branch, push it, open a Pull Request on GitHub, merge it there, and `git pull`.
   Write down every step you did.

---

## Exercise 13 - Real fix in THIS repo (untrack `__pycache__`)

**Scenario:** In this `pythonLearning` repo, Python cache files were committed by
mistake. They change every time you run code and only make noise in `git status`.
Real teams fix this with `.gitignore`. Now you will too.

Open Git Bash **in the `pythonLearning` folder**:

```bash
git status                                   # make sure the tree is clean first
git ls-files | grep __pycache__              # the cache files Git is tracking

git switch -c chore/ignore-pycache
printf "__pycache__/\n*.pyc\n" > .gitignore
git rm -r --cached OOPS/ecommerce/__pycache__ OOPS/ecommerceb2b/__pycache__
git status
ls OOPS/ecommerce/__pycache__                # are the files still on your disk?

git add .gitignore
git commit -m "Ignore Python cache files and stop tracking them"
git ls-files | grep __pycache__              # should print nothing now
```

Then either merge it yourself (`git switch main` then `git merge chore/ignore-pycache`)
or push the branch and open a Pull Request on GitHub, and merge it there.

### Check yourself

1. What does `--cached` mean in `git rm -r --cached`? What would happen without it?
2. Run any `.py` file in `OOPS/ecommerce/` again. Does `git status` show the cache
   files now? Why not?
3. Writing `.gitignore` alone was not enough; you also needed `git rm --cached`.
   Why? (Hint: Exercise 8, question 1.)

---

## Done? Score yourself

| Exercises completed | Level |
|---------------------|-------|
| 1-6 | You can save and branch |
| 7-11 | You can fix mistakes without panic |
| 12-13 | You can work in a team |
