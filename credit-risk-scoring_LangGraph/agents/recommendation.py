from schemas.state_schema import Recommendation

def generate_recommendation(state_manager, doc_id: str, recs: list):
    recommendation = Recommendation(doc_id=doc_id, recommendations=recs, recommended_by="RecommendationAgent")
    state_manager.update_state('recommendations', recommendation)