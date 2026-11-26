import math
from typing import Dict, List, Any, Optional

class NumericEvaluator:
    def __init__(self, data_path: str):
        import json
        with open(data_path, "r", encoding="utf-8") as f:
            self.social_data = json.load(f)
        self.reference_anomalies = {
            a["id"]: a for a in self.social_data["anomalias_referencia_docente"]
        }
        self.legitimate_controls = {
            c["id"]: c for c in self.social_data["casos_legitimos_control"]
        }

    def evaluate_audit_log_entry(
        self,
        record_id: str,
        variable: str,
        original_value: Any,
        problem_desc: str,
        evidence_text: str,
        corrected_value: Any,
        procedure_text: str,
        impact_text: str
    ) -> Dict[str, Any]:
        """
        Evaluates a manual cleaning entry from the student's Bitácora de Depuración.
        """
        result = {
            "valido": False,
            "puntos_asignados": 0.0,
            "max_puntos": 0.25, # Each of 6 anomalies can give up to 0.25 pts (total 1.5 pts for cleaning)
            "es_anomalia_real": False,
            "es_falso_positivo": False,
            "procedimiento_valido": False,
            "observaciones": []
        }

        # Check if student falsely flagged a legitimate outlier
        if record_id in self.legitimate_controls:
            result["es_falso_positivo"] = True
            result["puntos_asignados"] = -0.15 # Penalty for altering clean data without proof
            result["observaciones"].append(
                f"Penalización: {record_id} es un registro legítimo y coherente. No debe alterarse."
            )
            return result

        # Check if record actually has an intentional anomaly
        if record_id not in self.reference_anomalies:
            result["observaciones"].append(f"El registro {record_id} no presenta anomalías verificables.")
            return result

        ref = self.reference_anomalies[record_id]
        result["es_anomalia_real"] = True

        # Check if target variable matches
        if variable.lower() not in ref["campo"].lower():
            result["observaciones"].append(f"El campo indicado '{variable}' no es donde radica la anomalía.")
            return result

        # Check evidence and procedure
        if len(evidence_text.strip()) < 15:
            result["observaciones"].append("La evidencia registrada es insuficiente (menos de 15 caracteres).")
            return result

        if len(procedure_text.strip()) < 15:
            result["observaciones"].append("El procedimiento registrado no explica el método de corrección.")
            return result

        result["procedimiento_valido"] = True

        # Check corrected value validity
        correct_val_score = 0.0
        try:
            val_float = float(corrected_value)
            if record_id == "FB_D07":
                # Real sum is 18
                if abs(val_float - 18) <= 1:
                    correct_val_score = 0.15
            elif record_id == "IG_D12":
                # Must be positive 4
                if val_float == 4:
                    correct_val_score = 0.15
            elif record_id == "TT_D19":
                # Impressions must be normalized (~1480-1500)
                if 1200 <= val_float <= 1800:
                    correct_val_score = 0.15
            elif record_id == "FB_D24":
                # WhatsApp clicks must be <= profile visits (e.g. 1-14)
                if 1 <= val_float <= 14:
                    correct_val_score = 0.15
            elif record_id == "IG_D21":
                # Link clicks restored to realistic range 8-15
                if 5 <= val_float <= 20:
                    correct_val_score = 0.15
            elif record_id == "TT_D28":
                # Correct temporal reconciliation ~1695
                if 1680 <= val_float <= 1720:
                    correct_val_score = 0.15
        except (ValueError, TypeError):
            result["observaciones"].append("El valor corregido no es un dato numérico válido.")

        total_pts = (0.10 if result["procedimiento_valido"] else 0.0) + correct_val_score
        result["puntos_asignados"] = round(total_pts, 2)
        result["valido"] = total_pts >= 0.20
        return result

    def evaluate_indicator_calculation(
        self,
        indicator_name: str,
        platform: str,
        numerator_var: str,
        denominator_var: str,
        formula_structure: str,
        student_result: float,
        unit: str,
        num_val: Optional[float] = None,
        den_val: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Validates an indicator calculation built by the student.
        """
        result = {
            "valido": False,
            "resultado_exacto": 0.0,
            "error_absoluto": 0.0,
            "puntaje_calculo": 0.0,
            "max_puntaje": 0.33, # 6 calculations * 0.33 = ~2.0 pts
            "mensaje": ""
        }

        # Expected official benchmarks for 30-day totals:
        benchmarks = {
            ("err_alcance", "facebook"): 3.50, # (420 / 12000) * 100
            ("err_alcance", "instagram"): 6.00, # (1110 / 18500) * 100
            ("err_alcance", "tiktok"): 7.00, # (1960 / 28000) * 100
            ("crecimiento_neto", "facebook"): 2.00, # (96 / 4800) * 100
            ("crecimiento_neto", "instagram"): 7.50, # (240 / 3200) * 100
            ("crecimiento_neto", "tiktok"): 14.00, # (210 / 1500) * 100
            ("frecuencia", "facebook"): 1.60, # 19200 / 12000
            ("frecuencia", "instagram"): 1.70, # 31450 / 18500
            ("frecuencia", "tiktok"): 1.60, # 44800 / 28000
            ("ctr_impresiones", "instagram"): 1.02, # (320 / 31450) * 100
            ("ctr_impresiones", "facebook"): 0.96, # (185 / 19200) * 100
            ("tasa_conversion_wsp", "instagram"): 22.54, # (32 pedidos / 142 wsp) * 100
            ("tasa_conversion_wsp", "facebook"): 18.92, # (14 pedidos / 74 wsp) * 100
        }

        # Normalize key
        norm_key = None
        ind_low = indicator_name.lower()
        if "err" in ind_low or "engagement por alcance" in ind_low:
            norm_key = "err_alcance"
        elif "crecimiento" in ind_low:
            norm_key = "crecimiento_neto"
        elif "frecuencia" in ind_low:
            norm_key = "frecuencia"
        elif "ctr" in ind_low or "clics" in ind_low:
            norm_key = "ctr_impresiones"
        elif "conversi" in ind_low:
            norm_key = "tasa_conversion_wsp"

        plat_low = platform.lower()
        target_pair = (norm_key, plat_low)

        if target_pair in benchmarks:
            expected = benchmarks[target_pair]
            err = abs(student_result - expected)
            result["resultado_exacto"] = expected
            result["error_absoluto"] = round(err, 4)

            # Allowed tolerance (+/- 0.15 for rounding)
            if err <= 0.15:
                result["valido"] = True
                result["puntaje_calculo"] = 0.33
                result["mensaje"] = f"Cálculo matemáticamente exacto para {platform} ({expected})."
            elif err <= 0.5:
                result["valido"] = True
                result["puntaje_calculo"] = 0.20
                result["mensaje"] = f"Cálculo aproximado con leve desviación de redondeo ({expected})."
            else:
                result["valido"] = False
                result["puntaje_calculo"] = 0.0
                result["mensaje"] = f"Resultado numérico erróneo (esperado ~{expected})."
        elif num_val and den_val and den_val != 0:
            # Custom formula verification
            if "100" in formula_structure:
                expected = (num_val / den_val) * 100
            else:
                expected = num_val / den_val
            err = abs(student_result - expected)
            result["resultado_exacto"] = round(expected, 4)
            result["error_absoluto"] = round(err, 4)
            if err <= 0.2:
                result["valido"] = True
                result["puntaje_calculo"] = 0.33
                result["mensaje"] = "Fórmula personalizada verificada y consistente."
            else:
                result["valido"] = False
                result["puntaje_calculo"] = 0.0
                result["mensaje"] = "El resultado no coincide con la fórmula aplicada a las variables elegidas."
        else:
            result["valido"] = False
            result["mensaje"] = "No se pudo verificar la coherencia matemática de la fórmula."

        return result
