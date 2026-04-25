{% if cookiecutter.add_metadata %}from .document import *{% endif %}
{% if cookiecutter.add_extracted_data %}from .extraction import *{% endif %}
{% if cookiecutter.add_filestorage %}from .file_storage import *{% endif %}
{% if cookiecutter.add_unified_data %}from .unifier import *{% endif %}
{% if cookiecutter.add_parsing %}from .parsing import *{% endif %}

__all__ = [
    {% if cookiecutter.add_metadata %}*document.__all__,{% endif %}
    {% if cookiecutter.add_extracted_data %}*extraction.__all__,{% endif %}
    {% if cookiecutter.add_filestorage %}*file_storage.__all__,{% endif %}
    {% if cookiecutter.add_unified_data %}*unifier.__all__,{% endif %}
    {% if cookiecutter.add_parsing %}*parsing.__all__,{% endif %}
]
