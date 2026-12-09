
import argparse
import os

from pr_describer.services.git_service import get_diff
from pr_describer.services.ai_service import generate_pr_description
from pr_describer.services.github_service import update_pr_description


def main():
    parser = argparse.ArgumentParser(
        description="Generate a GitHub PR description using Gemini."
    )

    parser.add_argument("base_branch", help="Base branch name")
    parser.add_argument("head_branch", help="Head branch name")
    parser.add_argument(
    "pr_number",
    type=int,
    help="GitHub Pull Request number"
  )
    parser.add_argument("owner", help="GitHub repository owner")
    parser.add_argument("repo_name", help="GitHub repository name")

    args = parser.parse_args()
    github_token = os.getenv("GITHUB_TOKEN")

    if not github_token:
        raise ValueError("GITHUB_TOKEN is missing")

    diff = get_diff(args.base_branch, args.head_branch)

    print("Generating PR description...\n")
    description = generate_pr_description(diff)
    print("Generated PR Description:\n")

    update_pr_description(
        token=github_token,
        owner=args.owner,
        repo_name=args.repo_name,
        pr_number=args.pr_number,
        description=description,
    )

    print("GitHub PR description updated successfully!")  
    print(description)


if __name__ == "__main__":
    main()
