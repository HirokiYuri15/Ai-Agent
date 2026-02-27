import sys
import logging
logger = logging.getLogger(__name__)

try:
    
    import os
    from .func_constants import MAX_CHARACTERS
    from google.genai import types
    
except ImportError as I:
    logger.error(f"ImportError in get_files_content.py: {I}")
    sys.exit(1)

except Exception as E:
    logger.error(f"General exception in get_files_content.py while importing modules: {E}")
    sys.exit(1)

def get_file_content(working_dir: str, directory:str) -> str:
    try:
        
        abs_working_dir = os.path.abspath(working_dir)
        joined_dir = os.path.join(abs_working_dir, directory)
        normalized = os.path.abspath(joined_dir)
        
    except OSError as O:
        logger.error(f"OSError in get_files_content.py while normalizing paths: {O}")
        return f"Error: An OS error has occurred in get_files_content.py: {O}"
    
    except Exception as E:
        logger.error(f"General exception in get_files_content.py while normalizing paths: {E}")
        return f"Error: a general error has occurred in get_files_content.py: {E}"
    
    if not normalized.startswith(abs_working_dir):
        logger.error(f"Security alert: Attempt to access file outside working directory: {normalized}")
        return f'Error: Cannot read "{normalized}" as it is outside the permitted working directory'
    
    if not os.path.isfile(normalized):
        logger.error(f"File not found or is not a regular file: {normalized}")
        return f'Error: File not found or is not a regular file: "{normalized}"'
    
    try:
        with open(normalized, "r") as f:
            content = f.read(MAX_CHARACTERS)
            if len(content) >= MAX_CHARACTERS:
                list_content = content.split()
                list_content.append(f'[...File "{normalized}" truncated at 10000 characters]')
                return " ".join(list_content)
            return content
        
    except FileNotFoundError as F:
        logger.error(f"FileNotFoundError in get_files_content.py: {F}")
        return f"Error: File not found: {type(F).__name__} || {F}"
    
    except PermissionError as P:
        logger.error(f"PermissionError in get_files_content.py: {P}")
        return f"Error: Permission denied: {type(P).__name__} || {P}"
    
    except OSError as O:
        logger.error(f"OSError in get_files_content.py: {O}")
        return f"Error: An OS error has occurred: {type(O).__name__} || {O}"
    
    except UnicodeDecodeError as U:
        logger.error(f"UnicodeDecodeError in get_files_content.py: {U}")
        return f"Error: Unicode decode error: {type(U).__name__} || {U}"
    
    except UnicodeEncodeError as Ue:
        logger.error(f"UnicodeEncodeError in get_files_content.py: {Ue}")
        return f"Error: Unicode encode error: {type(Ue).__name__} || {Ue}"
    
    except Exception as E:
        logger.error(f"General exception in get_files_content.py while opening file: {E}")
        return f"Error: while trying to open the file an error has occured: {type(E).__name__} || {E}"


GET_FILE_CONTENT_SCHEMA = types.FunctionDeclaration(
    name="get_file_content",
    description= ''' a function that takes the current working directory and the relative directory
    and then reads the content of the full file path and gives it back''',
    parameters= types.Schema(
        type=types.Type.OBJECT,
        properties= {
            "working_dir": types.Schema(
                type= types.Type.STRING,
                description="the current working directory",
            
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description="the relative working directory"
            )
        }
    )
    
)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        working_directory = "."
        relative_path = "sample.txt"
        content = get_file_content(working_directory, relative_path)
        logger.info(f"Content of the file:\n{content}")
        
    except Exception as E:
        logger.error(f"General exception in get_files_content.py: {E}")
        sys.exit(1)            