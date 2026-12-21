---
name: start-lesson
description: Start work on a course lesson - read its material, create the branch and set up the lab folder. Use on /start-lesson <number>.
argument-hint: <lesson number>
disable-model-invocation: true
---

Start lesson $ARGUMENTS. If no lesson number was given, ask for it and stop.

1. Run `git status --short --branch`. If there are uncommitted changes, show them and ask what to do before continuing.
2. Compare local `main` with GitHub: `git rev-parse main` and `git ls-remote https://github.com/ey-engineering/ai-solution-architect.git refs/heads/main`. If they differ, give Evgeny the `git pull` command from the main checkout and wait.
3. Read everything in the lesson's material folder (see "Layout" in CLAUDE.md for its location, including from a worktree). If it is empty, ask for the material and stop.
4. Summarize the lesson and its lab task briefly, and list anything unclear.
5. Propose the branch name `feature/lesson-<number>-lab`. If that branch already exists, continue on it. Otherwise create it from `main` once Evgeny agrees.
6. Create `lesson-<number>-lab/` with a `README.md` that has the sections Task, How to run and What I learned. Fill in only the task, in your own words. Remove the folder's `.gitkeep` if there is one.
7. Propose a plan for the lab and wait for agreement before building it.

Do not copy the course's files or long passages from them into the repository.
