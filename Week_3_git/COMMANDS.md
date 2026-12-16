# Command Guide

## 1. Create a repo and push with a README
```bash
mkdir git-learning-repo && cd git-learning-repo
git init -b main
git config user.name "Your Name"
git config user.email "you@example.com"

# add README.md, .gitignore, .env.example, src/ (see this folder)
git add .
git status                      # confirm .env is NOT listed
git commit -m "Initial commit: add README and .gitignore"

# create an EMPTY repo on github.com (no README), then:
git remote add origin https://github.com/<username>/git-learning-repo.git
git push -u origin main

# or with GitHub CLI:
gh repo create git-learning-repo --public --source=. --remote=origin --push
```

## 2. Work on a branch and open a PR
```bash
git switch -c feature/add-greeting
# edit files...
git add .
git commit -m "Add greeting feature"
git push -u origin feature/add-greeting

# open PR on GitHub (click "Compare & pull request") or:
gh pr create --title "Add greeting feature" --body "What and why"
```
After approval: **Merge** on GitHub, then clean up:
```bash
git switch main
git pull
git branch -d feature/add-greeting
```

## 3. Review a peer's PR
```bash
gh pr list
gh pr checkout 12               # test it locally (or use the git fetch way below)
# git fetch origin pull/12/head:pr-12 && git switch pr-12

gh pr diff 12
gh pr review 12 --comment -b "Looks good, small naming suggestion on line 8"
gh pr review 12 --approve
gh pr review 12 --request-changes -b "Please remove the hard-coded key"
```
Or on GitHub: **Files changed** -> click `+` on a line to comment -> **Review changes** -> Approve / Request changes.

## 4. Resolve a merge conflict
```bash
git switch feature/add-greeting
git fetch origin
git merge origin/main           # CONFLICT message appears

git status                      # shows "both modified" files
# open the file, fix text between <<<<<<<, =======, >>>>>>>
# delete the marker lines, keep the correct final content

git add src/app.py
git commit                      # or: git merge --continue
git push
```
Abort if needed: `git merge --abort`

### Practice: create a conflict on purpose
```bash
git switch -c branch-a
echo "Hello from A" > hello.txt && git add . && git commit -m "A"
git switch main
git switch -c branch-b
echo "Hello from B" > hello.txt && git add . && git commit -m "B"
git merge branch-a              # conflict in hello.txt -> resolve as above
```

## 5. .gitignore
```bash
echo ".env" >> .gitignore
git add .gitignore && git commit -m "Add .gitignore"

# if a file was already tracked:
git rm --cached .env
git commit -m "Stop tracking .env"

git check-ignore -v .env        # verify a file is ignored
```

## 6. Keep secrets out
```bash
cp .env.example .env            # real values go in .env only
git status                      # .env must not appear
git diff --cached               # review before every commit
```
If a secret was committed: **rotate the key first**, then (optional) clean history with
`git filter-repo` or BFG Repo-Cleaner and force-push.

## Handy extras
```bash
git log --oneline --graph --all
git diff
git restore <file>              # discard local changes
git stash / git stash pop
```
