
from unittest.mock import patch

from pr_describer.services.git_service import get_changed_files
from pr_describer.services.git_service import get_diff


@patch("pr_describer.services.git_service.subprocess.run")
def test_get_changed_files(mock_run):
  mock_run.return_value.stdout = "main.py\nREADME.md\n"

  result = get_changed_files("main", "feature")

  assert result == ["main.py", "README.md"]

@patch("pr_describer.services.git_service.subprocess.run")
def test_get_changed_files_returns_empty_list(mock_run):
    mock_run.return_value.stdout = ""

    result = get_changed_files("main", "feature")

    assert result == []

@patch("pr_describer.services.git_service.subprocess.run")
def test_get_diff(mock_run):
    expected_diff = """
    +def login():
    +    return True
    """

    mock_run.return_value.stdout = expected_diff

    result = get_diff("main", "feature")

    assert result == expected_diff