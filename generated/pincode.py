def is_valid_pincode(code: str) -> bool:
    """Check if a given string is a valid Indian PIN code."""
    if not isinstance(code, str):
        return False
    cleaned = code.strip()
    if len(cleaned) != 6:
        return False
    if cleaned.startswith("0"):
        return False
    return cleaned.isdigit()

