# Git & GitHub Practice Project

A small practice repository where I learned the everyday Git/GitHub workflow:
creating a repo, branching, pull requests, code review, merge conflicts, `.gitignore`, and keeping secrets safe.

## What I Learned

### 1. Creating a repo and pushing work
- `git init` creates a local repository; `git remote add origin <url>` links it to GitHub.
- The cycle is **edit -> `git add` -> `git commit` -> `git push`**.
- A good README explains what the project is, how to run it, and how to contribute.

### 2. Branches and Pull Requests (PRs)
- Never work directly on `main`. Create a branch per feature: `git switch -c feature/my-change`.
- Push the branch, then open a PR on GitHub so others can review before merging.
- Small PRs with clear titles and descriptions get reviewed faster.

### 3. Reviewing a peer's PR
- Read the diff in the **Files changed** tab; check logic, naming, tests, and leftover secrets/debug code.
- Leave line comments, then choose **Comment**, **Approve**, or **Request changes**.
- Be specific and kind: suggest, don't demand.
- Locally you can test it with `git fetch origin pull/<ID>/head:pr-<ID>` and `git switch pr-<ID>`.

### 4. Resolving a merge conflict
- Conflicts happen when two branches change the same lines.
- Git marks them in the file:
  ```
  <<<<<<< HEAD
  your version
  =======
  their version
  >>>>>>> other-branch
  ```
- Fix: edit the file to the final correct content, remove the markers, then `git add <file>` and `git commit` (or `git merge --continue`).
- Tip: `git pull` often and keep branches short-lived to reduce conflicts.

### 5. .gitignore
- Lists files Git should never track: dependencies (`node_modules/`, `venv/`), build output, OS/editor files, logs, and **secret files like `.env`**.
- It only affects *untracked* files. If a file was already committed, run `git rm --cached <file>`.

### 6. Keeping secrets out of the repo
- Never commit API keys, passwords, tokens, or private keys.
- Store them in a local `.env` (ignored) and commit only `.env.example` with fake placeholders.
- Load them from environment variables in code.
- If a secret is ever pushed: **revoke/rotate it immediately** (deleting the commit is not enough, since history and forks keep it).
- Use GitHub Secrets for CI/CD and consider tools like `git-secrets` or GitHub push protection.

## Project Structure
```
git-learning-repo/
├── README.md
├── COMMANDS.md
├── .gitignore
├── .env.example
└── src/
    └── app.py
```

## Running the Example
```bash
cp .env.example .env      # add your own values
python src/app.py
```

## Contributing
1. Fork/clone the repo
2. `git switch -c feature/your-feature`
3. Commit with clear messages
4. Push and open a Pull Request
