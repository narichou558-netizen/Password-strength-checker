import argparse
import getpass
from . import check_pass, __version__

def main() -> int:
    parser = argparse.ArgumentParser(description='Password Strength Checker - offline policy validation')
    parser.add_argument('--version', action='version', version=__version__)
    parser.add_argument('--username', default='')
    parser.add_argument('--email', default='')
    args = parser.parse_args()
    try:
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            password = getpass.getpass('Password: ')
    except (EOFError, KeyboardInterrupt, getpass.GetPassWarning):
        print('\nUnable to read password securely.')
        return 2
    errors = check_pass(password, args.email, args.username)
    if errors:
        for error in errors:
            print(error)
        return 1
    print('Password passes basic local policy checks (not a guarantee of strength).')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
