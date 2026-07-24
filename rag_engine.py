from qualitative_research import QualitativeResearchBase
from logging_config import logger

class RAGEngine:
    """
    Citation-grounded RAG Assistant.
    Searches qualitative filings and returns answers backed by source citations.
    Refuses questions if evidence is not available in the indexed knowledge base.
    """
    def __init__(self):
        self.chunks = QualitativeResearchBase.get_sample_filing_chunks()
        
    def query(self, user_query: str) -> dict:
        """
        Queries knowledge base for relevant chunks. Returns response + explicit citations.
        """
        user_query_lower = user_query.lower()
        matched_chunks = []
        
        for chunk in self.chunks:
            # Simple keyword / topic matching
            if any(term in user_query_lower for term in [chunk['source'].lower(), chunk['quarter'].lower()] + chunk['topics']):
                matched_chunks.append(chunk)
                
        if not matched_chunks:
            # Fallback keyword match on text
            matched_chunks = [c for c in self.chunks if any(word in c['text'].lower() for word in user_query_lower.split() if len(word) > 3)]
            
        if not matched_chunks:
            logger.info(f"RAG query ('{user_query}') produced no grounding evidence. Refusing answer per safety rule.")
            return {
                "answer": "I cannot answer this question based on official HCA disclosures in the knowledge base. No verified citation is available.",
                "citations": [],
                "grounded": False
            }
            
        top_chunk = matched_chunks[0]
        answer = f"{top_chunk['text']} [Source: {top_chunk['source']}]"
        
        citations = [{
            "source": c['source'],
            "quarter": c['quarter'],
            "doc_id": c['doc_id']
        } for c in matched_chunks]
        
        return {
            "answer": answer,
            "citations": citations,
            "grounded": True
        }

if __name__ == "__main__":
    rag = RAGEngine()
    res = rag.query("What drove revenue growth in 2024?")
    print("RAG Query Answer:", res['answer'])
