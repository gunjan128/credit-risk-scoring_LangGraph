from schemas.state_schema import RiskScore

def calculate_risk(state_manager, doc_id: str, score: float):
    risk = RiskScore(doc_id=doc_id, score=score, calculated_by="RiskScoringAgent")
    state_manager.update_state('risk_scores', risk)