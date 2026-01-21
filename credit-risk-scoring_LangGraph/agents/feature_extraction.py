from schemas.state_schema import FeatureSet

def extract_features(state_manager, doc_id: str, features: dict):
    feature_set = FeatureSet(doc_id=doc_id, features=features, extracted_by="FeatureExtractionAgent")
    state_manager.update_state('features', feature_set)