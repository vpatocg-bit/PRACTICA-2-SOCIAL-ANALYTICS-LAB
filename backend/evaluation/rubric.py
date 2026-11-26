from typing import Dict, List, Any

class AcademicRubricEvaluator:
    """
    Official 10.0-Point Academic Rubric for SOCIAL ANALYTICS LAB
    C1: Identificación y depuración de datos (1.5 pts)
    C2: Justificación de correcciones (1.0 pt)
    C3: Selección de KPI según objetivo (1.0 pt)
    C4: Cálculo de indicadores (2.0 pts)
    C5: Interpretación y comparación (2.0 pts)
    C6: Benchmarking competitivo (1.0 pt)
    C7: Decisiones estratégicas (1.0 pt)
    C8: Informe y línea base (0.5 pt)
    Total: 10.0 pts
    """
    CRITERIA_WEIGHTS = {
        "C1_depuracion_datos": 1.5,
        "C2_justificacion_correcciones": 1.0,
        "C3_seleccion_kpis": 1.0,
        "C4_calculo_indicadores": 2.0,
        "C5_interpretacion_comparaciones": 2.0,
        "C6_benchmarking_competitivo": 1.0,
        "C7_decisiones_estrategicas": 1.0,
        "C8_informe_linea_base": 0.5
    }

    def __init__(self):
        pass

    def compute_academic_score(
        self,
        cleaning_score: float, # 0.0 - 1.5
        cleaning_justification_score: float, # 0.0 - 1.0
        kpi_selection_score: float, # 0.0 - 1.0
        calculation_score: float, # 0.0 - 2.0
        interpretation_comparison_score: float, # 0.0 - 2.0
        benchmarking_score: float, # 0.0 - 1.0
        decisions_score: float, # 0.0 - 1.0
        report_baseline_score: float, # 0.0 - 0.5
        teacher_overrides: Dict[str, float] = None
    ) -> Dict[str, Any]:
        c1 = min(1.5, max(0.0, cleaning_score))
        c2 = min(1.0, max(0.0, cleaning_justification_score))
        c3 = min(1.0, max(0.0, kpi_selection_score))
        c4 = min(2.0, max(0.0, calculation_score))
        c5 = min(2.0, max(0.0, interpretation_comparison_score))
        c6 = min(1.0, max(0.0, benchmarking_score))
        c7 = min(1.0, max(0.0, decisions_score))
        c8 = min(0.5, max(0.0, report_baseline_score))

        breakdown = {
            "C1_depuracion_datos": round(c1, 2),
            "C2_justificacion_correcciones": round(c2, 2),
            "C3_seleccion_kpis": round(c3, 2),
            "C4_calculo_indicadores": round(c4, 2),
            "C5_interpretacion_comparaciones": round(c5, 2),
            "C6_benchmarking_competitivo": round(c6, 2),
            "C7_decisiones_estrategicas": round(c7, 2),
            "C8_informe_linea_base": round(c8, 2)
        }

        # Apply teacher manual adjustments if present
        is_overridden = False
        if teacher_overrides:
            for k, val in teacher_overrides.items():
                if k in breakdown and val is not None:
                    max_w = self.CRITERIA_WEIGHTS[k]
                    breakdown[k] = round(min(max_w, max(0.0, float(val))), 2)
                    is_overridden = True

        total = sum(breakdown.values())
        final_grade = round(min(10.0, max(0.0, total)), 1)

        # Diagnostic quality score out of 100 points
        diagnostic_100 = round((final_grade / 10.0) * 100, 1)

        return {
            "nota_final_10": final_grade,
            "puntaje_diagnostico_100": diagnostic_100,
            "estado": "Validado por Docente" if is_overridden else "Provisional (Sujeta a Revisión)",
            "aprobado": final_grade >= 7.0,
            "desglose_criterios": breakdown,
            "es_modificacion_docente": is_overridden
        }
