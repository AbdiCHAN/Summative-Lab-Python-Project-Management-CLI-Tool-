import subprocess
import sys

def test_add_user_cli():
    result = subprocess.run(
        [sys.executable, "main.py", "add-user", "--name", "TestUser", "--email", "test@email.com"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "User TestUser created successfully!" in result.stdout


def test_list_users_cli():
    result = subprocess.run(
        [sys.executable, "main.py", "list-users"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0