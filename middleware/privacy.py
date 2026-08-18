from copy import deepcopy


def redact_sensitive_data(data):
    """
    Recursively redact sensitive information from dictionaries and lists.
    """

    if isinstance(data, dict):

        data = deepcopy(data)

        sensitive_fields = [
            "email",
            "phone",
        ]

        for key in sensitive_fields:
            if key in data:
                data[key] = "[REDACTED]"

        for key, value in data.items():
            data[key] = redact_sensitive_data(value)

        return data

    elif isinstance(data, list):
        return [redact_sensitive_data(item) for item in data]

    return data