import os
import json
import logging
from typing import List, Optional
from datetime import datetime
import uuid

logger = logging.getLogger(__name__)

class LocalStorageService:
    def __init__(self, storage_path: str = None):
        """
        Initialize the local storage service
        
        Args:
            storage_path (str): Path to the storage directory. 
                               Defaults to './data' if not provided.
        """
        self.storage_path = storage_path or os.getenv('LOCAL_STORAGE_PATH', './data')
        
        # Create the storage directory if it doesn't exist
        try:
            os.makedirs(self.storage_path, exist_ok=True)
            logger.info(f"Local storage initialized at: {self.storage_path}")
        except Exception as e:
            logger.error(f"Failed to initialize local storage at {self.storage_path}: {str(e)}")
            raise

    def save_file(self, file_content: str, filename: str = None) -> str:
        """
        Save content to a file in the local storage
        
        Args:
            file_content (str): Content to save
            filename (str): Name of the file. If not provided, a unique name will be generated
            
        Returns:
            str: Path to the saved file
        """
        try:
            # Generate a unique filename if not provided
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"file_{timestamp}_{uuid.uuid4().hex[:8]}.txt"
            
            # Create full file path
            file_path = os.path.join(self.storage_path, filename)
            
            # Write content to file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(file_content)
            
            logger.info(f"File saved successfully: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error saving file: {str(e)}")
            raise

    def save_json(self, data: dict, filename: str = None) -> str:
        """
        Save JSON data to a file in the local storage
        
        Args:
            data (dict): Data to save as JSON
            filename (str): Name of the file. If not provided, a unique name will be generated
            
        Returns:
            str: Path to the saved file
        """
        try:
            # Generate a unique filename if not provided
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"data_{timestamp}_{uuid.uuid4().hex[:8]}.json"
            
            # Create full file path
            file_path = os.path.join(self.storage_path, filename)
            
            # Write JSON data to file
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            logger.info(f"JSON data saved successfully: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Error saving JSON data: {str(e)}")
            raise

    def read_file(self, filename: str) -> str:
        """
        Read content from a file in the local storage
        
        Args:
            filename (str): Name of the file to read
            
        Returns:
            str: Content of the file
        """
        try:
            file_path = os.path.join(self.storage_path, filename)
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            logger.info(f"File read successfully: {file_path}")
            return content
        except Exception as e:
            logger.error(f"Error reading file {filename}: {str(e)}")
            raise

    def list_files(self, extension: str = None) -> List[str]:
        """
        List files in the local storage directory
        
        Args:
            extension (str): Filter files by extension (e.g., '.json', '.txt')
            
        Returns:
            List[str]: List of filenames
        """
        try:
            files = []
            for filename in os.listdir(self.storage_path):
                file_path = os.path.join(self.storage_path, filename)
                if os.path.isfile(file_path):
                    if extension is None or filename.endswith(extension):
                        files.append(filename)
            
            logger.info(f"Found {len(files)} files in storage")
            return files
        except Exception as e:
            logger.error(f"Error listing files: {str(e)}")
            raise

    def delete_file(self, filename: str) -> bool:
        """
        Delete a file from the local storage
        
        Args:
            filename (str): Name of the file to delete
            
        Returns:
            bool: True if file was deleted, False otherwise
        """
        try:
            file_path = os.path.join(self.storage_path, filename)
            os.remove(file_path)
            logger.info(f"File deleted successfully: {file_path}")
            return True
        except Exception as e:
            logger.error(f"Error deleting file {filename}: {str(e)}")
            return False