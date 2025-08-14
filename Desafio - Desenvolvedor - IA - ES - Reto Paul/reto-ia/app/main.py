from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from .agents import IngestionAgent, DecisionAgent
from .model import AnomalyModel

app = FastAPI(title="Anomaly Detection API", version="0.1.0")

class LogEntry(BaseModel):
    timestamp: str = Field(..., description="YYYY-MM-DD HH:MM:SS o ISO8601")
    ip: str
    user: Optional[str] = None
    method: Optional[str] = None
    path: Optional[str] = None
    status: Optional[int] = None
    user_agent: Optional[str] = None

class AnalyzeRequest(BaseModel):
    records: List[LogEntry]

class AnalyzeResult(BaseModel):
    index: int
    anomaly_score: float
    is_anomaly: bool
    severity: str
    suggested_action: str

class AnalyzeResponse(BaseModel):
    threat: bool
    summary: Dict[str, Any]
    results: List[AnalyzeResult]

ingestor = IngestionAgent()
decider = DecisionAgent()
model = AnomalyModel()  # carga models/isoforest.joblib si existe

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze", response_model=AnalyzeResponse)
def analyze(payload: AnalyzeRequest):
    X, _ = ingestor.transform([r.dict() for r in payload.records])
    scores = model.score_samples(X)
    is_anom = (scores < model.threshold)
    sev_counts = {"low":0,"medium":0,"high":0}
    any_threat = False
    results: List[AnalyzeResult] = []
    for i, (s, a) in enumerate(zip(scores, is_anom)):
        sev, act = decider.decide(float(s), bool(a))
        sev_counts[sev] += 1
        any_threat |= (act in ("alert","block"))
        results.append(AnalyzeResult(
            index=i, anomaly_score=float(s), is_anomaly=bool(a),
            severity=sev, suggested_action=act
        ))
    return AnalyzeResponse(
        threat=any_threat,
        summary={"total": len(results), "by_severity": sev_counts,
                 "threshold": model.threshold, "model": model.info()},
        results=results
    )
