from typing import Dict, Union
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def run_full_pipeline(
        file_bytes: bytes,
        file_type: str,
        answer_key: str,
        total_marks: int,
        use_openai: bool = True
) -> Dict[str, any]:
    """
    Complete evaluation pipeline orchestrator.

    Pipeline Steps:
    1. OCR extraction (AWS Textract)
    2. Text preprocessing
    3. Evaluation (OpenAI or Local)
    4. Return structured results

    Args:
        file_bytes: Image/PDF file bytes
        file_type: 'image' or 'pdf'
        answer_key: Correct answer text
        total_marks: Maximum marks for question
        use_openai: Whether to use OpenAI API (default: True)

    Returns:
        Complete evaluation results dictionary
    """
    logger.info("=" * 60)
    logger.info("STARTING FULL EVALUATION PIPELINE")
    logger.info("=" * 60)

    try:
        # Step 1: OCR Extraction
        logger.info("Step 1/4: OCR Text Extraction")

        if file_type == 'pdf':
            from backend.aws_textract_client import extract_text_from_pdf
            extracted_text = extract_text_from_pdf(file_bytes)
        else:
            from backend.aws_textract_client import extract_text_from_image
            extracted_text = extract_text_from_image(file_bytes)

        if not extracted_text or len(extracted_text.strip()) < 10:
            raise ValueError(
                "No text could be extracted from the file. Please ensure the image/PDF contains readable text.")

        logger.info(f"✓ Extracted {len(extracted_text)} characters")

        # Step 2: Text Preprocessing
        logger.info("Step 2/4: Text Preprocessing")

        from backend.text_processing import preprocess_text, clean_text

        preprocessed_student = preprocess_text(extracted_text)
        preprocessed_key = preprocess_text(answer_key)

        cleaned_student = clean_text(extracted_text)
        cleaned_key = clean_text(answer_key)

        logger.info("✓ Text preprocessing complete")

        # Step 3: Evaluation
        logger.info("Step 3/4: Answer Evaluation")

        if use_openai:
            try:
                from backend.evaluation_engine import evaluate_answer
                evaluation = evaluate_answer(
                    preprocessed_student,
                    preprocessed_key,
                    total_marks
                )
                logger.info("✓ OpenAI evaluation complete")
            except Exception as e:
                logger.warning(f"OpenAI evaluation failed: {e}")
                logger.info("Falling back to local evaluation...")

                from backend.llm_local_evaluator import evaluate_locally
                evaluation = evaluate_locally(
                    cleaned_student,
                    cleaned_key,
                    total_marks
                )
                evaluation['used_fallback'] = True
        else:
            from backend.llm_local_evaluator import evaluate_locally
            evaluation = evaluate_locally(
                cleaned_student,
                cleaned_key,
                total_marks
            )
            logger.info("✓ Local evaluation complete")

        # Step 4: Compile Results
        logger.info("Step 4/4: Compiling Results")

        result = {
            "success": True,
            "extracted_text": extracted_text,
            "preprocessed_text": preprocessed_student,
            "cleaned_text": cleaned_student,
            "answer_key_cleaned": cleaned_key,
            "evaluation": evaluation,
            "metadata": {
                "file_type": file_type,
                "text_length": len(extracted_text),
                "used_openai": use_openai and not evaluation.get('used_fallback', False)
            }
        }

        logger.info("=" * 60)
        logger.info("PIPELINE COMPLETED SUCCESSFULLY")
        logger.info(f"Final Score: {evaluation['final_score']}/{total_marks}")
        logger.info("=" * 60)

        return result

    except Exception as e:
        logger.error(f"Pipeline failed: {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "extracted_text": None,
            "evaluation": None
        }