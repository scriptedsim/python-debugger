sample = """Traceback (most recent call last):
  File "main.py", line 8, in <module>
    calculate_total()
  File "calculator.py", line 3, in calculate_total
    return 100 / 0
ZeroDivisionError: division by zero"""

# Extracting the line number and file name 
import re

def extract_source_location(traceback_text):
  pattern = r'File "([^"]+)", line (\d+)'
  matches = re.findall(pattern, traceback_text)
  if not matches:
    return {
      "file": None,
      "line": None
    }

  filename, line_number = matches[-1]
  return {
    "file": filename,
    "line": int(line_number)
  }

# Extracting the traceback error 
def get_exception_line(traceback_text):
    if not traceback_text.strip():
        return {
            "exception_type": None,
            "message": None,
            "file": None,
            "line": None,
            "error": "No traceback found"
        }

    lines = traceback_text.strip().splitlines()
    error = lines[-1].strip()

    # Splitting the traceback text
    if ":" in error:
        parts = error.split(":", 1)
        exception_type = parts[0].strip()
        message = parts[1].strip()
    else:
        exception_type = error
        message = ""

    location = extract_source_location(traceback_text)

    return {
        "exception_type": exception_type,
        "message": message,
        "file": location["file"],
        "line": location["line"],
        "error": None
    }

result = get_exception_line(sample)
print(result)