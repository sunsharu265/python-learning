# 8. Linux Commands - drive a computer with only your keyboard

> Status: Upcoming. Starts after REST API (topic 7). Practise on Windows with Git Bash (already installed) or WSL.

## Why it matters (real life)

Almost every website and app in the world runs on Linux servers, and those servers
have no mouse and no windows - only a terminal. When your API goes live, you will log
in to a Linux machine, look at logs, restart your app and fix problems, all by typing
commands.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | What Linux and the shell are | Talking to a shopkeeper by typing orders on a slip instead of pointing at things | shell, terminal, `bash`, prompt `$` |
| 2 | Moving around | Walking through rooms in a building: where am I, what is here, go next door | `pwd`, `ls -la`, `cd`, `cd ..`, `cd ~` |
| 3 | Files and folders | Making, copying, moving and throwing away files in a cupboard | `touch`, `mkdir -p`, `cp -r`, `mv`, `rm -r` |
| 4 | Viewing files | Reading a newspaper: the whole thing, a page at a time, the headlines, the latest news | `cat`, `less`, `head`, `tail`, `tail -f` |
| 5 | Searching | Finding a lost book (`find`) vs finding a word inside books (`grep`) | `find . -name "*.py"`, `grep -rn "TODO" .` |
| 6 | Pipes and redirection | A conveyor belt in a factory: output of one machine goes into the next | `\|`, `>`, `>>`, `<`, `2>` |
| 7 | Permissions | Office access cards: who can read, write or open each door | `ls -l`, `chmod 755`, `chmod +x`, `chown`, `rwx` |
| 8 | Processes | Task Manager in text: see running programs, stop a stuck one | `ps aux`, `top`, `kill <pid>`, `&`, `jobs` |
| 9 | Environment variables | Settings written on a sticky note that every program can read | `echo $HOME`, `export DB_PASSWORD=...`, `env` |
| 10 | Package managers | Play Store for the terminal | `sudo apt update`, `sudo apt install python3-pip` |
| 11 | Networking basics | Calling a shop (`ping`), ordering from it (`curl`), going there in person (`ssh`) | `ping`, `curl`, `ssh user@host`, `scp file user@host:/path` |
| 12 | Shell scripting basics | A written checklist the computer follows step by step | `#!/bin/bash`, variables, `if`, `for`, `$1` |

## Syntax cheat sheet (preview)

```bash
pwd                          # print where you are
ls -la                       # list everything, with details and hidden files
cd learning/06_http          # go into a folder (cd .. = go up one level)
mkdir -p logs/2025           # make a folder (and its parents)
cp main.py main_backup.py    # copy a file
mv old.txt new.txt           # rename or move
rm -r old_folder             # delete a folder and everything in it (no Recycle Bin!)
tail -f app.log              # watch a log file grow, live (Ctrl+C to stop)
grep -rn "password" .        # find a word in every file, with line numbers
ls *.py | wc -l              # pipe: count the .py files
python app.py > out.txt 2>&1 # save normal output AND errors in a file
chmod +x deploy.sh           # make a script runnable
```

### Read a permission line

```text
-rwxr-xr-- 1 priya staff 1024 Dec 13 deploy.sh
 |  |  |
 |  |  +-- others: r-- (read only)
 |  +----- group:  r-x (read and run)
 +-------- owner:  rwx (read, write, run)        r=4 w=2 x=1 -> 754
```

## Practice

Lessons are created one subtopic at a time when you reach this topic: type
`/teach-lesson` in Claude Code. All commands can be practised in **Git Bash** on this
computer; for a real Linux experience install WSL (`wsl --install` in an admin
PowerShell).

Warm-up questions to think about now (write answers in
`learning/08_linux/my_solutions/warmup.md`):

1. In Git Bash, run `pwd` and `ls` inside this repo. How is the path different from
   the Windows path `C:\Users\...`?
2. You ran `git log` in Topic 4 and it showed a long list you scrolled with the
   arrow keys and left with `q`. Which Linux program was that (subtopic 4)?
3. Why is `rm -r` more dangerous than pressing Delete in Windows Explorer?
4. Your Python program prints 10,000 lines. How could you see only the lines that
   contain the word `ERROR`?

## Final projects

1. **Log detective** - write a Python script that writes a fake web server log
   (`app.log`, 1000 lines with random status codes). Then, using only commands,
   answer: how many requests failed with 500? Which URL was asked for most? (`grep`,
   `cut`, `sort`, `uniq -c`, `head`).
2. **Backup script** - `learning/shop_project/backup.sh` copies `learning/shop_project/`
   into `backups/<today's date>/`, saves the database with `mysqldump learning_shop`,
   keeps only the last 5 backups, and prints what it did.
3. **Deploy rehearsal** - in WSL, clone this repo, create a virtual environment,
   install `requests`, and run the HTTP lessons from `06_http/` using only the
   terminal. Write every command you used in a `DEPLOY.md`.
