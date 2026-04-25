#!/bin/bash

echo "Initializing git repository"
git init
{% if cookiecutter.product_name %}
remote_repo=git@github.com:epam-{{ cookiecutter.project_prefix }}/{{cookiecutter.product_name}}/{{cookiecutter.project_slug}}.git
{% else %}
remote_repo=git@github.com:epam-{{ cookiecutter.project_prefix }}/{{cookiecutter.project_slug}}.git
{% endif %}

echo "Setting up remote to $remote_repo"
git remote add origin $remote_repo
git checkout -b develop
echo "Adding submodules"
git submodule add git@github.com:epam/deps-pipelines.git vendors/deps-pipelines
git submodule add git@github.com:epam/deps-message-flow.git vendors/deps-message-flow
git submodule add git@github.com:epam/deps-observability-instrumentation.git vendors/deps-observability-instrumentation

{% if cookiecutter.add_unified_data %}
git submodule add git@github.com:epam/deps-unified-data.git vendors/deps-unified-data
{% else %}
rm -rf src/{{ cookiecutter.pkg_name }}/infrastructure/services/proxies/unifier.py
{% endif %}

{% if cookiecutter.add_extracted_data %}
git submodule add git@github.com:epam/deps-extracted-data.git vendors/deps-extracted-data
{% else %}
rm -rf src/{{ cookiecutter.pkg_name }}/infrastructure/services/proxies/extraction.py
{% endif %}

{% if cookiecutter.add_parsing %}
git submodule add git@github.com:epam/deps-document-layout.git vendors/deps-document-layout
{% else %}
rm -rf src/{{ cookiecutter.pkg_name }}/infrastructure/services/proxies/parsing.py
{% endif %}

{% if not cookiecutter.add_metadata %}
rm -rf src/{{ cookiecutter.pkg_name }}/infrastructure/services/proxies/document.py
{% endif %}

{% if not cookiecutter.add_filestorage %}
rm -rf src/{{ cookiecutter.pkg_name }}/infrastructure/services/proxies/file_storage.py
{% endif %}

git submodule update --init --recursive
{% if cookiecutter.product_name %}
sed -i -e 's|git@github.com:epam|../..|g' .gitmodules
{% else %}
sed -i -e 's|git@github.com:epam|..|g' .gitmodules
{% endif %}

git add --all
git commit -m "Initial commit"
while true; do
    read -p "Do you want to push initial commit to $remote_repo. Make sure it exists and you have access to it y/n " yn
    case $yn in
        [Yy]* ) git push --set-upstream origin develop; break;;
        [Nn]* ) break;;
        * ) echo "Please answer yes or no.";;
    esac
done
echo "Successfully completed! New export service is located at $(pwd)/{{ cookiecutter.project_slug }}"
echo "Use cd {{ cookiecutter.project_slug }}"
