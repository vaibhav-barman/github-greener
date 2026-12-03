# GitHub Greener

A small Python script that creates backdated git commits on empty days of your GitHub contribution graph. Each day gets a random 1-5 commits.

> **Use at your own risk.** These commits do not represent real work. GitHub's [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) prohibit automated inauthentic activity, so do not use this to mislead anyone. It is meant for learning how git dates and the contribution graph work.

## How it works

1. Reads your public contribution calendar for the current year.
2. Finds empty days, plus days from earlier runs that are below their target.
3. Creates commits using `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE`.
4. Pushes them to your repo.

Each date's target (1-5) is fixed, so running the script again does not keep adding commits.

## Requirements

- Python 3.9 or newer (standard library only)
- Git, with push access to your target repo

## Usage

1. Clone this tool:

   ```bash
   git clone https://github.com/vaibhav-barman/github-greener.git
   ```

2. Create a **separate** repo on your own GitHub account for the generated commits, and clone it next to the tool (replace `YOUR_USERNAME` and `YOUR_REPO`):

   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   ```

3. Run the script:

   ```bash
   python3 github-greener/github_greener.py
   ```

4. Enter your username, `YOUR_REPO` as the repo path, a filename (default `data.txt`) and the number of days. The script asks for confirmation before committing and pushing.

## Commits not showing?

- `git config user.email` must be a verified email on your GitHub account.
- Commits must be on the default branch of a repo that is not a fork.
- For a private repo, enable private contributions on your profile.
- The graph can take up to 24 hours to update.

## License

MIT