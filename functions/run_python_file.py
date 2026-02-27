import sys
import logging
logger = logging.getLogger(__name__)

   
try:
    import os
    import subprocess
    from google.genai import types
except ImportError as I:
    logger.error(f"ImportError in run_python_file.py: {I}")
    sys.exit(1)
    
except Exception as E:
    logger.error(f"General exception in run_python_file.py: {E}")
    sys.exit(1)
    
def run_python_file(working_dir, directory, args=None):
    abs_working_dir = os.path.abspath(working_dir)
    joined_path = os.path.join(abs_working_dir, directory)
    
    normalized = os.path.abspath(joined_path)

    if not normalized.startswith(abs_working_dir):
        logger.error(f'"{directory}" is outside the permitted working directory.')
        return f'Error: Cannot execute "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isfile(normalized):
        logger.error(f'"{directory}" is not a regular file.')
        return f'Error: "{directory}" is not a regular file'
    
    if not os.path.exists(normalized):
        logger.error(f'File "{directory}" does not exist.')
        return f'Error: File "{directory}" does not exist.'
    
    if not normalized.endswith(".py"):
        logger.error(f'"{directory}" is not a Python file.')
        return f'Error: "{directory}" is not a Python file.'
    
    try:
    
        command = ["python3", normalized]
        if args:
            command.extend(args)
        
        run_file = subprocess.run(
            command, 
            cwd=abs_working_dir, 
            capture_output=True, 
            text=True, 
            timeout=30
        )
        
        final_string = []
        if run_file.returncode != 0:
            final_string.append(f"Process exited with code {run_file.returncode}")  
        
        if not run_file.stdout and not run_file.stderr:
            logger.error(f"No output produced when running {normalized}")
            return f"No output produced"
        
        if run_file.stdout:
            final_string.append(f"STDOUT: {run_file.stdout}")
            
        if run_file.stderr:
            final_string.append(f"STDERR: {run_file.stderr}")
            
        return "\n".join(final_string)
    
    except subprocess.TimeoutExpired:
        logger.error(f"Process timed out when running {normalized}")
        return f"Error: Process timed out after 30 seconds"
    
    except OSError as O:
        logger.error(f"OSError in run_python_file.py: {O}")
        return f"Error: an error occured while trying to run the file: {normalized} || {O}"
    
    except Exception as E:
        logger.error(f"General exception in run_python_file.py: {E}")
        return f"Error: executing Python file: {E}"

RUN_PYTHON_FILE_SCHEMA = types.FunctionDeclaration(
    name="run_python_file",
    description='''this function is meant to run a python file 
    it takes the working directory and the relative directory then it combines them
    and use the subprocess library to run the file path''',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_dir":types.Schema(
                type=types.Type.STRING,
                description="the current working directory"
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description="the directory that is relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description= "a list of optional commands to include flags if added",
                items=types.Schema(
                    type=types.Type.STRING
                    )
            )
        }
        
    )
)

if __name__ == "__main__":
    try:
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        logger.error(run_python_file(working_directory=".", file_path="example.py", args=["--help"]))
    except Exception as E:
        logger.error(f"General exception in run_python_file.py main: {E}")