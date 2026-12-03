#!/usr/bin/env bash
# Ouvre une PR depuis main, la mergue en squash et nettoie la branche.
# Usage : scripts/pr.sh "message de commit / titre de PR"
set -euo pipefail
msg="${1:?usage: scripts/pr.sh \"message\"}"
stashed=0
if [ -n "$(git status --porcelain)" ]; then
  git stash push -q -u -m "pr-tmp"; stashed=1
fi
git checkout -q main
git pull --rebase -q origin main
branch="chore/pr-$(date +%Y%m%d-%H%M%S)"
git checkout -q -b "$branch"
if [ "$stashed" = "1" ]; then git stash pop -q; fi
git add -A
if git diff --cached --quiet; then echo "rien à committer"; exit 0; fi
git commit -q -m "$msg"
git push -q -u origin "$branch"
gh pr create --base main --head "$branch" --title "$msg" \
  --body "Changement préparé via le workflow PR (branche, revue, merge)." >/dev/null
gh pr merge --squash --delete-branch "$branch" >/dev/null
git checkout -q main
git pull --rebase -q origin main
echo "PR mergée : $msg"
