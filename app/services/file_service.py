import os
from fastapi import UploadFile
from uuid import uuid4


class FileService:
    def __init__(self):
        self.upload_dir = "uploads"
        os.makedirs(self.upload_dir, exist_ok=True)

    async def save_file(self, file: UploadFile) -> str:
        """
        Save an uploaded file to the uploads directory
        Args:
            file: The uploaded file object
        Returns:
            str: The path to the saved file
        """
        try:
            # Generate a unique filename
            ext = os.path.splitext(file.filename)[1]
            filename = f"{uuid4()}{ext}"
            file_path = os.path.join(self.upload_dir, filename)

            # Save the file
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)

            return file_path

        except Exception as e:
            raise Exception(f"File save error: {str(e)}")

    def delete_file(self, file_path: str):
        """
        Delete a file from the uploads directory
        Args:
            file_path: Path to the file to delete
        """
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            raise Exception(f"File deletion error: {str(e)}")
