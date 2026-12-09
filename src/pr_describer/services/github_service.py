from github import Auth, Github


def update_pr_description(
    token: str,
    owner: str,
    repo_name: str,
    pr_number: int,
    description: str,
) -> None:
    auth = Auth.Token(token)
    github = Github(auth=auth)

    repo = github.get_repo(f"{owner}/{repo_name}")
    pull_request = repo.get_pull(pr_number)

    pull_request.edit(body=description)

    github.close()