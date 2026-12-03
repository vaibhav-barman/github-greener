import os
import random
import re
import subprocess
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta


MESSAGE = "graph-greener!"
MIN_COMMITS, MAX_COMMITS = 1, 5


def get_empty_dates(username):
  year = datetime.now().year
  url = f"https://github.com/users/{username}/contributions?from={year}-01-01&to={year}-12-31"
  req = urllib.request.Request(
      url,
      headers={"User-Agent": "Mozilla/5.0", "X-Requested-With": "XMLHttpRequest"},
  )
  with urllib.request.urlopen(req, timeout=30) as response:
    html = response.read().decode("utf-8")

  # Read each calendar cell, so attribute order does not matter
  cells = {}
  for tag in re.findall(r"<(?:td|rect)\b[^>]*>", html):
    date = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
    level = re.search(r'data-level="(\d)"', tag)
    if date and level:
      cells[date.group(1)] = int(level.group(1))

  if not cells:
    raise RuntimeError("No calendar cells found. Check the username, or GitHub changed its HTML.")

  start = f"{year}-01-01"
  today = datetime.now().strftime("%Y-%m-%d")
  return sorted(d for d, lvl in cells.items() if lvl == 0 and start <= d <= today)


def git(repo_path, *args, env=None):
  result = subprocess.run(
      ["git", *args], cwd=repo_path, env=env, capture_output=True, text=True
  )
  if result.returncode != 0:
    error = (result.stderr or result.stdout).strip()
    raise RuntimeError(f"git {args[0]} failed:\n{error}")
  return result.stdout.strip()


def get_greener_counts(repo_path):
  """Greener commits already in this repo for the current year, per date."""
  out = git(
      repo_path, "log", "--all", "--fixed-strings", f"--grep={MESSAGE}",
      "--format=%ad", "--date=format:%Y-%m-%d",
  )
  year = str(datetime.now().year)
  return Counter(d for d in out.split() if d.startswith(year))


def target_for(date_str):
  # Random 1-5, but fixed per date, so re-running never keeps piling up commits
  return random.Random(date_str).randint(MIN_COMMITS, MAX_COMMITS)


def random_time(date_str):
  day = datetime.strptime(date_str, "%Y-%m-%d")
  when = day + timedelta(seconds=random.randint(9 * 3600, 21 * 3600))
  # Never create a commit in the future (matters for today)
  return min(when, datetime.now().replace(microsecond=0)).astimezone()


def make_commit(date, repo_path, filename, message=MESSAGE):
  with open(os.path.join(repo_path, filename), "a") as f:
    f.write(f"Commit at {date.isoformat()}\n")

  env = os.environ.copy()
  env["GIT_AUTHOR_DATE"] = date.isoformat()
  env["GIT_COMMITTER_DATE"] = date.isoformat()
  git(repo_path, "add", "--", filename)
  # "-- filename" keeps other staged files out of these commits
  git(repo_path, "commit", "-m", message, "--", filename, env=env)


def main():
  username = input("Your GitHub username: ").strip()
  repo_path = input("Path to the local repo that will receive the commits: ").strip()
  if not username or not repo_path:
    raise RuntimeError("Username and repo path are both required.")
  repo_path = os.path.expanduser(repo_path)
  filename = input("Enter filename to modify (default 'data.txt'): ").strip() or "data.txt"

  top = os.path.realpath(git(repo_path, "rev-parse", "--show-toplevel"))
  if os.path.realpath(__file__).startswith(top + os.sep):
    raise RuntimeError("Use a separate repo, not the one that holds this script.")
  email = git(repo_path, "config", "user.email")
  print(f"Committing as {email} (must be a verified email on your GitHub account)")

  print(f"Fetching {datetime.now().year} contribution graph for {username}...")
  empty_dates = get_empty_dates(username)
  done = get_greener_counts(repo_path)

  # Empty days, plus days from earlier runs that are still below their target
  plan = {}
  for d in sorted(set(empty_dates) | set(done)):
    missing = target_for(d) - done[d]
    if missing > 0:
      plan[d] = missing

  topups = sum(1 for d in plan if done[d])
  print(f"{len(plan) - topups} empty days to fill, {topups} earlier days to top up.")

  if not plan:
    print("Nothing to do!")
    return

  count_input = input(f"How many days to process? (1-{len(plan)}, default all): ").strip()
  if not count_input:
    count = len(plan)
  elif count_input.isdigit() and int(count_input) > 0:
    count = min(int(count_input), len(plan))
  else:
    print("Please enter a positive number.")
    return

  selected = sorted(random.sample(list(plan), count))
  total = sum(plan[d] for d in selected)
  if input(f"Create {total} commits and push them? (y/N): ").strip().lower() != "y":
    print("Cancelled. Nothing was changed.")
    return

  for i, date_str in enumerate(selected, 1):
    print(f"[{i}/{count}] {date_str}: adding {plan[date_str]} commit(s)")
    for when in sorted(random_time(date_str) for _ in range(plan[date_str])):
      make_commit(when, repo_path, filename)

  print("\nPushing commits to remote repository...")
  git(repo_path, "push", "-u", "origin", "HEAD")
  print("Done! The graph can take a while to update.")


if __name__ == "__main__":
  try:
    main()
  except (RuntimeError, OSError, urllib.error.URLError) as e:
    raise SystemExit(f"Error: {e}")
