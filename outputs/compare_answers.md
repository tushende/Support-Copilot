# Model comparison: all answers

## Task: summarise

> Summarise in 2 sentences: Customers on annual plans can request a refund within 30 days of purchase. Monthly plans can be refunded only within 7 days. Duplicate charges are always refunded in full within 5 business days.

### main (gemini-3.8-flash): 75.27s, 38 output tokens

Refunds can be requested within 30 days of purchase for annual plans and within 7 days for monthly plans. Additionally, duplicate charges are always fully refunded within 5 business days.

### small (gemini-3.5-flash-lite): 0.94s, 39 output tokens

Customers on annual plans can request a refund within 30 days, while monthly plan refunds are limited to 7 days. Additionally, duplicate charges are always fully refunded within 5 business days.

### older (gemini-3.1-flash-lite): 2.09s, 39 output tokens

Annual plans are eligible for refunds within 30 days of purchase, while monthly plans must be requested within 7 days. Additionally, all duplicate charges are fully refunded within 5 business days.

## Task: extract

> Extract customer name, order id and issue as JSON from: 'Hi, this is Priya Nair, order 88213 arrived with a cracked screen.'

### main (gemini-3.8-flash): 51.16s, 44 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "cracked screen"
}
```

### small (gemini-3.5-flash-lite): 0.47s, 44 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "cracked screen"
}
```

### older (gemini-3.1-flash-lite): 1.10s, 44 output tokens

```json
{
  "customer_name": "Priya Nair",
  "order_id": "88213",
  "issue": "cracked screen"
}
```

## Task: reason

> A ticket was opened at 10:00 with a 4 hour first-response SLA. Support replied at 13:45. Was the SLA met? Explain in one sentence.

### main (gemini-3.8-flash): 50.99s, 28 output tokens

Yes, the SLA was met because the response time of 3 hours and 45 minutes was within the 4-hour limit.

### small (gemini-3.5-flash-lite): 0.63s, 52 output tokens

Yes, the SLA was met because the support team replied at 13:45, which is 3 hours and 45 minutes after the ticket was opened at 10:00, falling well within the 4-hour limit.

### older (gemini-3.1-flash-lite): 1.37s, 35 output tokens

Yes, the SLA was met because the support team replied at 13:45, which is 15 minutes before the 14:00 deadline.

## Task: code

> Write a Python function is_valid_order_id(s) that returns True for strings of exactly 5 digits. Include 3 pytest tests.

### main (gemini-3.8-flash): 43.74s, 361 output tokens

Here is the Python function along with the pytest tests:

```python
import pytest


def is_valid_order_id(s: str) -> bool:
    """Returns True if the string consists of exactly 5 digits, False otherwise."""
    return isinstance(s, str) and len(s) == 5 and s.isdigit()


# --- Pytest Tests ---


def test_valid_order_id():
    """Test standard valid 5-digit strings, including those with leading zeros."""
    assert is_valid_order_id("12345") is True
    assert is_valid_order_id("00123") is True


def test_invalid_length():
    """Test strings that have fewer or more than 5 digits."""
    assert is_valid_order_id("1234") is False  # 4 digits
    assert is_valid_order_id("123456") is False  # 6 digits
    assert is_valid_order_id("") is False  # empty string


def test_non_digit_characters():
    """Test 5-character strings that contain non-digit characters."""
    assert is_valid_order_id("12a45") is False
    assert is_valid_order_id(" 1234") is False
    assert is_valid_order_id("1234!") is False
```

### How to run the tests:
Save the code into a file named `test_order.py` and run it from your terminal:
```bash
pytest test_order.py
```

### small (gemini-3.5-flash-lite): 1.51s, 430 output tokens

Here is the Python function along with the `pytest` tests.

### The Code

```python
def is_valid_order_id(s: str) -> bool:
    """Returns True if the string consists of exactly 5 digits, False otherwise."""
    return isinstance(s, str) and s.isdigit() and len(s) == 5
```

### Pytest Tests

To run these tests, make sure you have `pytest` installed (`pip install pytest`) and save the code in a file named `test_order.py`.

```python
import pytest
from order import is_valid_order_id  # Assuming the function is in order.py


@pytest.mark.parametrize(
    "valid_id",
    [
        "12345",
        "00000",
        "98765",
    ],
)
def test_is_valid_order_id_success(valid_id):
    assert is_valid_order_id(valid_id) is True


@pytest.mark.parametrize(
    "invalid_id",
    [
        "1234",  # Too short (4 digits)
        "123456",  # Too long (6 digits)
        "1234a",  # Contains a letter
        "12 34",  # Contains a space
        "",  # Empty string
    ],
)
def test_is_valid_order_id_failure(invalid_id):
    assert is_valid_order_id(invalid_id) is False


def test_is_valid_order_id_non_string():
    # Ensuring non-string inputs return False gracefully
    assert is_valid_order_id(12345) is False  # type: ignore
    assert is_valid_order_id(None) is False  # type: ignore
```

### older (gemini-3.1-flash-lite): 2.04s, 413 output tokens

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

### main (gemini-3.8-flash): 33.14s, 122 output tokens

Here are the translations:

**Hindi:**
आपका रिफंड 5 कार्य दिवसों के भीतर संसाधित कर दिया जाएगा। 
*(Romanized: Aapka refund 5 kaarya divason ke bheetar sansaadhit kar diya jaayega.)*

*Note: In everyday spoken Hindi, it is more natural to say:*
"आपका रिफंड 5 वर्किंग दिनों (working days) के अंदर प्रोसेस कर दिया जाएगा।"

---

**French:**
Votre remboursement sera traité dans un délai de 5 jours ouvrés (or *jours ouvrables*).

### small (gemini-3.5-flash-lite): 0.69s, 90 output tokens

Here is the translation of **"Your refund will be processed within 5 business days."**:

*   **Hindi:** आपका रिफ़ंड 5 कार्य दिवसों (business days) के भीतर प्रोसेस कर दिया जाएगा।
    *(Transliteration: Aapka refund paanch karya divson ke bhitar process kar diya jayega.)*

*   **French:** Votre remboursement sera traité dans un délai de 5 jours ouvrés.

### older (gemini-3.1-flash-lite): 1.40s, 69 output tokens

Here are the translations:

**Hindi:**
"आपका रिफंड 5 कार्य दिवसों के भीतर प्रोसेस कर दिया जाएगा।"
*(Aapka refund 5 karya divason ke bheetar process kar diya jayega.)*

**French:**
"Votre remboursement sera traité dans un délai de 5 jours ouvrables."
