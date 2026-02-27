from functions.write_to_file import WRITE_TO_FILE_SCHEMA
from functions.get_files_content import GET_FILE_CONTENT_SCHEMA
from functions.get_files_info import SCHEMA_GET_FILES_INFO
from functions.run_python_file import RUN_PYTHON_FILE_SCHEMA
from google.genai import types



# Configuration for custom functions
my_tools = types.Tool(function_declarations=[SCHEMA_GET_FILES_INFO, RUN_PYTHON_FILE_SCHEMA, 
                                             GET_FILE_CONTENT_SCHEMA, WRITE_TO_FILE_SCHEMA])


# Configuration for Google tools
google_search_tool = types.Tool(google_search=types.GoogleSearch())
google_maps_tool = types.Tool(google_maps=types.GoogleMaps())
google_tools = [google_search_tool, google_maps_tool]


SYSTEM_PROMPT = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""


GOOGLE_PHRASES = ["search", "google", 
                  "browse", "web",
                  "website", "websites",
                  "webpage", "webpages",
                  "news", "news article",
                  "map", "maps", 
                  "location", "locations",
                  "internet", "network",
                  "url", "urls",
                  "sites", "site"]


FUNCTION_CONFIG = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=[my_tools]
)


GOOGLE_TOOLS_CONFIG = types.GenerateContentConfig(
    system_instruction=SYSTEM_PROMPT,
    tools=google_tools
)



