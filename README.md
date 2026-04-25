# DEPS Export Service Generator

Generator that creates new DEPS export services.


## How to use

- [ ] Install Cookiecutter (`pip install cookiecutter`)
- [ ] Install poetry to lock dependencies (`pip install poetry`)
- [ ] Run service creation (`python -m cookiecutter git+ssh://git@github.com:epam/deps-export-service-generator.git`)

## Naming instruction

- product_name - name of product like "google", "openai" (can be empty)
- project_prefix - prefix of project ("deps" in case it is an inner deps service)
- project_name - name of project, should not start with "deps"
- project_slug - project name in kebab-case
- pkg_name - package name in snake_case
- class_name - project name in CamelCase
- project_version - version of project
- project_short_description - short description of project
- docker_base_image - docker python image that should be used
- add_unified_data - boolean value to add unified-data dependency and unifier proxy (by default: no) 
- add_extracted_data - boolean value to add extracted-data dependency and extraction proxy (by default: no)
- add_parsing - boolean value to add parsing proxy (by default: no)
- add_metadata - boolean value to add document proxy (by default: no)
- add_filestorage - boolean value to add filestorage proxy (by default: no)


## Python dependencies

Generator lock python dependencies (`poetry` must be installed) and save them into the `requirements.txt` file. 

## Prior to deployment

- add service-related secrets to Vault secret storage (to use with vault_settings: enabled: true):
  - log-related secret (with keys key 'telemetry_secrets')
  - as the case maybe, other secrets related to environment variables
