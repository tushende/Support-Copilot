# Model comparison: all answers

## Task: summarise

> Summarise in 2 sentences: Customers on annual plans can request a refund within 30 days of purchase. Monthly plans can be refunded only within 7 days. Duplicate charges are always refunded in full within 5 business days.

### main (gemini-3.8-flash): 3.26s, 37 output tokens

Refunds must be requested within 30 days for annual plans and within 7 days for monthly plans. In contrast, duplicate charges are always fully refunded within 5 business days.

### small (gemini-3.5-flash-lite): 0.51s, 39 output tokens

Customers on annual plans can request a refund within 30 days, while monthly plan refunds are limited to 7 days. Additionally, duplicate charges are always fully refunded within 5 business days.

### older (gemini-3.1-flash-lite): 1.36s, 39 output tokens

Annual plans are eligible for refunds within 30 days of purchase, while monthly plans must be requested within 7 days. Additionally, all duplicate charges are fully refunded within 5 business days.

## Task: extract

> Extract customer name, order id and issue as JSON from: 'Hi, this is Priya Nair, order 88213 arrived with a cracked screen.'

### main (gemini-3.8-flash): 4.29s, 47 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "arrived with a cracked screen"
}
```

### small (gemini-3.5-flash-lite): 0.64s, 47 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "arrived with a cracked screen"
}
```

### older (gemini-3.1-flash-lite): 1.32s, 44 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "cracked screen"
}
```

## Task: reason

> A ticket was opened at 10:00 with a 4 hour first-response SLA. Support replied at 13:45. Was the SLA met? Explain in one sentence.

### main (gemini-3.8-flash): 3.75s, 31 output tokens

Yes, the SLA was met because the support team replied in 3 hours and 45 minutes, which is within the 4-hour limit.

### small (gemini-3.5-flash-lite): 0.54s, 45 output tokens

Yes, the SLA was met because the support team replied at 13:45, which is 3 hours and 45 minutes after the ticket was opened, falling well within the 4-hour limit.

### older (gemini-3.1-flash-lite): 1.38s, 35 output tokens

Yes, the SLA was met because the support team replied at 13:45, which is 15 minutes before the 14:00 deadline.

## Task: code

> Write a Python function is_valid_order_id(s) that returns True for strings of exactly 5 digits. Include 3 pytest tests.

### main (gemini-3.8-flash): 41.79s, 401 output tokens

Here is the Python function along with the `pytest` test cases.

### Code (`order_utils.py`)

```python
def is_valid_order_id(s: str) -> bool:
    """Returns True if the input string consists of exactly 5 digits."""
    return isinstance(s, str) and len(s) == 5 and s.isdigit()
```

### Tests (`test_order_utils.py`)

```python
import pytest
from order_utils import is_valid_order_id


def test_valid_order_id():
    """Test that valid 5-digit strings return True."""
    assert is_valid_order_id("12345") is True
    assert is_valid_order_id("00000") is True


def test_invalid_length():
    """Test that strings with fewer or more than 5 digits return False."""
    assert is_valid_order_id("1234") is False  # too short
    assert is_valid_order_id("123456") is False  # too long
    assert is_valid_order_id("") is False  # empty string


def test_non_digit_characters():
    """Test that 5-character strings with non-digits return False."""
    assert is_valid_order_id("12a45") is False
    assert is_valid_order_id("abcde") is False
    assert is_valid_order_id("12 45") is False
    assert is_valid_order_id("-1234") is False
```

### How to Run
Ensure you have `pytest` installed (`pip install pytest`), then run:
```bash
pytest test_order_utils.py
```

### small (gemini-3.5-flash-lite): 0.97s, 282 output tokens

Here is the Python function along with the pytest tests.

```python
import pytest


def is_valid_order_id(s: str) -> bool:
    """Returns True if the string s consists of exactly 5 digits, False otherwise."""
    return isinstance(s, str) and s.isdigit() and len(s) == 5


# --- Pytest Tests ---


def test_valid_order_id():
    # Exactly 5 digits should return True
    assert is_valid_order_id("12345") is True
    assert is_valid_order_id("00000") is True


def test_invalid_length_order_id():
    # Less than or greater than 5 digits should return False
    assert is_valid_order_id("1234") is False
    assert is_valid_order_id("123456") is False


def test_invalid_characters_order_id():
    # Non-digit characters or empty strings should return False
    assert is_valid_order_id("1234a") is False
    assert is_valid_order_id("12-45") is False
    assert is_valid_order_id("") is False
```

### older (gemini-3.1-flash-lite): 1.83s, 413 output tokens

Here is the Python function and the corresponding `pytest` tests.

### The Function

```python
def is_valid_order_id(s):
    """
    Returns True if the string consists of exactly 5 digits, False otherwise.
    """
    return isinstance(s, str) and len(s) == 5 and s.isdigit()
```

### The Tests

You can save the following code in a file named `test_order_id.py` and run it using the command `pytest`.

```python
import pytest
from your_filename import is_valid_order_id  # Replace your_filename with the actual name of your file

def test_valid_order_id():
    # Test a valid 5-digit string
    assert is_valid_order_id("12345") is True

def test_invalid_length():
    # Test a string that is too short
    assert is_valid_order_id("123") is False
    # Test a string that is too long
    assert is_valid_order_id("123456") is False

def test_invalid_characters():
    # Test a string containing letters
    assert is_valid_order_id("12a45") is False
    # Test a string containing special characters
    assert is_valid_order_id("12-45") is False
```

### Explanation:
1.  **`isinstance(s, str)`**: Ensures the input is actually a string (prevents errors if an integer is passed).
2.  **`len(s) == 5`**: Checks that the string length is exactly 5 characters.
3.  **`s.isdigit()`**: Checks that every character in the string is a number (0-9). This handles cases where the string might contain letters or symbols.

## Task: translate

> Translate to Hindi and to French: 'Your refund will be processed within 5 business days.'

### main (gemini-3.8-flash): 12.11s, 141 output tokens

Here are the translations:

**Hindi:**
आपका रिफ़ंड 5 कार्य दिवसों के भीतर संसाधित कर दिया जाएगा। 
*(Transliteration: Aapka refund 5 kaary divason ke bheetar sansaadhith kar diya jaayega.)*

*Note: In everyday spoken Hindi, this simpler version is often used:*
आपका रिफ़ंड 5 वर्किंग दिनों के अंदर आ जाएगा। 
*(Aapka refund 5 working dino ke andar aa jaayega.)*

**French:**
Votre remboursement sera traité sous 5 jours ouvrés. 
*(Or: "...dans un délai de 5 jours ouvrables.")*

### small (gemini-3.5-flash-lite): 0.67s, 61 output tokens

**Hindi:** 
आपका रिफ़ंड 5 कार्य दिवसों के भीतर प्रोसेस कर दिया जाएगा। 
*(Aapka refund 5 karya divson ke bhitar process kar diya jayega.)*

**French:** 
Votre remboursement sera traité dans les 5 jours ouvrés.

### older (gemini-3.1-flash-lite): 1.06s, 69 output tokens

Here are the translations:

**Hindi:**
"आपका रिफंड 5 कार्य दिवसों के भीतर प्रोसेस कर दिया जाएगा।"
*(Aapka refund 5 karya divason ke bheetar process kar diya jayega.)*

**French:**
"Votre remboursement sera traité dans un délai de 5 jours ouvrables."
