
import StuManager as app_module


def test_allowed_excel_file():
    assert app_module.allowed_file("students.xls") is True


def test_allowed_uppercase_excel_file():
    assert app_module.allowed_file("students.XLS") is True


def test_reject_invalid_file():
    assert app_module.allowed_file("students.pdf") is False


def test_reject_file_without_extension():
    assert app_module.allowed_file("students") is False


def test_logout():
    app_module.app.config["TESTING"] = True

    client = app_module.app.test_client()

    with client.session_transaction() as session:
        session["username"] = "student01"
        session["role"] = "student"

    response = client.get("/logout")

    assert response.status_code == 302
    assert response.location.endswith("/login")

    with client.session_transaction() as session:
        assert "username" not in session
        assert "role" not in session
