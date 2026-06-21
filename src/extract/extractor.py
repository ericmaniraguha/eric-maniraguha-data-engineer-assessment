import zipfile
import os
import shutil
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def extract_zip_file(zip_file_path: str, destination_dir: str) -> list:
    """
    Extracts a zip file to the specified destination directory.
    
    Args:
        zip_file_path: Path to the input zip file.
        destination_dir: Directory where the contents will be extracted.
        
    Returns:
        List of absolute paths to the extracted files.
    """
    extracted_files = []
    
    if not os.path.exists(zip_file_path):
        logger.error(f"Zip file not found: {zip_file_path}")
        raise FileNotFoundError(f"Zip file not found: {zip_file_path}")
        
    os.makedirs(destination_dir, exist_ok=True)
    
    logger.info(f"Extracting {zip_file_path} to {destination_dir}")
    try:
        with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(destination_dir)
            for name in zip_ref.namelist():
                # Avoid returning directory names, only return files
                if not name.endswith('/'):
                    extracted_path = os.path.abspath(os.path.join(destination_dir, name))
                    extracted_files.append(extracted_path)
                    
        logger.info(f"Successfully extracted {len(extracted_files)} files.")
    except zipfile.BadZipFile:
        logger.error(f"The file is not a valid zip archive: {zip_file_path}")
        raise
    
    return extracted_files

def copy_extracted_files(source_dir: str, destination_dir: str) -> list:
    """
    Copies already extracted files from a source directory to the destination.
    """
    copied_files = []
    if not os.path.exists(source_dir):
        logger.error(f"Source directory not found: {source_dir}")
        raise FileNotFoundError(f"Source directory not found: {source_dir}")
        
    os.makedirs(destination_dir, exist_ok=True)
    
    logger.info(f"Copying files from {source_dir} to {destination_dir}")
    for root, _, files in os.walk(source_dir):
        for file in files:
            src_path = os.path.join(root, file)
            dst_path = os.path.join(destination_dir, file)
            shutil.copy2(src_path, dst_path)
            copied_files.append(dst_path)
            
    logger.info(f"Successfully copied {len(copied_files)} files.")
    return copied_files
