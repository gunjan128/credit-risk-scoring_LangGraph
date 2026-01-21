from schemas.state_schema import Document

def ingest_document(state_manager, doc_content: str, doc_id: str):
    doc = Document(doc_id=doc_id, content=doc_content)
    state_manager.update_state('documents', doc)