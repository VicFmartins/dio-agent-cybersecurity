import unittest

from labs.app import create_lab, login
from labs.vulnerable_app import login as vulnerable_login


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.db = create_lab()
        self.addCleanup(self.db.close)

    def test_valid(self):
        self.assertTrue(login(self.db, "aluno", "senha-ficticia"))

    def test_wrong_password(self):
        self.assertFalse(login(self.db, "aluno", "errada"))

    def test_unknown_user(self):
        self.assertFalse(login(self.db, "desconhecido", "senha-ficticia"))

    def test_special_character_is_data(self):
        self.assertFalse(login(self.db, "aluno'", "senha-ficticia"))

    def test_injection_changes_user_selection_only_in_vulnerable_version(self):
        # Bypass do nome de usuário; a senha fictícia válida ainda é necessária.
        payload = "inexistente' OR '1'='1' -- "
        self.assertTrue(vulnerable_login(self.db, payload, "senha-ficticia"))
        self.assertFalse(login(self.db, payload, "senha-ficticia"))

    def test_injection_does_not_bypass_password_check(self):
        payload = "inexistente' OR '1'='1' -- "
        self.assertFalse(vulnerable_login(self.db, payload, "errada"))
        self.assertFalse(login(self.db, payload, "errada"))

    def test_table_preserved(self):
        self.assertFalse(login(self.db, "'; DROP TABLE users; --", "errada"))
        count = self.db.execute("SELECT count(*) FROM users").fetchone()[0]
        self.assertEqual(count, 1)
        self.assertTrue(login(self.db, "aluno", "senha-ficticia"))


if __name__ == "__main__":
    unittest.main()
