from {{ cookiecutter.pkg_name }}.domain.exceptions import AuthError
from {{ cookiecutter.pkg_name }}.infrastructure.access_management import user


def get_current_user_tenant() -> str:
    current_user = user.get(None)
    if current_user is None:
        raise AuthError("No user token provided")
    return current_user["organisation"]
