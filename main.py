import logging
import sys  
logger = logging.getLogger(__name__)


try:
    from configuration_settings.configuration import FUNCTION_CONFIG, GOOGLE_TOOLS_CONFIG, GOOGLE_PHRASES
    from functions.call_function import call_function
    from google import genai
    from google.genai import types
    
    from dotenv import load_dotenv
    import os 
    import argparse
    
except ImportError as I:
    logger.error(f"Error: import error at main.py: {I}")
    sys.exit(1)
    
except Exception as E:
    logger.exception(f"Error: an error occured at main.py: {E}")
    sys.exit(1)

def generate_content(client: genai.Client, messages: list[types.Content], verbose: bool, beautify: bool) -> None:
    
    if beautify:
        logger.info("------------ 🖼️🖼️🖼️🖼️🖼️🖼️🖼️ ---------------")
        

    # Check if any message contains Google-related keywords
    try:
        #only get text parts from types.content and join them
        message_text = " ".join([part.text for msg in messages for part in msg.parts if hasattr(part, 'text') and part.text is not None])
        use_google_tools = any(keyword in message_text.lower() for keyword in GOOGLE_PHRASES)

        response = client.models.generate_content(
            model="gemini-2.0-flash-001",
            contents=messages,
            config= GOOGLE_TOOLS_CONFIG if use_google_tools else FUNCTION_CONFIG
            )
            
        if response.candidates[0]:
            for candi in response.candidates:
                messages.append(candi.content)

                
        else:
            logger.error(f"-Error: No candidates or content found in the response")
            return None
        
    except TypeError as T:
        logger.error(f"-Error: a type error has occured in main.py {T}")
        return None
        
    except Exception as E:
        logger.error(f"-Error: a general exception has occured in main.py while trying to send an api request {type(E).__name__} || {E}")
        return None
    
    if not response.usage_metadata:
        raise RuntimeError("Gemini API response appears to be malformed")
    
    try:
        if verbose:
            logger.info(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            logger.info(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        #if response is not the function_calls give the info
        if not response.function_calls:
            logger.info("Response:")
            logger.info(response.text)
            return response.text
        
        function_responses = []
        for function_call_item in response.function_calls:
            if hasattr (function_call_item, "name") and hasattr(function_call_item, "args"):
                function_call_result = call_function(function_call_item, verbose)
                
                # Append the function result to messages so AI can see it
                function_responses.append(function_call_result.parts[0])
                
                if verbose:
                    result_data = function_call_result.parts[0].function_response.response
                    logger.info(f"-> {result_data}")
                
            else:
                logger.warning(f"Warning: Malfromed function_call {function_call_item}. Missing 'name' or 'args' attributes.")
                continue
        messages.append(types.Content(role="user", parts=function_responses))
        
        
    except AttributeError as A:
        logger.error(f"-Error: an attribute error has occured in main.py {A}")
        return None
    
    except Exception as E:
        logger.error(msg=f"-Error: a general exception has occured in main.py while trying to process function calls {type(E).__name__} || {E}")
        return None


def main():
    try:
        #getting args and flags
        parser = argparse.ArgumentParser()
        parser.add_argument("user_prompt", type=str, help="a prompt that will be sent to gemini")
        parser.add_argument("--verbose", action="store_true", help="for embellishing output add verbose as flag (--verbose)")
        parser.add_argument("--beautify", action="store_true", help="for beautifying the output add --beautify")
        args = parser.parse_args()
        # Validate user input
        if not args.user_prompt.strip():
            logger.error("Error: User prompt cannot be empty")
            sys.exit(1)
            
        #load and check api key 
        load_dotenv()
        api_key = os.getenv("API_KEY")
        if not api_key:
            logger.error("Error: API_KEY environment variable not set. Please check your .env file.")
            sys.exit(1)
        
        # Validate API key format (basic check)
        if not api_key.startswith("AIza") or len(api_key) < 30:
            logger.error("Error: API_KEY appears to be invalid. Please check your Google AI API key.")
            sys.exit(1)
    
    except FileNotFoundError:
        logger.error("Error: .env file not found. Please create a .env file with your API_KEY.")
        sys.exit(1)
        
    except ConnectionError as C:
        logger.error(f"-Error: Network connection failed: {C}")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"Error during initialization: {type(e).__name__}: {e}")
        sys.exit(1)
        
        
    client = genai.Client(api_key=api_key)  
    user_text_part = types.Part(text=args.user_prompt)
    user_content = types.Content(role="user", parts=[user_text_part])
    messages = [user_content]
                
    if args.verbose:
        logger.info(f"User prompt: {args.user_prompt}") 
        
        
    try:
        for _ in range(0, 20):
            #set up the client, user_content, and the info parts
      
                    
            final_response = generate_content(client=client, messages=messages, 
                            verbose=args.verbose, beautify=args.beautify)
            
            if final_response:
                logger.info("Final response:")
                logger.info(final_response)
                return
            else:
                logger.error("Error: Failed to generate content. Retrying...")
                            
    except Exception as e:
        logger.error(f"Error: Failed to create client or generate content: {type(e).__name__}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    main()