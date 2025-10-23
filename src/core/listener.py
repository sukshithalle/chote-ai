def listen_text_mode():
    """Fallback text input when mic cannot be used."""
    query = input("Type your command: ").strip().lower()
    return query
