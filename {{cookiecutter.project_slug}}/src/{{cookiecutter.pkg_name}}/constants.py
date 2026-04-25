PROJECT_NAME = "{{ cookiecutter.project_slug }}"
DESCRIPTION = "{{ cookiecutter.project_short_description }}"

DOCUMENTS_EXCHANGER = "Documents"
BATCH_EXCHANGER = "Batch"
FILES_EXCHANGER = "File"

EVENTS_QUEUE = "{{ cookiecutter.project_slug }}-events"
COMMANDS_QUEUE = "{{ cookiecutter.project_slug }}-commands"

COMMANDS_CHANNEL = "{{ cookiecutter.class_name }}Commands"
COMMANDS_REPLIES_CHANNEL = "{{ cookiecutter.class_name }}CommandsReplies"
