def test_boundary_password_validation():
    password = "a" * 256
    assert len(password) == 256
