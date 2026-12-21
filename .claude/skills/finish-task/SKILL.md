---
name: finish-task
description: Verify that a pull request is merged and synced, then clean up the branch. Use on /finish-task.
disable-model-invocation: true
---

Finish the current round of work.

1. Run `gh pr list --head <branch> --state all` and `git status --short`. If the latest pull request is not merged, or there are uncommitted changes, report it and stop.
2. Compare local `main` with GitHub: `git rev-parse main` and `git ls-remote https://github.com/ey-engineering/ai-solution-architect.git refs/heads/main`. If they differ, give Evgeny the `git pull` command for the main checkout and stop until it is done.
3. Check that everything is merged with `git log main..<branch>`. If it lists commits, show them and stop.
4. Ask whether the whole task is finished.
   - If not, bring `main` into the branch with `git merge --ff-only main` and continue on the same branch.
   - If it is, switch to `main`, delete the local branch with `git branch -d`, never `-D`, and give Evgeny the command to delete it on GitHub. In a worktree, `main` is checked out elsewhere, so explain that and ask before detaching HEAD.
