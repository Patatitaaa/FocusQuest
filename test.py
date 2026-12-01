import unittest
from unittest.mock import patch
import tempfile
import os
from tareas import anadir_tarea, eliminar_tarea
from almacenamiento import cargar_tareas, guardar_tareas


class TestFocusQuest(unittest.TestCase):

    @patch("tareas.guardar_tareas")
    def test_anadir_tarea(self, guardar_falso):
        tareas = []

        resultado = anadir_tarea(tareas, "estudiar")

        self.assertEqual(resultado, "anadida")
        self.assertIn("estudiar", tareas)
        guardar_falso.assert_called_once_with(tareas)

    @patch("tareas.guardar_tareas")
    def test_tarea_duplicada(self, guardar_falso):
        tareas = ["estudiar"]

        resultado = anadir_tarea(tareas, "estudiar")

        self.assertEqual(resultado, "dupe")
        self.assertEqual(len(tareas), 1)
        guardar_falso.assert_not_called()

    @patch("tareas.guardar_tareas")
    def test_tarea_vacia(self, guardar_falso):
        tareas = []

        resultado = anadir_tarea(tareas, "")

        self.assertEqual(resultado, "vacía")
        self.assertEqual(tareas, [])
        guardar_falso.assert_not_called()

    @patch("tareas.guardar_tareas")
    def test_eliminar_existente(self, guardar_falso):
        tareas = ["estudiar", "programar"]

        resultado = eliminar_tarea(tareas, "estudiar")

        self.assertTrue(resultado)
        self.assertEqual(tareas, ["programar"])
        guardar_falso.assert_called_once_with(tareas)

    @patch("tareas.guardar_tareas")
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

            self.assertTrue(guardar_tareas(tareas, ruta))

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
    @patch("almacenamiento.open", side_effect=OSError("Error de escritura"))
    def test_error_guardar(self, abrir_falso):
        resultado = guardar_tareas(["estudiar"], "archivo.json")

        self.assertFalse(resultado)
    @patch("tareas.guardar_tareas", return_value=False)
    def test_error_al_anadir(self, guardar_falso):
        tareas = []

        resultado = anadir_tarea(tareas, "estudiar")

        self.assertEqual(resultado, "error")
        self.assertEqual(tareas, [])
        guardar_falso.assert_called_once_with(tareas)
    @patch("tareas.guardar_tareas", return_value=False)
    def test_error_al_eliminar(self, guardar_falso):
        tareas = ["estudiar", "programar"]

        resultado = eliminar_tarea(tareas, "estudiar")

        self.assertFalse(resultado)
        self.assertEqual(tareas, ["estudiar", "programar"])
        guardar_falso.assert_called_once()

if __name__ == "__main__":
    unittest.main()
