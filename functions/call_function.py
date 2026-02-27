import logging
import sys
import os
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


try:
    from google.genai import types
    from .get_files_content import get_file_content
    from .get_files_info import get_files_info
    from .run_python_file import run_python_file
    from .write_to_file import write_file
    
except ImportError as I:
    logger.error(f"an import error occured at call_function.py {I}")

def call_function(function_call: types.FunctionCall, verbose: bool) -> types.Content:
    '''this function is meant to call functions and not really run the running
    proccess is being handled by another function this function take a fucntion call(simply a function)
    and a bool if the bool is set to true then you get extra info'''
    
    if verbose:
        logger.info(f"Calling function: {function_call.name}({function_call.args})")
    
    logger.info(f" - Calling function: {function_call.name}")
    
    function_map = {
        "get_file_content":get_file_content,
        "get_files_info":get_files_info,
        "run_python_file":run_python_file,
        "write_file":write_file
    }
    
    function_name = function_call.name or ""
    
    if function_name not in function_map.keys():
        error_message = types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response = {"error": f"unknown function: {function_name}"}
                )
            ]
        )
        return error_message
     
    args = dict(function_call.args) if function_call.args else {}
    
    # Inject current working directory for security
    import os
    args["working_dir"] = os.getcwd()
    
    args["working_dir"] = "./calculator"
    
    function_result = function_map[function_name](**args)
    
    result = types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": f"result: {function_result}"}
            )
        ]
    )
    return result