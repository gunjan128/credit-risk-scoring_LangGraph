from pydantic import BaseModel, Field
from typing import List, Dict, Any
from datetime import datetime
from uuid import uuid4

# Immutable Inputs
class Document(BaseModel):
    doc_id: str
    content: str
    ingestion_time: datetime = Field(default_factory=datetime.utcnow)

class FeatureSet(BaseModel):
    doc_id: str
    features: Dict[str, Any]
    extracted_by: str
    extraction_time: datetime = Field(default_factory=datetime.utcnow)

# Mutable Outputs
class RiskScore(BaseModel):
    doc_id: str
    score: float
    calculated_by: str
    calculation_time: datetime = Field(default_factory=datetime.utcnow)

class ComplianceStatus(BaseModel):
    doc_id: str
    status: str  # PASS / FAIL
    validated_by: str
    validation_time: datetime = Field(default_factory=datetime.utcnow)

class Recommendation(BaseModel):
    doc_id: str
    recommendations: List[str]
    recommended_by: str
    recommendation_time: datetime = Field(default_factory=datetime.utcnow)

# Full Agent State
class AgentState(BaseModel):
    documents: List[Document] = []
    features: List[FeatureSet] = []
    risk_scores: List[RiskScore] = []
    compliance: List[ComplianceStatus] = []
    recommendations: List[Recommendation] = []

    # versioning
    version: str = Field(default_factory=lambda: str(uuid4()))
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        arbitrary_types_allowed = True