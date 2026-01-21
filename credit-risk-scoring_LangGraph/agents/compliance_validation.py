from schemas.state_schema import ComplianceStatus

def validate_compliance(state_manager, doc_id: str, status: str):
    compliance = ComplianceStatus(doc_id=doc_id, status=status, validated_by="ComplianceAgent")
    state_manager.update_state('compliance', compliance)