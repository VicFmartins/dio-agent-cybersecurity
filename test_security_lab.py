import unittest
from labs.app import create_lab, login

class LoginTests(unittest.TestCase):
    def setUp(self): self.db = create_lab()
    def tearDown(self): self.db.close()
    def test_valid(self): self.assertTrue(login(self.db, 'aluno', 'senha-ficticia'))
    def test_wrong_password(self): self.assertFalse(login(self.db, 'aluno', 'errada'))
    def test_unknown_user(self): self.assertFalse(login(self.db, 'desconhecido', 'senha-ficticia'))
    def test_special_character_is_data(self): self.assertFalse(login(self.db, "aluno'", 'senha-ficticia'))
    def test_table_preserved(self):
        login(self.db, "nome'", 'errada')
        self.assertEqual(self.db.execute('SELECT count(*) FROM users').fetchone()[0], 1)

if __name__ == '__main__': unittest.main()
