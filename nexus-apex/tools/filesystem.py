import os
import re
from typing import List, Optional

class FileSystem:
    """
    Precision File System for Nexus Apex.
    Allows reading, writing, and patching files without overwriting everything.
    """
    def read(self, path: str) -> str:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file {path}: {str(e)}"

    def write(self, path: str, content: str) -> bool:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f"Error writing file {path}: {str(e)}")
            return False

    def patch(self, path: str, old_text: str, new_text: str) -> bool:
        """
        Replaces exact text in a file.
        This is the 'Precision Edit' tool.
        """
        try:
            content = self.read(path)
            if old_text not in content:
                print(f"Error: Exact match for old_text not found in {path}")
                return False
            
            new_content = content.replace(old_text, new_text)
            return self.write(path, new_content)
        except Exception as e:
            print(f"Error patching file {path}: {str(e)}")
            return False

    def list_files(self, directory: str = ".") -> List[str]:
        try:
            return os.listdir(directory)
        except Exception as e:
            return [f"Error listing files: {str(e)}"]

if __name__ == "__main__":
    fs = FileSystem()
    fs.write("test.txt", "Hello World\nThis is a test.")
    print(f"Read: {fs.read('test.txt')}")
    fs.patch("test.txt", "Hello World", "Greetings Universe")
    print(f"Patched: {fs.read('test.txt')}")
