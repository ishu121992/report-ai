# app/services/file_processor.py
import os
import tempfile
import mimetypes
from io import BytesIO
from typing import Optional, Tuple
import logging

# Document processing imports
try:
    import PyPDF2
    from docx import Document as DocxDocument
    from pptx import Presentation
    from PIL import Image
    import pytesseract
    import openpyxl
    import xlrd
except ImportError as e:
    logging.warning(f"Document processing library not available: {e}")

class FileProcessor:
    """Service for processing various file types and extracting text content"""
    
    # Maximum file size (10MB)
    MAX_FILE_SIZE = 10 * 1024 * 1024
    
    # Supported file types and their processors
    SUPPORTED_TYPES = {
        # Text files
        'text/plain': 'process_text',
        'text/markdown': 'process_text',
        'text/csv': 'process_text',
        'application/json': 'process_text',
        
        # PDF files
        'application/pdf': 'process_pdf',
        
        # Microsoft Office documents
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'process_docx',
        'application/msword': 'process_doc',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation': 'process_pptx',
        'application/vnd.ms-powerpoint': 'process_ppt',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': 'process_xlsx',
        'application/vnd.ms-excel': 'process_xls',
        
        # Images (OCR)
        'image/jpeg': 'process_image',
        'image/png': 'process_image',
        'image/tiff': 'process_image',
        'image/bmp': 'process_image',
        'image/webp': 'process_image',
    }
    
    @classmethod
    def is_supported(cls, filename: str, mime_type: str = None) -> bool:
        """Check if the file type is supported"""
        if not mime_type:
            mime_type, _ = mimetypes.guess_type(filename)
        
        return mime_type in cls.SUPPORTED_TYPES
    
    @classmethod
    def get_file_info(cls, filename: str, file_size: int) -> dict:
        """Get file information and validation status"""
        mime_type, _ = mimetypes.guess_type(filename)
        
        return {
            'filename': filename,
            'size': file_size,
            'size_mb': round(file_size / (1024 * 1024), 2),
            'mime_type': mime_type,
            'is_supported': cls.is_supported(filename, mime_type),
            'is_size_valid': file_size <= cls.MAX_FILE_SIZE,
            'processor': cls.SUPPORTED_TYPES.get(mime_type, 'unsupported')
        }
    
    @classmethod
    def process_file(cls, file_content: bytes, filename: str) -> Tuple[str, dict]:
        """
        Process a file and extract text content
        
        Returns:
            Tuple[str, dict]: (extracted_text, file_info)
        """
        file_size = len(file_content)
        file_info = cls.get_file_info(filename, file_size)
        
        # Validate file size
        if not file_info['is_size_valid']:
            return f"❌ File too large. Maximum size is {cls.MAX_FILE_SIZE // (1024*1024)}MB.", file_info
        
        # Check if file type is supported
        if not file_info['is_supported']:
            return f"❌ Unsupported file type: {file_info['mime_type']}. Supported formats: PDF, Word, PowerPoint, Excel, images (JPEG, PNG, etc.), and text files.", file_info
        
        # Get the processor method
        processor_name = file_info['processor']
        processor_method = getattr(cls, processor_name, None)
        
        if not processor_method:
            return f"❌ No processor available for {file_info['mime_type']}", file_info
        
        try:
            # Process the file
            extracted_text = processor_method(file_content, filename)
            
            if not extracted_text or extracted_text.strip() == "":
                return f"⚠️ No text content could be extracted from {filename}.", file_info
            
            return extracted_text, file_info
            
        except Exception as e:
            logging.error(f"Error processing file {filename}: {str(e)}")
            return f"❌ Error processing {filename}: {str(e)}", file_info
    
    @staticmethod
    def process_text(file_content: bytes, filename: str) -> str:
        """Process plain text files"""
        try:
            # Try UTF-8 first, then fallback to other encodings
            for encoding in ['utf-8', 'utf-16', 'latin-1', 'cp1252']:
                try:
                    return file_content.decode(encoding)
                except UnicodeDecodeError:
                    continue
            
            # If all encodings fail, decode with errors='ignore'
            return file_content.decode('utf-8', errors='ignore')
        except Exception as e:
            raise Exception(f"Failed to decode text file: {str(e)}")
    
    @staticmethod
    def process_pdf(file_content: bytes, filename: str) -> str:
        """Extract text from PDF files"""
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            text_content = []
            for page_num, page in enumerate(pdf_reader.pages, 1):
                try:
                    page_text = page.extract_text()
                    if page_text.strip():
                        text_content.append(f"=== Page {page_num} ===\n{page_text}")
                except Exception as e:
                    text_content.append(f"=== Page {page_num} ===\n[Error extracting text: {str(e)}]")
            
            if not text_content:
                return "No text content found in PDF. The PDF might be image-based or encrypted."
            
            return "\n\n".join(text_content)
            
        except Exception as e:
            raise Exception(f"Failed to process PDF: {str(e)}")
    
    @staticmethod
    def process_docx(file_content: bytes, filename: str) -> str:
        """Extract text from DOCX files"""
        try:
            docx_file = BytesIO(file_content)
            doc = DocxDocument(docx_file)
            
            text_content = []
            
            # Extract paragraphs
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():
                    text_content.append(paragraph.text)
            
            # Extract tables
            for table in doc.tables:
                table_text = []
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        row_text.append(cell.text.strip())
                    table_text.append(" | ".join(row_text))
                
                if table_text:
                    text_content.append("=== Table ===")
                    text_content.extend(table_text)
                    text_content.append("=== End Table ===")
            
            return "\n".join(text_content)
            
        except Exception as e:
            raise Exception(f"Failed to process DOCX: {str(e)}")
    
    @staticmethod
    def process_doc(file_content: bytes, filename: str) -> str:
        """Process legacy DOC files (limited support)"""
        # Note: python-docx doesn't support .doc files directly
        # This is a placeholder for potential future implementation
        raise Exception("Legacy .doc files are not supported. Please convert to .docx format.")
    
    @staticmethod
    def process_pptx(file_content: bytes, filename: str) -> str:
        """Extract text from PPTX files"""
        try:
            pptx_file = BytesIO(file_content)
            prs = Presentation(pptx_file)
            
            text_content = []
            
            for slide_num, slide in enumerate(prs.slides, 1):
                slide_text = [f"=== Slide {slide_num} ==="]
                
                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        slide_text.append(shape.text)
                
                text_content.extend(slide_text)
                text_content.append("")  # Empty line between slides
            
            return "\n".join(text_content)
            
        except Exception as e:
            raise Exception(f"Failed to process PPTX: {str(e)}")
    
    @staticmethod
    def process_ppt(file_content: bytes, filename: str) -> str:
        """Process legacy PPT files (limited support)"""
        raise Exception("Legacy .ppt files are not supported. Please convert to .pptx format.")
    
    @staticmethod
    def process_xlsx(file_content: bytes, filename: str) -> str:
        """Extract text from XLSX files"""
        try:
            xlsx_file = BytesIO(file_content)
            workbook = openpyxl.load_workbook(xlsx_file, data_only=True)
            
            text_content = []
            
            for sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
                text_content.append(f"=== Sheet: {sheet_name} ===")
                
                # Get all cells with values
                rows_data = []
                for row in sheet.iter_rows(values_only=True):
                    row_data = []
                    for cell_value in row:
                        if cell_value is not None:
                            row_data.append(str(cell_value))
                        else:
                            row_data.append("")
                    
                    # Only add non-empty rows
                    if any(cell.strip() for cell in row_data):
                        rows_data.append(" | ".join(row_data))
                
                text_content.extend(rows_data)
                text_content.append("")  # Empty line between sheets
            
            return "\n".join(text_content)
            
        except Exception as e:
            raise Exception(f"Failed to process XLSX: {str(e)}")
    
    @staticmethod
    def process_xls(file_content: bytes, filename: str) -> str:
        """Extract text from legacy XLS files"""
        try:
            xls_file = BytesIO(file_content)
            workbook = xlrd.open_workbook(file_contents=file_content)
            
            text_content = []
            
            for sheet_index in range(workbook.nsheets):
                sheet = workbook.sheet_by_index(sheet_index)
                text_content.append(f"=== Sheet: {sheet.name} ===")
                
                for row_index in range(sheet.nrows):
                    row_data = []
                    for col_index in range(sheet.ncols):
                        cell_value = sheet.cell(row_index, col_index).value
                        row_data.append(str(cell_value) if cell_value else "")
                    
                    # Only add non-empty rows
                    if any(cell.strip() for cell in row_data):
                        text_content.append(" | ".join(row_data))
                
                text_content.append("")  # Empty line between sheets
            
            return "\n".join(text_content)
            
        except Exception as e:
            raise Exception(f"Failed to process XLS: {str(e)}")
    
    @staticmethod
    def process_image(file_content: bytes, filename: str) -> str:
        """Extract text from images using OCR"""
        try:
            # Check if pytesseract is available
            try:
                pytesseract.get_tesseract_version()
            except Exception:
                return "❌ OCR not available. Please install Tesseract OCR to extract text from images.\nDownload from: https://github.com/tesseract-ocr/tesseract"
            
            image_file = BytesIO(file_content)
            image = Image.open(image_file)
            
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Extract text using OCR
            extracted_text = pytesseract.image_to_string(image)
            
            if not extracted_text.strip():
                return "No text detected in the image."
            
            return f"=== Text extracted from image ===\n{extracted_text}"
            
        except Exception as e:
            raise Exception(f"Failed to process image: {str(e)}")

# Helper function for easy access
def process_uploaded_file(file_content: bytes, filename: str) -> Tuple[str, dict]:
    """
    Convenience function to process an uploaded file
    
    Args:
        file_content: The file content as bytes
        filename: The original filename
        
    Returns:
        Tuple[str, dict]: (extracted_text, file_info)
    """
    return FileProcessor.process_file(file_content, filename)
