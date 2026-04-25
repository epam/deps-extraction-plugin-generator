# DEPS extraction plugin

## Description
Extractor package that could be used in extraction plugins

## Requirements

* [Docker](https://www.docker.com/).
* [Docker Compose](https://docs.docker.com/compose/install/).
* [Poetry](https://python-poetry.org/) for Python package and environment management.
* [Make](https://www.gnu.org/software/make/) (Alternative for Windows: [Chocolatey](https://chocolatey.org/install))

## Local development

### General workflow

By default, the dependencies are managed with [Poetry](https://python-poetry.org/), go there and install it.
Default local plugin's run requires `Docker`, `Docker Compose` and `Make`. Install it too.


### Prerequirements

After clonning the repo you need to execute
```bash
git submodule update --init --recursive
```


#### First passthroughs

To run default plugin locally, you need go to the root of repo and
1. [Develop your extraction plugin](#developing-plugin)
2. Login to docker `docker login artifactory-host`
3. Run in terminal `docker-compose build`
4. Run in terminal `make run-plugin`
5. Open url `https://dev-host/documents` in browser
6. Upload document (select type "Test", engine "Tesseract", language "English", select checkbox "Send to extraction:")
7. Wait until document gets the state `Ready` (you should refresh DEPS page manually)
8. Open document in DEPS and check that extracted data is shown on the UI
9. To send document to extraction again open document, open dropdown menu and select "Extract Data",
   or open `https://dev-host/documents` page, check document with checkbox, open dropdown menu and select "Extract Data"


#### Service configuration

There is a file located at `deps-playground/etc/env/.dev.env`, where you can setup your own urls or just leave default settings to remote services.

There are following variables:
  * QUEUE_NAME - *Optional*. You document type wasn't set, queue name sets default listening queue
  * CELERY_BROKER_URL - url to celery broker (default, (temporary) url to local *develop* version of rabbitmq)
  * CELERY_BACKEND_URL - url to celery backend (default, (temporary) url to local *develop* version of redis)
  * CORLEONE_API_URL - url to corleone, a.k.a extraction manager (default, (temporary) url to local *develop* version of corleone)
  * OCR_SERVICE_URL - url to ocr (default, url to remote ocr from instance of deps https://dev-host/api/ocr/v1/extract-text)
  * FILE_STORAGE_URL - url to file storage
  * VERIFY_SSL - *Optional*. Check SSL certificates during requests (True by default)


#### Running plugin

You can run plugin with implementation in `deps-playground/src/{{ cookiecutter.pkg_name }}/plugin.py` or run jupyter-notebook where you can run/stop plugin interactively.

To run plugin with file-implementation run in terminal

```bash
$ make run-plugin
```

To run plugin with jupyter-implementation run in terminal

Password: `deps-playground`
```bash
$ make run-jupyter
```

Then follow the link to jupyter-notebook which will be printed in the terminal and read instructions in template jupyter-notebook.

#### Running plugin without Docker

If something goes wrong, see [troubleshooting](#troubleshooting) section for help.

##### macOS

1. Install [Poetry](https://python-poetry.org/docs/#osx--linux--bashonwindows-install-instructions)

```
curl -sSL https://raw.githubusercontent.com/python-poetry/poetry/master/get-poetry.py | python -
```

To use poetry in the current shell after the installation, run the command:

```
source $HOME/.poetry/env
```

2. Go to src folder and install all dependencies

```
cd src && poetry install
```

3. Add all necessary environment variables

See [service configuration](#service-configuration) for more info about the existing variables.
You can automatically add all variables from `.env` file using these commands (path to `.env` file may be different):

```
set -o allexport
source ../etc/deps-extraction-plugin/env/.dev.env
set +o allexport
```

If you want to add a new variable or change the value of any existing one, you can do it manually:

```
export VERIFY_SSL=false
```

Note, that these variables will be added only for the current shell process.
If you reload your shell or open a new one, you'll need to add all variables again.

4. Run the plugin service

```
poetry run python {{ cookiecutter.pkg_name }} listen
```

The plugin [you’ve developed](#developing-plugin) will be registered.
Connection to rabbitMQ will be established.
If everything goes ok, you’ll see a message like this:

```
[2021-07-09 17:03:25,721: INFO/MainProcess] celery@deps-capo.None ready.
```

If not, see [troubleshooting](#troubleshooting) section for help.

5. Perform the steps 5-9 from the [first passthroughs](#first-passthroughs) section if needed. Note, that all urls depend on the current project configuration and may be different


#### Developing plugin

Look at file `deps-playground/src/{{ cookiecutter.pkg_name }}/plugin.py`.
The main parts of the ExtractionPlugin are the following sections:
  * document_type
  * Method `evaluate`
  * Method `train` (will be implemented in the future releases)

##### Document type

It is a place to define which document_type this plugin will apply. If document_type is not set, the plugin will be default.

##### Method evaluate

It is a place for rocket science what my father never dreamed of.
Method accepts list of `FileModel`'s as one parameter, which is representing pages of document for extraction. Each `FileModel` have attribute named `content` - the image of page as raw bytes.
The second parameter is `DocumentTypeModel`. It should be the same as `document_type` class's attribute, but `engine` and `language` may be different.
Method should return list of `ExtractionDataFieldModel`, what is a representation of fields you extract.


##### Method train

Currently, it is not supported. By the way, in the future it will be second place for rocket science what...


##### Using ocr

In the constructor of the plugin the ocr_service is initialized. So, you are able to use ocr_service's `extract_text` method in plugin's `evaluate` method.
Method accepts some image representation as bytes and return list of `TextLine` (container of `WordBox`'s - representing of words on image (rect, content and confidence)). Example of usage:
```python
ocr_result: List[TextLine] = self._ocr_service.extract_text(
    image.content,
    ocr_engine=OCREngineEnum(doc_type.engine),
    language=doc_type.language
)
```

P.S. You are free to send only subsurface of the init image. Do not forget to convert subimage to bytes.


#### Tables extraction

You can extract tables using TableService in Jupyter Notebook playground.
1. Login to docker and run playground:

```bash
docker login artifactory-host
docker-compose build
make run-jupyter
```
2. Open playground in browser (host and port may be different, see previous command output), enter the password (see [running plugin](#running-plugin) section), open `tables_for_extraction` folder and upload the file you need to extract tables from:

```
http://localhost:8888/playground/tree/tables_for_extraction
```

![Upload files](README_upload_files.png)

3. Go back to playground root folder, open notebook (`Extraction_plugin_playground.ipynb`) and go to `Working with tables` section.

You can set environment variables in the first cell.
Second cell is for setting up TableService - an adapter for Tables API.
TablesExtractor class helps with settings, logging and error handling. You can change it by your needs.
You can add other TableService methods to TablesExtractor.
To see all available methods call `help(TableService)` (see the last cell).

You need to run these cells before sending any requests!

4. In the next cell set the path to the file you've uploaded earlier, set request parameters (if needed) and run the cell.
You should get the list of extracted tables.

#### New development requirements

If you need some extra dependencies for your plugin, for example `torch`, you can run
```bash
make shell
poetry add torch
```

If you need system dependencies for your plugin, for example `libhdf5-dev`, add to `deps-playground/etc/deps-extraction-plugin/Dockerfile`
```bash
PUN apt-get -y install libhdf5-dev
```

then you need rebuild your plugin by command
```bash
docker-compose build
```


### Useful links:
deps-instance: https://dev-host/documents \
deps-corleone Swagger: https://dev-host/api/v1/docs \
deps-ocr Swagger: https://dev-host/api/ocr/docs \
deps-tables Swagger: https://dev-host/api/tables/docs

### Troubleshooting

* The following errors occur during plugin registration:
```
PluginRegistrationError: b'{"message":"Unable to update \'fields\' of document type. Already registered fields cannot be changed or deleted: 123"}'
```

```
PluginRegistrationError: b'{"message":"Already registered document type cannot be changed"}'
```
The document type you're trying to register has already been registered, and you've modified of deleted one or more of its fields.
You can only add new fields, but not change or delete the old ones.
You need either to register a new plugin with a new document type, or to change your document type fields to align them with already registered.
See [developing](#developing-plugin) section for more info.

#### Linux & macOS

* command not found: poetry (while running without docker)

It means that your `$PATH` variable does not contain path to the Poetry.
You can run command to add it temporary for the current shell:

```
source $HOME/.poetry/env
```

Or you can manually add the `$HOME/.poetry/bin` value to your `$PATH` variable (see [question on SO](https://stackoverflow.com/questions/60768676/what-is-the-default-install-path-for-poetry) for mac).


#### Windows
<bug with end of lines in entrypoint.sh and wait-for.sh>
<bug with shebang in entrypoint.sh and wait-for.sh>
<bug with no-founding pypi.org during build>

