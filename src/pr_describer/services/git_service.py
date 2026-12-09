import subprocess


def get_changed_files(base_branch: str, head_branch: str) -> list[str]:
    result = subprocess.run(
      ["git", "diff", "--name-only", f"{base_branch}...{head_branch}"],
      capture_output=True,
      text=True,
      check=True,
    )

    return result.stdout.strip().splitlines()


def get_diff(base_branch: str, head_branch: str) -> str:
    result = subprocess.run(
        ["git", "diff", f"{base_branch}...{head_branch}"],
        capture_output=True,
        text=True,
        check=True,
    )

    return result.stdout


def get_diff_stats(base_branch: str, head_branch: str) -> str:
    result = subprocess.run(
        ["git", "diff", "--stat", f"{base_branch}...{head_branch}"],
        capture_output=True,
        text=True,
        check=True,
    )

    return result.stdout
