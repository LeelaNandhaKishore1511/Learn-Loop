import numpy as np
from typing import Dict
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LocalEvaluator:
    """Offline evaluator using sentence transformers."""

    def __init__(self):
        """Initialize local model."""
        try:
            logger.info("Loading local sentence transformer...")
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Local evaluator ready")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            self.model = None

    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate semantic similarity."""
        if not self.model:
            return self._fallback_similarity(text1, text2)

        try:
            embeddings = self.model.encode([text1, text2])
            similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
            return float(similarity)
        except:
            return self._fallback_similarity(text1, text2)

    def _fallback_similarity(self, text1: str, text2: str) -> float:
        """Simple word overlap similarity."""
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())

        if not words1 or not words2:
            return 0.0

        intersection = words1.intersection(words2)
        union = words1.union(words2)

        return len(intersection) / len(union) if union else 0.0

    def evaluate_locally(self, student_text: str, answer_key: str,
                         total_marks: int, keywords: list = None) -> Dict[str, any]:
        """Evaluate using local models."""
        logger.info("Starting local evaluation...")

        # Calculate similarity
        similarity = self.calculate_similarity(student_text, answer_key)

        # Length score
        length_ratio = len(student_text.split()) / max(len(answer_key.split()), 1)
        length_score = min(length_ratio, 1.0)

        # Keyword scoring
        keyword_score = 0.0
        missing_keywords = []
        covered_keywords = []

        if keywords:
            student_lower = student_text.lower()
            for keyword in keywords:
                if keyword.lower() in student_lower:
                    covered_keywords.append(keyword)
                else:
                    missing_keywords.append(keyword)

            keyword_score = len(covered_keywords) / len(keywords) if keywords else 0.0

            # Weighted score with keywords
            final_score = (similarity * 0.4 + length_score * 0.2 + keyword_score * 0.4) * total_marks
        else:
            # No keywords
            final_score = (similarity * 0.7 + length_score * 0.3) * total_marks

        final_score = min(round(final_score, 2), total_marks)

        # Generate feedback
        if similarity >= 0.8:
            feedback = "Excellent answer with strong content coverage."
        elif similarity >= 0.6:
            feedback = "Good answer but some key points could be expanded."
        elif similarity >= 0.4:
            feedback = "Average answer. More detail needed."
        else:
            feedback = "Needs significant improvement."

        # Add keyword feedback
        if keywords:
            if keyword_score >= 0.8:
                feedback += f" Great keyword coverage ({len(covered_keywords)}/{len(keywords)})."
            elif keyword_score >= 0.5:
                feedback += f" Moderate keyword coverage ({len(covered_keywords)}/{len(keywords)})."
            else:
                feedback += f" Low keyword coverage ({len(covered_keywords)}/{len(keywords)})."

        return {
            "similarity": round(similarity, 4),
            "final_score": final_score,
            "total_marks": total_marks,
            "percentage": round((final_score / total_marks) * 100, 2),
            "llm_feedback": feedback,
            "covered_points": f"Keywords found: {', '.join(covered_keywords)}" if covered_keywords else "Using similarity analysis",
            "missed_points": f"Missing: {', '.join(missing_keywords)}" if missing_keywords else "No keywords to check",
            "keyword_score": keyword_score if keywords else None,
            "keywords_checked": len(keywords) if keywords else 0
        }



def evaluate_locally(student_text: str, answer_key: str, total_marks: int, keywords: list = None) -> Dict:
    """Convenience function for local evaluation."""
    evaluator = LocalEvaluator()
    return evaluator.evaluate_locally(student_text, answer_key, total_marks, keywords)

