import re
import json
from typing import Dict, List, Any, Tuple

class SemanticEvaluator:
    def __init__(self, glossary_path: str):
        with open(glossary_path, "r", encoding="utf-8") as f:
            self.glossary = json.load(f)
        self.categories = self.glossary["categorias"]
        self.rules = self.glossary["reglas_evaluacion"]
        
        # Valid simulation benchmark numbers to verify numeric evidence
        self.valid_numbers = [
            12000, 19200, 420, 4800, 4896, 185, 74, 31, 14, 1.6, 3.5, 2.0, # Facebook
            18500, 31450, 1110, 3200, 3440, 320, 142, 68, 32, 1.7, 6.0, 7.5, # Instagram
            28000, 44800, 1960, 1500, 1710, 95, 41, 18, 7, 1.6, 7.0, 14.0, # TikTok
            58500, 95450, 3490, 9500, 10046, 600, 257, 117, 53, # Totals
            14200, 5600, 2100, 11800, 4300, 18500, # Competitors
            100, 60, 40, 30, 25, 20, 15, 10 # Common budget / percentages
        ]

    def _extract_numbers(self, text: str) -> List[float]:
        # Extract potential decimal and integer numbers from text
        clean = text.replace(".", "").replace(",", ".")
        # standard matches
        matches = re.findall(r"\b\d+(?:\.\d+)?\b", text)
        results = []
        for m in matches:
            try:
                # normalize if it used dots for thousands
                val = float(m.replace(",", "."))
                results.append(val)
            except ValueError:
                pass
        return results

    def is_gibberish_or_irrelevant(self, text: str) -> bool:
        trimmed = text.strip()
        if len(trimmed) < 15:
            return True
        words = re.findall(r"\b\w+\b", trimmed.lower())
        if len(words) < 4:
            return True
        
        # Check repetitive character patterns like 'asdf', 'aaaa', etc.
        unique_chars = len(set(trimmed.lower().replace(" ", "")))
        if unique_chars < 6 and len(trimmed) > 20:
            return True
            
        # Check keyword spam (e.g. single word > 25% of total words)
        word_counts = {}
        for w in words:
            word_counts[w] = word_counts.get(w, 0) + 1
        max_rep = max(word_counts.values()) if word_counts else 0
        if max_rep / len(words) > 0.28 and len(words) > 8:
            return True
            
        # Check presence of standard marketing/analytical Spanish vocabulary
        matches_any_term = False
        for cat, data in self.categories.items():
            for syn in data["sinonimos"]:
                if syn in trimmed.lower():
                    matches_any_term = True
                    break
            if matches_any_term:
                break
                
        # If text has zero analytical terms and is lengthy, it's flagged as irrelevant
        return not matches_any_term

    def evaluate_component_response(
        self, 
        text: str, 
        expected_category: str = None, 
        require_numeric: bool = True
    ) -> Dict[str, Any]:
        result = {
            "puntuacion_pct": 0.0,
            "conceptos_tecnicos": 0.0,
            "indicadores_pertinentes": 0.0,
            "evidencia_numerica": 0.0,
            "interpretacion_coherente": 0.0,
            "decision_fundamentada": 0.0,
            "requiere_revision_docente": False,
            "observaciones": []
        }

        if self.is_gibberish_or_irrelevant(text):
            result["observaciones"].append("Texto irrelevante, repetitivo o carente de terminología analítica.")
            return result

        words = re.findall(r"\b\w+\b", text.lower())
        word_count = len(words)
        
        # 1. Conceptos Técnicos (15%)
        found_categories = set()
        for cat, data in self.categories.items():
            for syn in data["sinonimos"]:
                if syn in text.lower():
                    found_categories.add(cat)
                    break
        
        if len(found_categories) >= 2:
            result["conceptos_tecnicos"] = 0.15
        elif len(found_categories) == 1:
            result["conceptos_tecnicos"] = 0.08
        else:
            result["conceptos_tecnicos"] = 0.0

        # 2. Indicadores Pertinentes (20%)
        if expected_category and expected_category in found_categories:
            result["indicadores_pertinentes"] = 0.20
        elif len(found_categories) >= 2:
            result["indicadores_pertinentes"] = 0.15
        elif len(found_categories) == 1:
            result["indicadores_pertinentes"] = 0.10
        else:
            result["indicadores_pertinentes"] = 0.0

        # 3. Evidencia Numérica Verificable (25%)
        numbers = self._extract_numbers(text)
        has_real_number = False
        if require_numeric:
            for num in numbers:
                # check if close to any valid simulation number
                for v in self.valid_numbers:
                    if abs(num - v) < 0.1 or (v > 100 and abs(num - v) / v < 0.05):
                        has_real_number = True
                        break
                if has_real_number:
                    break

            if has_real_number:
                result["evidencia_numerica"] = 0.25
            elif len(numbers) > 0:
                # Numbers present but invented / unverified
                result["evidencia_numerica"] = 0.05
                result["observaciones"].append("Contiene cifras numéricas que no coinciden con los registros de la base.")
            else:
                result["evidencia_numerica"] = 0.0
                result["observaciones"].append("No presenta evidencia numérica verificable.")
        else:
            result["evidencia_numerica"] = 0.25

        # 4. Interpretación Coherente (25%)
        # Requires reasoning connectors (porque, debido a, revela, comparado con, por lo tanto, etc.)
        reasoning_connectors = [
            "porque", "debido a", "revela", "demuestra", "comparado con", "en contraste",
            "por lo tanto", "sin embargo", "mientras que", "refleja", "evidencia", "lo que indica"
        ]
        has_connector = any(c in text.lower() for c in reasoning_connectors)
        if has_connector and word_count >= 20:
            result["interpretacion_coherente"] = 0.25
        elif word_count >= 15:
            result["interpretacion_coherente"] = 0.12
            result["requiere_revision_docente"] = True
        else:
            result["interpretacion_coherente"] = 0.05

        # 5. Decisión Fundamentada (15%)
        action_verbs = [
            "priorizar", "optimizar", "migrar", "invertir", "reasignar", "focalizar",
            "implementar", "estrategia", "meta", "ajustar", "reducir", "incrementar"
        ]
        has_action = any(v in text.lower() for v in action_verbs)
        if has_action:
            result["decision_fundamentada"] = 0.15
        elif word_count >= 20:
            result["decision_fundamentada"] = 0.08
        else:
            result["decision_fundamentada"] = 0.0

        total = (
            result["conceptos_tecnicos"] +
            result["indicadores_pertinentes"] +
            result["evidencia_numerica"] +
            result["interpretacion_coherente"] +
            result["decision_fundamentada"]
        )
        result["puntuacion_pct"] = round(min(1.0, total), 2)
        
        # If score is in ambiguous middle zone, flag for teacher
        if 0.35 <= result["puntuacion_pct"] <= 0.70:
            result["requiere_revision_docente"] = True

        return result
