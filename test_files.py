import logging
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

from functions.get_files_content import get_files_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_to_file import write_file

