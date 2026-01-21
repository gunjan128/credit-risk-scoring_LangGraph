from services.state_manager import StateManager
from agents import document_ingestion, feature_extraction, risk_scoring, compliance_validation, recommendation
import json
from datetime import datetime

# Initialize state manager
state_manager = StateManager()

# Step 1: Document ingestion
document_ingestion.ingest_document(state_manager, "Customer data for credit risk", "doc_001")

# Step 2: Feature extraction
features = {"income": 50000, "loan_amount": 20000, "credit_history": "good"}
feature_extraction.extract_features(state_manager, "doc_001", features)

# Step 3: Risk scoring
risk_scoring.calculate_risk(state_manager, "doc_001", score=0.2)

# Step 4: Compliance validation
compliance_validation.validate_compliance(state_manager, "doc_001", status="PASS")

# Step 5: Generate recommendation
recommendation.generate_recommendation(state_manager, "doc_001", ["Approve loan", "Set limit"])

# Final state
final_state = state_manager.get_state()

# Serialize datetime objects
print(json.dumps(final_state.model_dump(), indent=2, default=str))