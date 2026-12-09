# PR Describer

Automatically generate meaningful GitHub Pull Request descriptions using Google's Gemini AI.

PR Describer analyzes the Git diff, generates a concise description of the changes, and updates the PR description automatically.

## Features

- Automatically analyzes PR changes.
- Generates descriptions using Gemini AI.
- Updates GitHub PR descriptions.
- Reusable GitHub Action for multiple repositories.

## Usage

Add the following workflow to your repository at `.github/workflows/pr-describer.yml`:

```yaml
name: Generate PR Description

on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write

jobs:
  generate-description:
    runs-on: ubuntu-latest
    steps:
      - name: Run PR Describer
        uses: prakharadgale/pr-describer@v1
        with:
          gemini-api-key: ${{ secrets.GEMINI_API_KEY }}
          github-token: ${{ github.token }}
          base-branch: ${{ github.event.pull_request.base.ref }}
          head-branch: ${{ github.event.pull_request.head.ref }}
          pr-number: ${{ github.event.pull_request.number }}
          repository-owner: ${{ github.repository_owner }}
          repository-name: ${{ github.event.repository.name }}
```

## Configuration

Before using the action, add the following repository secret:

| Secret | Description |
|---|---|
| `GEMINI_API_KEY` | Your Google Gemini API key |

The action uses GitHub's built-in token to update the pull request. Ensure the workflow has `pull-requests: write` permission.

## Tech Stack

- Python
- Gemini API
- OpenAI Python SDK
- PyGithub
- uv
- GitHub Actions

## License

MIT