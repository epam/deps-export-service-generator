from {{ cookiecutter.pkg_name }}.domain.exceptions import {{ cookiecutter.class_name }}Exception

__all__ = ["ProxyRequestError"]


class ProxyRequestError({{ cookiecutter.class_name }}Exception):
    code = "proxy_request_error"
