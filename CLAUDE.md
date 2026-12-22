# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

Umbrella repository for Evgeny's AI Solutions Architect course: lesson analysis, research, labs and, at the end, a final project. It also serves as a reference for future AI solution architecture work.
Anything we agree on about how we work goes into this file and is committed to git.

## Layout

This repository is the `projects` folder inside the course folder:

```
solution-architects/       course folder, not in git
├── *.pdf                  syllabus and glossary
├── lesson-<number>/       material provided for each lesson
└── projects/              this repository
    └── lesson-<number>-lab/   everything for that lesson's lab
```

In a git worktree (`projects/.claude/worktrees/<name>/`), `../lesson-<number>/` does not resolve. Look in the parent folder of the main checkout instead; the first entry of `git worktree list` is the main checkout.

## Commands

There is no repository-wide build, lint or test setup. Each lab chooses its own tools, and its `README.md` holds the commands to run it, including how to run a single test if it has tests. Run them from that lab's folder.

## Sessions and branches

- `main` is the single source of truth. Never commit to it directly; every change goes through a branch and a pull request.
- Use one Claude session per lesson. Anything a later session needs goes into this file or the lab's `README.md`, not only in the chat.
- Work in the `projects` folder by default. Use a worktree only when two sessions need to edit at the same time.

Workflow for every piece of work:

1. Sync local `main` with GitHub, then create a new branch from it.
2. Make the changes and leave them uncommitted. Show Evgeny what changed and wait for the review.
3. Commit only after Evgeny approves. Then Evgeny pushes the branch.
4. Claude opens a pull request into `main` with `gh`. Evgeny reviews and merges it on GitHub; Claude never merges.
5. Sync local `main` again.
6. Keep using the same branch until the whole task is done, even if that takes several pull requests. After each merge, bring the updated `main` into the branch before continuing.
7. Delete the branch, locally and on GitHub, only when Evgeny confirms the task is finished.

Branch names:

- Never create a branch under `claude/`. Use `<type>/<short-description>`, where the type says what the work is: `task/`, `feature/`, `bugfix/` and so on. Example: `feature/lesson-1-lab`.
- If you are not sure what to name a branch, ask the project owner (Evgeny).
- The Claude app may start a worktree session on an automatically named `claude/` branch. Agree a name with Evgeny and rename the branch before the first commit.

## Project commands

Stored in `.claude/skills/`, so every session has them:

- `/start-lesson <number>`: read the lesson material, create the branch and set up the lab folder.
- `/open-pr`: check the pushed changes and open the pull request.
- `/finish-task`: verify the merge and sync, then clean up the branch.

## Working on a lesson

- Evgeny names the lesson number at the start of a conversation. If it is missing and the work depends on it, ask.
- Read the material in `../lesson-<number>/` first. If it is empty or not reachable, ask for the material.
- Put all lab work in `lesson-<number>-lab/`, with no zero padding (`lesson-1-lab`, `lesson-12-lab`). Create the folder if it does not exist.
- Keep each lab self-contained, with a short `README.md` covering the task, how to run it and what was learned.
- Research when the material is not enough or may be out of date, and cite sources.

## Lab engineering standards

- Write clean, high-quality code: small focused modules, clear names, type hints, tests for every module, and a linter and formatter that pass.
- Every lab has a `Makefile` with commands to start, stop and test everything (`make help` lists them).
- Everything runs in Docker: running, testing and viewing the results. The host needs only Docker and `make`.
- Implement only the lab itself. Skip booklet steps this repository already covers, such as `/init`.

## Git and GitHub

- Remote: `git@github.com:ey-engineering/ai-solution-architect.git`, default branch `main`, account `ey-engineering`.
- Commit with the GitHub noreply address set in this repository's local git config.
- The SSH key stays locked: do not add it to the ssh agent or keychain. For each git command that contacts GitHub (`push`, `pull`, `fetch`), Claude prepares everything and gives Evgeny the exact command. Evgeny runs it in the macOS Terminal and types the passphrase at the SSH prompt, then Claude verifies the result. Never ask for the passphrase in chat, and never store or log it. Local git commands do not need it.
- Push or sync a branch only after Evgeny has reviewed the changes and agreed. Claude shows what will be pushed and asks; Evgeny runs the push or sync, as described above.
- `gh` is signed in with a fine-grained token limited to this repository: pull requests read and write, code read-only. A 403 on merge or push is intended, so do not work around it. If the token expires, Evgeny creates a new one and signs in again; never ask for it in chat.
- Never force-push or overwrite history without Evgeny's approval.
- The repository is public. Never commit secrets, API keys, `.env` files or personal data, and do not copy in the course's own PDFs or booklets.

## Final project

Evgeny already has an idea. It will be defined later; do not start on it until asked.
