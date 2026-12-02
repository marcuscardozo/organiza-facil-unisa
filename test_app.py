import os
import tempfile
import unittest
import app as organizafacil


class OrganizaFacilTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_db = organizafacil.DATABASE
        organizafacil.DATABASE = os.path.join(self.temp_dir.name, "teste.db")
        organizafacil.init_db()
        organizafacil.app.config["TESTING"] = True
        self.client = organizafacil.app.test_client()

    def tearDown(self):
        organizafacil.DATABASE = self.original_db
        self.temp_dir.cleanup()

    def cadastrar(self, titulo="Trabalho WEB", descricao="Finalizar atividade", data="2026-12-10"):
        return self.client.post("/adicionar", data={
            "titulo": titulo, "descricao": descricao, "data_entrega": data
        }, follow_redirects=True)

    def test_cadastro_e_listagem(self):
        resposta = self.cadastrar()
        self.assertEqual(resposta.status_code, 200)
        self.assertIn(b"Trabalho WEB", resposta.data)
        self.assertIn(b"Pendente", resposta.data)

    def test_validacao_de_campos_vazios(self):
        resposta = self.cadastrar(titulo="   ")
        self.assertEqual(resposta.status_code, 200)
        self.assertIn("Informe o título".encode(), resposta.data)
        with organizafacil.get_db() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0], 0)

    def test_edicao(self):
        self.cadastrar()
        resposta = self.client.post("/editar/1", data={
            "titulo": "Trabalho atualizado",
            "descricao": "Descrição atualizada",
            "data_entrega": "2026-12-15"
        }, follow_redirects=True)
        self.assertEqual(resposta.status_code, 200)
        self.assertIn(b"Trabalho atualizado", resposta.data)

    def test_alteracao_status(self):
        self.cadastrar()
        resposta = self.client.post("/alternar-status/1", follow_redirects=True)
        self.assertEqual(resposta.status_code, 200)
        self.assertIn("Concluída".encode(), resposta.data)

    def test_exclusao(self):
        self.cadastrar()
        resposta = self.client.post("/excluir/1", follow_redirects=True)
        self.assertEqual(resposta.status_code, 200)
        self.assertNotIn(b"Trabalho WEB", resposta.data)
        with organizafacil.get_db() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
