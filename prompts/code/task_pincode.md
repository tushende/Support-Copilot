# Code task: pincode

ROLE: You are a careful senior Python developer who writes clean, tested code.
OBJECTIVE: Write a module named pincode with a function is_valid_pincode(code: str) -> bool.
CONTEXT:
- An Indian PIN code is exactly 6 digits and does not start with 0.
- Spaces at the start or end should be ignored (" 400001 " is valid).
- Anything else (letters, 5 or 7 digits, None, empty string) returns False and never raises an error.
- Python 3.12, standard library only, no regular expressions.
FORMAT:
- code: the full module, with type hints and a docstring.
- tests: a pytest file that starts with "from pincode import is_valid_pincode" and has at least 8 test functions, including edge cases.
- explanation: 3 to 5 short lines.
