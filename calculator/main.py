import sys
import logging
logger = logging.getLogger(__name__)
from pkg.calculator import Calculator
from pkg.render import format_json_output


def main():
    calculator = Calculator()
    if len(sys.argv) <= 1:
        logger.error("Calculator App")
        logger.error('Usage: python main.py "<expression>"')
        logger.error('Example: python main.py "3 + 5"')
        return

    expression = " ".join(sys.argv[1:])
    try:
        result = calculator.evaluate(expression)
        if result is not None:
            to_print = format_json_output(expression, result)
            print(to_print)
        else:
            logger.error("Error: Expression is empty or contains only whitespace.")
    except Exception as e:
        logger.error(f"Error: {e}")


if __name__ == "__main__":
    main()