from typing import List, Dict, Tuple
from sklearn.feature_extraction import FeatureHasher
from datetime import datetime
import numpy as np, re

class IngestionAgent:
    """Convierte logs crudos a vectores numéricos."""
    def __init__(self, n_features: int = 64):
        self.hasher = FeatureHasher(n_features=n_features, input_type='dict')

    def _hour(self, ts: str) -> int:
        for fmt in ("%Y-%m-%d %H:%M:%S","%Y-%m-%dT%H:%M:%S","%Y-%m-%dT%H:%M:%SZ"):
            try: return datetime.strptime(ts, fmt).hour
            except ValueError: pass
        return -1

    def _bucket_path(self, path: str) -> str:
        if not path: return "root"
        m = re.match(r"^/([^/?#]+)", path)
        return (m.group(1).lower() if m else "root")

    def transform(self, rows: List[Dict]) -> Tuple[np.ndarray, List[Dict]]:
        feats = []
        for r in rows:
            feats.append({
                "hour": self._hour(r.get("timestamp","")),
                "ip": r.get("ip",""),
                "user": r.get("user") or "anon",
                "method": (r.get("method") or "GET").upper(),
                "path_bucket": self._bucket_path(r.get("path") or "/"),
                "status_bucket": int(int(r.get("status") or 200)/100),
                "ua_bucket": (r.get("user_agent") or "other")[:30].lower(),
            })
        X = self.hasher.transform(feats).toarray()
        return X, rows

class DecisionAgent:
    """Con el score decide severidad y acción."""
    def decide(self, score: float, is_anomaly: bool):
        if not is_anomaly: return "low","none"
        if score < -0.2:   return "high","block"
        if score < -0.05:  return "medium","alert"
        return "low","none"
