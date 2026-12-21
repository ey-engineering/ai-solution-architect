---
name: open-pr
description: Check the current branch and open a pull request into main with gh. Use on /open-pr, or after Evgeny has pushed a reviewed branch.
---

Open a pull request for the current branch.

1. Stop if the current branch is `main` or HEAD is detached, and explain why.
2. Run `git status --short`. If there are uncommitted changes, ask whether they belong in this pull request.
3. Review `git diff main...HEAD` for secrets, API keys, personal data, `.env` files and course material. If you find any, stop and report it. The repository is public.
4. Check that GitHub has the same commit: compare `git rev-parse HEAD` with `git ls-remote https://github.com/ey-engineering/ai-solution-architect.git refs/heads/<branch>`. If they differ, show what would be pushed, give Evgeny the exact push command and stop.
5. Run `gh pr list --head <branch> --state open`. If a pull request is already open, give its link instead of creating another.
6. Create it with `gh pr create --base main --head <branch> --title <title> --body-file <file>`. The title says what changes. The body says what changed, why, and how it was checked, including anything not checked. Write the body to a temporary file outside the repository.
7. Give Evgeny the link and say what to look at in the review.

Never merge the pull request. Evgeny does that.
