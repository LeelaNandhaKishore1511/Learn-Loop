import os
import numpy as np
from typing import Dict
from openai import OpenAI
from sklearn.metrics.pairwise import cosine_similarity
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OpenAIEvaluator:
    """Main evaluation engine using OpenAI API."""

    def __init__(self):
        """Initialize OpenAI client."""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")

        self.client = OpenAI(api_key=api_key)
        logger.info("OpenAI evaluator initialized")

    def generate_embeddings(self, text: str) -> np.ndarray:
        """Generate embeddings using OpenAI."""
        try:
            response = self.client.embeddings.create(
                model="gpt-3.5-turbo",
                input=text
            )
            embedding = np.array(response.data[0].embedding)
            return embedding
        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            raise

    def calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate cosine similarity between two texts."""
        emb1 = self.generate_embeddings(text1)
        emb2 = self.generate_embeddings(text2)

        similarity = cosine_similarity(
            emb1.reshape(1, -1),
            emb2.reshape(1, -1)
        )[0][0]

        return float(similarity)

    def evaluate_with_gpt(self, student_text: str, answer_key: str,
                          total_marks: int) -> Dict[str, any]:
        """Evaluate answer using GPT-4."""
        prompt = f"""You are an expert exam evaluator. Evaluate the student's answer against the answer key.

ANSWER KEY:
{answer_key}

STUDENT'S ANSWER:
{student_text}

TOTAL MARKS: {total_marks}

Provide a detailed evaluation with:
1. Content relevance score (0-10)
2. Key points covered
3. Key points missed
4. Suggested marks out of {total_marks}
5. Brief feedback

Format:
RELEVANCE: [score]
COVERED: [points]
MISSED: [points]
MARKS: [marks]
FEEDBACK: [feedback]"""

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert exam evaluator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=800
            )

            result_text = response.choices[0].message.content
            return self._parse_gpt_response(result_text, total_marks)

        except Exception as e:
            logger.error(f"GPT evaluation failed: {e}")
            raise

    def _parse_gpt_response(self, response: str, total_marks: int) -> Dict:
        """Parse GPT response."""
        import re

        relevance_match = re.search(r'RELEVANCE:\s*(\d+(?:\.\d+)?)', response, re.IGNORECASE)
        relevance = float(relevance_match.group(1)) if relevance_match else 5.0

        marks_match = re.search(r'MARKS:\s*(\d+(?:\.\d+)?)', response, re.IGNORECASE)
        gpt_marks = float(marks_match.group(1)) if marks_match else total_marks * 0.5

        covered_match = re.search(r'COVERED:\s*(.+?)(?=MISSED:|MARKS:|FEEDBACK:|$)', response,
                                  re.IGNORECASE | re.DOTALL)
        covered = covered_match.group(1).strip() if covered_match else "N/A"

        missed_match = re.search(r'MISSED:\s*(.+?)(?=MARKS:|FEEDBACK:|$)', response, re.IGNORECASE | re.DOTALL)
        missed = missed_match.group(1).strip() if missed_match else "N/A"

        feedback_match = re.search(r'FEEDBACK:\s*(.+?)$', response, re.IGNORECASE | re.DOTALL)
        feedback = feedback_match.group(1).strip() if feedback_match else "Good effort"

        return {
            "relevance_score": relevance,
            "gpt_marks": min(gpt_marks, total_marks),
            "covered_points": covered,
            "missed_points": missed,
            "feedback": feedback
        }

    def evaluate_answer(self, student_text: str, answer_key: str,
                        total_marks: int) -> Dict[str, any]:
        """Complete evaluation pipeline."""
        logger.info("Starting complete evaluation...")

        # Calculate similarity
        similarity = self.calculate_similarity(student_text, answer_key)

        # GPT evaluation
        gpt_result = self.evaluate_with_gpt(student_text, answer_key, total_marks)

        # Combine scores
        similarity_marks = similarity * total_marks * 0.4
        gpt_marks = gpt_result['gpt_marks'] * 0.6

        final_marks = round(similarity_marks + gpt_marks, 2)
        final_marks = min(final_marks, total_marks)

        return {
            "similarity": round(similarity, 4),
            "similarity_marks": round(similarity_marks, 2),
            "gpt_marks": round(gpt_result['gpt_marks'], 2),
            "final_score": final_marks,
            "total_marks": total_marks,
            "percentage": round((final_marks / total_marks) * 100, 2),
            "llm_feedback": gpt_result['feedback'],
            "covered_points": gpt_result['covered_points'],
            "missed_points": gpt_result['missed_points'],
            "relevance_score": gpt_result['relevance_score']
        }


def evaluate_answer(student_text: str, answer_key: str, total_marks: int) -> Dict:
    """Convenience function for answer evaluation."""
    evaluator = OpenAIEvaluator()
    return evaluator.evaluate_answer(student_text, answer_key, total_marks)