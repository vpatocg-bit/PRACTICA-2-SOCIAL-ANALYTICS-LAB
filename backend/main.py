from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
import json
import os

from evaluation.semantic import SemanticEvaluator
from evaluation.numeric import NumericEvaluator
from evaluation.rubric import AcademicRubricEvaluator

app = FastAPI(
    title="SOCIAL ANALYTICS LAB API",
    description="Motor de evaluación analítica y auditoría para Práctica 2 de Redes Sociales",
    version="2.0.0"
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

glossary_path = os.path.join(DATA_DIR, "glossary.json")
social_path = os.path.join(DATA_DIR, "social_data.json")

semantic_eval = SemanticEvaluator(glossary_path)
numeric_eval = NumericEvaluator(social_path)
rubric_eval = AcademicRubricEvaluator()

class AuditEntryRequest(BaseModel):
    record_id: str
    variable: str
    original_value: Any
    problem_desc: str
    evidence_text: str
    corrected_value: Any
    procedure_text: str
    impact_text: str

class CalculationRequest(BaseModel):
    indicator_name: str
    platform: str
    numerator_var: str
    denominator_var: str
    formula_structure: str
    student_result: float
    unit: str
    num_val: Optional[float] = None
    den_val: Optional[float] = None

class SemanticRequest(BaseModel):
    text: str
    expected_category: Optional[str] = None
    require_numeric: bool = True

class TeacherOverrideRequest(BaseModel):
    pin: str
    overrides: Dict[str, float]

@app.get("/")
def read_root():
    return {
        "sistema": "SOCIAL ANALYTICS LAB",
        "asignatura": "Octavo Semestre de Marketing",
        "nivel": "Octavo Semestre de Marketing",
        "estado": "Activo"
    }

@app.get("/api/data/social")
def get_social_data():
    with open(social_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Return student-safe view (strip private teacher answers)
    return {
        "empresa": data["empresa"],
        "registros_diarios_originales": data["registros_diarios_originales"],
        "registros_diarios_trabajo": data["registros_diarios_trabajo"]
    }

@app.post("/api/evaluate/cleaning")
def evaluate_cleaning_entry(req: AuditEntryRequest):
    return numeric_eval.evaluate_audit_log_entry(
        record_id=req.record_id,
        variable=req.variable,
        original_value=req.original_value,
        problem_desc=req.problem_desc,
        evidence_text=req.evidence_text,
        corrected_value=req.corrected_value,
        procedure_text=req.procedure_text,
        impact_text=req.impact_text
    )

@app.post("/api/evaluate/calculation")
def evaluate_calculation(req: CalculationRequest):
    return numeric_eval.evaluate_indicator_calculation(
        indicator_name=req.indicator_name,
        platform=req.platform,
        numerator_var=req.numerator_var,
        denominator_var=req.denominator_var,
        formula_structure=req.formula_structure,
        student_result=req.student_result,
        unit=req.unit,
        num_val=req.num_val,
        den_val=req.den_val
    )

@app.post("/api/evaluate/semantic")
def evaluate_semantic(req: SemanticRequest):
    return semantic_eval.evaluate_component_response(
        text=req.text,
        expected_category=req.expected_category,
        require_numeric=req.require_numeric
    )

@app.post("/api/teacher/override")
def teacher_override(req: TeacherOverrideRequest):
    if req.pin != "1628":
        raise HTTPException(status_code=403, detail="PIN de seguridad incorrecto.")
    return {"status": "success", "mensaje": "Ajuste docente registrado correctamente."}
