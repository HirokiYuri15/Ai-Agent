
import os
import logging
logger = logging.getLogger(__name__)

from google.genai import types

def write_file(working_dir:str, directory:str, content:str) -> str:
    abs_working_dir = os.path.abspath(working_dir)
    joined_path = os.path.join(abs_working_dir, directory)
    
    normalized = os.path.abspath(joined_path)
    
    if not os.path.exists(normalized):
        dirs = os.path.dirname(normalized)
        os.makedirs(dirs, exist_ok=True)
    
    if not normalized.startswith(abs_working_dir):
        logger.error(f'-Error: Cannot write to "{normalized}" as it is outside the permitted working directory')
        return f"-Error: Cannot write to \"{normalized}\" as it is outside the permitted working directory"
    
    if os.path.isdir(normalized):
        logger.error(f"-Error: the provided file is a directory and can not be written to")
        return f"-Error: the provided file is a directory and can not be written to"
    
    try:
        
        with open(normalized, "w") as file:
            file.write(content)
            logger.info(f'Successfully wrote to "{joined_path}" ({len(content)} characters written)')
            return f"Successfully wrote to {joined_path} ({len(content)} characters written)"
        
    except PermissionError as P:
        logger.error(f"Permission error while trying to write to {normalized}: {P}")
        return f"-Error: Permission error while trying to write to \"{normalized}\": {P}"
    
    except OSError as O:
        logger.error(f"OS error while trying to write to {normalized}: {O}")
        return f"-Error: OS error while trying to write to \"{normalized}\": {O}"
    
    except Exception as E:
        logger.error(f"General error while trying to write to {normalized}: {E}")
        return f"-Error: General error while trying to write to \"{normalized}\": {E}"
    
    
WRITE_TO_FILE_SCHEMA = types.FunctionDeclaration(
    name="write_file",
    description= '''a function that proceeds to write a file with the specified content''',
    
    parameters= types.Schema(
        type= types.Type.OBJECT,
        properties={
            "working_dir": types.Schema(
                type=types.Type.STRING,
                description= '''the current working directory'''
            ),
            
            "directory": types.Schema(
                type=types.Type.STRING,
                description= '''the relative directory where the file will be written to'''
            ),
            
            "content": types.Schema(
                type=types.Type.STRING,
                description= '''the content to write to the file'''
            )
        }
    )
    
)
if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
        write_file(".", "example_output.txt", "This is an example content written to the file.\n")
        
    except Exception as E:
        logger.error(f"General exception in write_to_file.py main: {E}")