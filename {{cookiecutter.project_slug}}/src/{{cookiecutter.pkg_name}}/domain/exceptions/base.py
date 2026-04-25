__all__ = ["{{ cookiecutter.class_name }}Exception", "NotFoundError"]


class {{ cookiecutter.class_name }}Exception(Exception):
    code = "{{ cookiecutter.pkg_name }}_exception"


class NotFoundError({{ cookiecutter.class_name }}Exception):
    code = "not_found_error"
