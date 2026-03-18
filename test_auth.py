from auth import login

def test_login():
    # ❌ teste propositalmente errado
    assert login("admin", "123456") == False