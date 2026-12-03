<div align="center">

<img src="assets/banner.svg" alt="GitHub Greener: illustration of a contribution graph filled with shades of green" width="100%">

<br>

<img src="assets/badges.svg" alt="Python 3.9+, no dependencies, MIT license" width="530">

**A tiny Python script that fills the empty days on your contribution graph.**

[Quick start](#-quick-start) &nbsp;•&nbsp; [How it works](#-how-it-works) &nbsp;•&nbsp; [Troubleshooting](#-troubleshooting)

</div>

> [!WARNING]
> **Use at your own risk.** These commits do not represent real work. GitHub's [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) prohibit automated inauthentic activity, so do not use this to mislead anyone. It is meant for learning how git dates and the contribution graph work.

## ✨ Features

| | |
|---|---|
| 🎲 **Natural variation** | 1–5 commits per day, so some days are greener than others |
| 🔁 **Safe to re-run** | Each date has a fixed target, so commits don't keep piling up |
| 🛡️ **Asks first** | Nothing is committed or pushed until you type `y` |
| 📦 **Zero dependencies** | Just Python and Git |

## 🚀 Quick start

**1. Clone the tool**

```bash
git clone https://github.com/vaibhav-barman/github-greener.git
```

**2. Create a separate repo** on your GitHub account for the generated commits, and clone it next to the tool

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

**3. Run it**

```bash
python3 github-greener/github_greener.py
```

<details>
<summary><b>👀 Example session</b></summary>

```text
Your GitHub username: octo-example
Path to the local repo that will receive the commits: YOUR_REPO
Enter filename to modify (default 'data.txt'):
Committing as you@example.com (must be a verified email on your GitHub account)
Fetching 2026 contribution graph for octo-example...
120 empty days to fill, 0 earlier days to top up.
How many days to process? (1-120, default all): 2
Create 7 commits and push them? (y/N): y
[1/2] 2026-03-14: adding 4 commit(s)
[2/2] 2026-08-02: adding 3 commit(s)
```

</details>

## ⚙️ How it works

```mermaid
flowchart LR
    A[Read contribution<br>calendar] --> B[Find empty and<br>unfinished days]
    B --> C[Pick 1-5 commits<br>per day]
    C --> D{Confirm?}
    D -- y --> E[Backdated commits<br>and push]
    D -- N --> F[Nothing changes]
```

Commits are backdated with the `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE` environment variables. Only the current year is processed.

## 🩺 Troubleshooting

<details>
<summary><b>My commits aren't showing on the graph</b></summary>

- `git config user.email` must be a verified email on your GitHub account.
- Commits must be on the default branch of a repo that is not a fork.
- For a private repo, enable **Private contributions** on your profile.
- The graph can take up to 24 hours to update.

</details>

## 📄 License

Released under the [MIT License](LICENSE).
