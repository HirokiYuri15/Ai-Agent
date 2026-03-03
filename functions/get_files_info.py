import sys
import logging
logger = logging.getLogger(__name__)
try:
    from google.genai import types
    import os 
    
except ImportError as I:
    logger.error(f"Import Error in get_files_info.py: {I}")
    sys.exit(1)
    
except Exception as E:
    logger.error(f"General exception in get_files_info.py: {E}")
    sys.exit(1)


def dir_checker(working_dir:str, relative_dir: str=".") -> str:
    
    if not isinstance(working_dir, str) or not isinstance(relative_dir, str):
        logger.error(f'Type issue with working directory or relative directory in dir_checker.py')
        return f'-Error: There is a type issue with the working directory or relative directory'
    
    try:
        abs_working_dir = os.path.abspath(working_dir)

        joined_working_dir = os.path.join(abs_working_dir, relative_dir)
        normalized = os.path.abspath(joined_working_dir)
            
        if not str(normalized).startswith(abs_working_dir):
            logger.error(f'"{relative_dir}" is outside the permitted working directory.')
            return f'-Error: Cannot list "{relative_dir}" as it is outside the permitted working directory'
        
        if not os.path.exists(normalized):
            logger.error("Some directories do not exist. Now they are being created")
            os.makedirs(normalized, exist_ok=True)
            return normalized
        
        if not os.path.isdir(normalized):
            logger.error(f'"{normalized}" is not a directory.')
            return f'-Error: "{normalized}" is not a directory'
        
        return normalized
        
    except OSError as O:
        logger.error(f"OSError in dir_checker.py: {O}")
        return f"-Error: OSError in dir_checker.py: {O}"
    
    except Exception as E:
        logger.error(f"General exception in dir_checker.py: {E}")
        return f"-Error: general exception has occurred in dir_checker.py: {type(E)} || {E}"
    
def get_files_info(working_dir=".", directory=".") -> str:
    try:
        
        normalized = dir_checker(working_dir, directory)
        
        if normalized.startswith("-Error:"):
            return normalized
        
        relative_content_list = os.listdir(path=normalized)
        content_list = []
        
        for content in relative_content_list:
            abs_content_path = os.path.join(normalized, content)
            message = f'''-{content}: file_size={os.path.getsize(abs_content_path)}, is_dir={os.path.isdir(abs_content_path)}'''
            content_list.append(message)
        return "\n".join(content_list)
    
    except OSError as O:
        logger.error(f"OSError in get_files_info.py: {O}")
        return f"-Error: OSError in get_files_info: {O}"
    
    except Exception as E:
        logger.error(f"General exception in get_files_info.py: {E}")
        return f"-Error: a general error in get_files_info.py: {E}"
    

SCHEMA_GET_FILES_INFO = types.FunctionDeclaration(
    name="get_files_info",
    description= '''a function that lists the files of a relative dir 
    along with the size of each file and wheather the file inside is a dir or file''',
    parameters= types.Schema(
        type= types.Type.OBJECT,
        properties= {
            "working_dir": types.Schema(
                type= types.Type.STRING,
                description='''the current working directory and the default is a dot'''
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description= '''the relative directory'''
            )
        }
    )
)
  
if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        logger.error(get_files_info(working_dir=".", directory=".."))
    except Exception as E:
        logger.error(f"General exception in get_files_info.py main: {E}")