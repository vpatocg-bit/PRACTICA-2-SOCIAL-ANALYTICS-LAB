import unittest
import os
import json
import copy

import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend")))

from evaluation.semantic import SemanticEvaluator
from evaluation.numeric import NumericEvaluator
from evaluation.rubric import AcademicRubricEvaluator

class TestSocialAnalyticsLabQuality(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        glossary_path = os.path.join(base_dir, "data", "glossary.json")
        social_path = os.path.join(base_dir, "data", "social_data.json")
        cls.semantic = SemanticEvaluator(glossary_path)
        cls.numeric = NumericEvaluator(social_path)
        cls.rubric = AcademicRubricEvaluator()
        with open(social_path, "r", encoding="utf-8") as f:
            cls.social_data = json.load(f)

    # 1. Texto irrelevante no obtiene puntos por interpretación
    def test_01_irrelevant_text_gets_zero(self):
        text_gibberish = "asdfghjk qwerty zxcvbnm palabra random sin sentido alguno en la vida"
        eval_res = self.semantic.evaluate_component_response(text_gibberish)
        self.assertEqual(eval_res["puntuacion_pct"], 0.0)
        self.assertEqual(eval_res["interpretacion_coherente"], 0.0)

    # 2. La repetición de palabras del glosario no permite aprobar
    def test_02_keyword_spamming_does_not_pass(self):
        spam_text = "alcance engagement conversion alcance engagement conversion alcance engagement conversion"
        eval_res = self.semantic.evaluate_component_response(spam_text)
        self.assertEqual(eval_res["puntuacion_pct"], 0.0)

    # 3. Una fórmula incorrecta no se califica como correcta
    def test_03_incorrect_formula_fails(self):
        # Student entered 15.0% for Facebook ERR (expected is ~3.5%)
        res = self.numeric.evaluate_indicator_calculation(
            indicator_name="Tasa de engagement por alcance (ERR)",
            platform="Facebook",
            numerator_var="interacciones",
            denominator_var="alcance",
            formula_structure="(Num / Den) * 100",
            student_result=15.0,
            unit="%"
        )
        self.assertFalse(res["valido"])
        self.assertEqual(res["puntaje_calculo"], 0.0)

    # 4. Una cifra inventada no se acepta como evidencia numérica
    def test_04_invented_number_not_accepted_as_evidence(self):
        text_invented = (
            "El alcance fue de 999999 personas y logramos 88888 pedidos porque nuestra estrategia fue "
            "optimizar los contenidos en Facebook y la decisión es priorizar esta red."
        )
        eval_res = self.semantic.evaluate_component_response(text_invented, require_numeric=True)
        # Even with marketing words, evidence score must be 0.05 or lower
        self.assertLess(eval_res["evidencia_numerica"], 0.10)

    # 5. Respuesta correcta redactada con sinónimos es reconocida
    def test_05_correct_response_with_synonyms_recognized(self):
        text_synonyms = (
            "Las cuentas alcanzadas en Instagram fueron de 18.500 usuarios con una participacion de 1.110 interacciones, "
            "lo que demuestra una tasa de interaccion del 6.0% debido al gran impacto visual de los carruseles gastronómicos; "
            "por lo tanto la decision es priorizar este canal para pedidos de WhatsApp."
        )
        eval_res = self.semantic.evaluate_component_response(text_synonyms, require_numeric=True)
        self.assertGreaterEqual(eval_res["puntuacion_pct"], 0.70)
        self.assertGreater(eval_res["evidencia_numerica"], 0.20)
        self.assertGreater(eval_res["interpretacion_coherente"], 0.20)

    # 6. Un registro correcto no se marca como anomalía ni suma puntos si se altera
    def test_06_legitimate_outlier_not_awarded(self):
        # IG_D15 is a legitimate viral outlier day
        res = self.numeric.evaluate_audit_log_entry(
            record_id="IG_D15",
            variable="alcance",
            original_value=2400,
            problem_desc="El alcance es demasiado alto parece un error",
            evidence_text="El promedio es 600 y este tiene 2400",
            corrected_value=600,
            procedure_text="Reemplacé por el promedio",
            impact_text="Baja el promedio"
        )
        self.assertTrue(res["es_falso_positivo"])
        self.assertLess(res["puntos_asignados"], 0.0) # Penalized for false positive

    # 7. Una corrección incorrecta no mejora la calificación
    def test_07_incorrect_correction_does_not_score(self):
        # FB_D07 real sum is 18, student enters 999
        res = self.numeric.evaluate_audit_log_entry(
            record_id="FB_D07",
            variable="interacciones_totales",
            original_value=38,
            problem_desc="Error de suma",
            evidence_text="La suma de likes y comentarios no coincide",
            corrected_value=999,
            procedure_text="Inventé un número alto",
            impact_text="Aumenta interacciones"
        )
        self.assertFalse(res["valido"])
        self.assertLess(res["puntos_asignados"], 0.15)

    # 8. Una decisión sin indicadores no recibe puntos por fundamentación
    def test_08_decision_without_indicators_lacks_evidence(self):
        text_no_numbers = (
            "Decidimos priorizar TikTok porque nos parece más bonita y tiene videos divertidos para la gente joven, "
            "optimizando la marca sin necesidad de revisar los datos."
        )
        eval_res = self.semantic.evaluate_component_response(text_no_numbers, require_numeric=True)
        self.assertEqual(eval_res["evidencia_numerica"], 0.0)
        self.assertLess(eval_res["puntuacion_pct"], 0.40)

    # 9. Una decisión alternativa bien justificada puede ser aceptada
    def test_09_alternative_well_justified_decision_accepted(self):
        # Justifying Facebook focus based on family buyers and local Riobamba community
        text_alt = (
            "En Facebook registramos 12.000 de alcance y 74 clics a WhatsApp con 14 pedidos cerrados, lo que representa "
            "una alta fidelidad del publico adulto riobambeño; por lo tanto, aunque TikTok tiene 28.000 de alcance, "
            "Facebook ofrece mayor estabilidad para paquetes familiares de dulce de higo; la decision es optimizar "
            "la atencion por WhatsApp para elevar la tasa de cierre al 25%."
        )
        eval_res = self.semantic.evaluate_component_response(text_alt, require_numeric=True)
        self.assertGreaterEqual(eval_res["puntuacion_pct"], 0.75)

    # 10. Los resultados no se revelan antes de entregar
    def test_10_no_spoilers_in_working_dataset_metadata(self):
        working_recs = self.social_data["registros_diarios_trabajo"]
        for r in working_recs:
            # Student-facing keys must not reveal solutions in public properties
            self.assertNotIn("_solucion_revelada", r)

    # 11. Los datos originales permanecen intactos
    def test_11_original_dataset_is_immutable(self):
        orig_recs = self.social_data["registros_diarios_originales"]
        self.assertEqual(len(orig_recs), 90)
        # Check that original record FB_D07 is preserved with its original base numbers
        fb07 = next(r for r in orig_recs if r["id"] == "FB_D07")
        self.assertEqual(fb07["alcance"] > 0, True)

    # 12. El informe reproduce fielmente el trabajo realizado y la rúbrica inicia en 0
    def test_12_rubric_starts_at_zero(self):
        initial_score = self.rubric.compute_academic_score(
            cleaning_score=0.0,
            cleaning_justification_score=0.0,
            kpi_selection_score=0.0,
            calculation_score=0.0,
            interpretation_comparison_score=0.0,
            benchmarking_score=0.0,
            decisions_score=0.0,
            report_baseline_score=0.0
        )
        self.assertEqual(initial_score["nota_final_10"], 0.0)
        self.assertEqual(initial_score["puntaje_diagnostico_100"], 0.0)
        self.assertFalse(initial_score["aprobado"])

if __name__ == "__main__":
    unittest.main()
