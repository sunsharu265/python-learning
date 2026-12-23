"""
validation.py - checks a JSON body. Shared by every CRUD file.

Each CRUD class lists its fields and their type, for example:
    FIELDS = {"product_name": str, "category": str, "price": float, "stock": int}

    str   -> text, not empty
    int   -> whole number, 0 or more      (5)
    float -> any number, 0 or more        (5 or 5.5)
"""


def check_fields(data, fields):
    """Return an error message, or None if the data is fine."""
    if not isinstance(data, dict):
        return "Send a JSON object in the body"

    for field, kind in fields.items():
        if field not in data:
            return f"{field} is required"
        value = data[field]

        # In Python, True/False count as numbers, so they are refused first.
        if isinstance(value, bool):
            return f"{field} must not be true/false"
        if kind is str and (not isinstance(value, str) or not value.strip()):
            return f"{field} must be text"
        if kind is int and (not isinstance(value, int) or value < 0):
            return f"{field} must be a whole number, 0 or more"
        if kind is float and (not isinstance(value, (int, float)) or value < 0):
            return f"{field} must be a number, 0 or more"

    return None
