#!/bin/bash

echo "Initializing git repository"
remote_repo=git@github.com:epam/deps-{{cookiecutter.project_slug}}.git
git init
git remote add origin $remote_repo
echo "Setting up remote to $remote_repo"
echo "Adding submodules"
git submodule add git@github.com:epam/deps-el-chyn.git vendors/deps-el-chyn
git submodule add git@github.com:epam/deps-pipelines.git vendors/deps-pipelines
git submodule update --init --recursive
sed -i -e 's|git@github.com:epam|../..|g' .gitmodules
git checkout -b develop >> /dev/null
git add . >> /dev/null
git commit -m "Initial commit" >> /dev/null
while true; do
    read -p "Do you want to push initial commit to $remote_repo. Make sure it exists and you have access to it y/n " yn
    case $yn in
        [Yy]* ) git push --set-upstream origin develop; break;;
        [Nn]* ) break;;
        * ) echo "Please answer yes or no.";;
    esac
done
echo "Successfully completed! New plugin is located at {{ cookiecutter.project_slug }}"
echo "Use  cd {{ cookiecutter.project_slug }}"
