import boto3
import os
from typing import Union
from dotenv import load_dotenv
import logging

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TextractOCR:
    """AWS Textract client for OCR extraction from images and PDFs."""

    def __init__(self):
        """Initialize AWS Textract client with credentials."""
        self.client = boto3.client(
            'textract',
            aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
            aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
            region_name=os.getenv('AWS_REGION', 'us-east-1')
        )
        logger.info("AWS Textract client initialized")

    def extract_text_from_image(self, image_bytes: bytes) -> str:
        """
        Extract text from image using AWS Textract.

        Args:
            image_bytes: Image file content as bytes

        Returns:
            Extracted text as string

        Raises:
            Exception: If Textract API fails
        """
        try:
            logger.info("Starting text extraction from image...")

            # Call Textract API
            response = self.client.analyze_document(
                Document={'Bytes': image_bytes},
                FeatureTypes=['TABLES', 'FORMS']
            )

            # Extract text from LINE blocks
            text_lines = []
            for block in response.get('Blocks', []):
                if block['BlockType'] == 'LINE':
                    text_lines.append(block.get('Text', ''))

            extracted_text = '\n'.join(text_lines)
            logger.info(f"Successfully extracted {len(extracted_text)} characters")

            return extracted_text.strip()

        except Exception as e:
            logger.error(f"Textract extraction failed: {str(e)}")
            raise Exception(f"OCR extraction failed: {str(e)}")

    def extract_text_from_pdf(self, pdf_bytes: bytes) -> str:
        """
        Extract text from PDF using AWS Textract.

        Args:
            pdf_bytes: PDF file content as bytes

        Returns:
            Extracted text as string
        """
        try:
            logger.info("Starting text extraction from PDF...")

            response = self.client.analyze_document(
                Document={'Bytes': pdf_bytes},
                FeatureTypes=['TABLES', 'FORMS']
            )

            text_lines = []
            for block in response.get('Blocks', []):
                if block['BlockType'] == 'LINE':
                    text_lines.append(block.get('Text', ''))

            extracted_text = '\n'.join(text_lines)
            logger.info(f"Successfully extracted {len(extracted_text)} characters from PDF")

            return extracted_text.strip()

        except Exception as e:
            logger.error(f"PDF extraction failed: {str(e)}")
            raise Exception(f"PDF OCR failed: {str(e)}")


def extract_text_from_image(image_bytes: bytes) -> str:
    """Convenience function for image OCR."""
    ocr = TextractOCR()
    return ocr.extract_text_from_image(image_bytes)


def extract_text_from_pdf(pdf_bytes: bytes) -> str:
    """Convenience function for PDF OCR."""
    ocr = TextractOCR()
    return ocr.extract_text_from_pdf(pdf_bytes)