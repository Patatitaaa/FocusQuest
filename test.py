import unittest
from unittest.mock import patch
from main import anadir_tarea, eliminar_tarea
import tempfile
import os
from main import cargar_tareas, guardar_tareas


class TestFocusQuest(unittest.TestCase):

    @patch("main.guardar_tareas")
    def test_anadir_tarea(self, guardar_falso):
        tareas = []

        resultado = anadir_tarea(tareas, "estudiar")

        self.assertEqual(resultado, "anadida")
        self.assertIn("estudiar", tareas)
        guardar_falso.assert_called_once_with(tareas)

    @patch("main.guardar_tareas")
    def test_tarea_duplicada(self, guardar_falso):
        tareas = ["estudiar"]

        resultado = anadir_tarea(tareas, "estudiar")

        self.assertEqual(resultado, "dupe")
        self.assertEqual(len(tareas), 1)
        guardar_falso.assert_not_called()

    @patch("main.guardar_tareas")
    def test_tarea_vacia(self, guardar_falso):
        tareas = []

        resultado = anadir_tarea(tareas, "")

        self.assertEqual(resultado, "vacía")
        self.assertEqual(tareas, [])
        guardar_falso.assert_not_called()

    @patch("main.guardar_tareas")
    def test_eliminar_existente(self, guardar_falso):
        tareas = ["estudiar", "programar"]

        resultado = eliminar_tarea(tareas, "estudiar")

        self.assertTrue(resultado)
        self.assertEqual(tareas, ["programar"])
        guardar_falso.assert_called_once_with(tareas)

    @patch("main.guardar_tareas")
    def test_eliminar_inexistente(self, guardar_falso):
        tareas = ["estudiar"]

        resultado = eliminar_tarea(tareas, "dormir")

        self.assertFalse(resultado)
        self.assertEqual(tareas, ["estudiar"])
        guardar_falso.assert_not_called()

class TestPersistencia(unittest.TestCase):

    def test_guardar_y_cargar(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "prueba.json")

            tareas = ["estudiar", "programar"]

            guardar_tareas(tareas, ruta)
            resultado = cargar_tareas(ruta)

            self.assertEqual(resultado, tareas)

    def test_archivo_inexistente(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "inexistente.json")

            resultado = cargar_tareas(ruta)

            self.assertEqual(resultado, [])

    def test_json_corrupto(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "corrupto.json")

            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write("{esto no es JSON válido")

            resultado = cargar_tareas(ruta)

            self.assertEqual(resultado, [])

    def test_json_no_es_lista(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "incorrecto.json")

            with open(ruta, "w", encoding="utf-8") as archivo:
                archivo.write('{"tarea": "estudiar"}')

            resultado = cargar_tareas(ruta)

            self.assertEqual(resultado, [])


if __name__ == "__main__":
    unittest.main()
