import boto3
from botocore.exceptions import ClientError
import logging
from typing import Optional
import os
from datetime import datetime

logger = logging.getLogger(__name__)

class S3Service:
    def __init__(self):
        """
        Initialize the S3 service
        """
        try:
            # AWS credentials should be configured via environment variables or IAM roles
            self.s3_client = boto3.client('s3')
            self.bucket_name = os.getenv('AWS_S3_BUCKET_NAME', 'sentiment-analyzer-data')
            logger.info("S3 service initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize S3 service: {str(e)}")
            raise

    def upload_file(self, file_path: str, object_name: Optional[str] = None) -> bool:
        """
        Upload a file to S3 bucket
        
        Args:
            file_path (str): Path to the file to upload
            object_name (Optional[str]): S3 object name. If not specified, file_path is used
            
        Returns:
            bool: True if file was uploaded, else False
        """
        # If S3 object_name was not specified, use file_path
        if object_name is None:
            object_name = os.path.basename(file_path)

        try:
            self.s3_client.upload_file(file_path, self.bucket_name, object_name)
            logger.info(f"File {file_path} uploaded to {self.bucket_name}/{object_name}")
            return True
        except ClientError as e:
            logger.error(f"Error uploading file to S3: {str(e)}")
            return False

    def download_file(self, object_name: str, file_path: str) -> bool:
        """
        Download a file from S3 bucket
        
        Args:
            object_name (str): S3 object name
            file_path (str): Path to save the file
            
        Returns:
            bool: True if file was downloaded, else False
        """
        try:
            self.s3_client.download_file(self.bucket_name, object_name, file_path)
            logger.info(f"File {object_name} downloaded from {self.bucket_name} to {file_path}")
            return True
        except ClientError as e:
            logger.error(f"Error downloading file from S3: {str(e)}")
            return False

    def upload_data(self, data: str, object_name: str) -> bool:
        """
        Upload data string to S3 bucket
        
        Args:
            data (str): Data to upload
            object_name (str): S3 object name
            
        Returns:
            bool: True if data was uploaded, else False
        """
        try:
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=object_name,
                Body=data,
                ContentType='application/json'
            )
            logger.info(f"Data uploaded to {self.bucket_name}/{object_name}")
            return True
        except ClientError as e:
            logger.error(f"Error uploading data to S3: {str(e)}")
            return False

    def list_files(self, prefix: str = '') -> list:
        """
        List files in S3 bucket
        
        Args:
            prefix (str): Prefix to filter files
            
        Returns:
            list: List of file names
        """
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' in response:
                files = [obj['Key'] for obj in response['Contents']]
                return files
            else:
                return []
        except ClientError as e:
            logger.error(f"Error listing files in S3: {str(e)}")
            return []