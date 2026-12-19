"""Offline password policy checks; never transmits credentials."""
__version__ = "2.0.0"
_COMMON = frozenset({'password','password123','123456789012345','qwerty123456789','letmein','admin','iloveyou','password12345678','123456789','1234567890'})

def check_pass(pw: str, email: str = '', username: str = '', *, min_length: int = 15) -> list[str]:
    """Return policy violations. An empty list does not guarantee strength."""
    if not all(isinstance(v, str) for v in (pw, email, username)):
        raise TypeError('Password, email and username must be strings')
    if not isinstance(min_length, int) or isinstance(min_length, bool) or min_length < 1:
        raise ValueError('min_length must be a positive integer')
    errors = []
    if len(pw) < min_length:
        errors.append(f'Your password must be at least {min_length} characters long')
    folded = pw.casefold()
    if folded in _COMMON:
        errors.append('Your password is a commonly used password')
    identifiers = {v.casefold() for v in (email, username, email.partition('@')[0]) if v}
    if folded in identifiers:
        errors.append('Your password must not be the same as your username or email address')
    if pw and len(set(pw)) == 1:
        errors.append('Your password must not consist of a single repeated character')
    return errors
