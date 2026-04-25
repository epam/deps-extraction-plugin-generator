# Extraction Plugin Generator
## Glossary

#### Document Type
The `DocumentType` defines the schema of documents, specifying which fields are expected to be extracted and their types.

#### Extractor
The **Extractor** specifies how documents of a particular [**Document Type**](#document-type) are extracted.

Extractor could one of the following types:
- **None**: No extraction occurs; only AI-generated fields are created if defined.
- **Prototype**: The system parses document key-value pairs using intelligent cloud engines. Only the keys specified in the extractor configuration are saved.
- **Template**: Data extraction utilizes the consistent geometric layout of pages to capture information reliably.
- **Plugin**: Extracted information is accessed through specific plugins, leveraging technologies like machine learning (ML), large language models (LLMs), or custom business logic.

#### Extractor Field
An Extraction Field is a configured description of a specific field to be extracted from a document, created within an [Extractor](#extractor).
The main information Extractor Field stores is:
- `code` - a unique identifier for mapping [Extractor Field](#extracted-field) with [Extracted Field](#extracted-field).
- `field_type` - the expected content type for display and extraction purposes

#### Extracted Data
An `ExtractedData` object contains plain text, lists, key-value pairs and tables collected from a document during the extraction phase. Is serves as a container for [Extracted Fields](#extracted-field).

#### Extracted Field
An Extracted Data Field is an object that contains the extracted value of a specific [Document Type Field](#document-type-field) from a particular document, along with its coordinates and confidence level.
Here are Extracted Data Field main attributes:
- `field_code` - The code of the related [Document Type Field](#document-type-field).
- `data` - An object that contains extracted information.

The data can be in one of the following formats:

##### String
This is an object of the `GenericData` class, which stores string-type extracted value along with its confidence and coordinates,

For the user, this field is displayed as a text input field:

> Field Name: <input type="text" placeholder="Extracted Field Value" style="border-radius: 3px; background-color: #f2f2f2; border: 1px solid #ccc; padding: 5px;">

##### Checkbox
This is an instance of `GenericData`, similar to the [String](#string) type field. However, unlike the [String](#string) type, the `value` attribute can only be `bool`.
For the user, this field looks like a checkbox field:
> Field Name: <input type="checkbox" style="border-radius: 3px; background-color: #f2f2f2; border: 1px solid #ccc; padding: 5px;">

##### Key-Value pair
A Key-Value pair is a data type used when it's necessary to extract two related values.  For example, when parsing a CV, the 'Summary' header might have different labels, such as 'Summary', 'About me', etc. In such cases, a Key-Value pair is valuable:
Both key and value are `GenericData` instances.

For the user, this field looks like this:
> Summary: <input type="text" placeholder="About me" style="border-radius: 3px; background-color: #f2f2f2; border: 1px solid #ccc; padding: 5px;"> <input type="text" placeholder="I need money" style="border-radius: 3px; background-color: #f2f2f2; border: 1px solid #ccc; padding: 5px;"> 

##### Table
The `Table` data type is employed for storing tabular data. It's typically utilized when the original document already contains tabular data and there is a desire to maintain the structure. The Table data type is considerably complex.

For the user it is displayed as: 
> Field Name : <table border="1"><tr><td><input type="text" name="input1" placeholder="value1"></td><td><input type="text" name="input2" placeholder="value2"></td></tr><tr><td><input type="text" name="input3" placeholder="value3"></td><td><input type="text" name="input4" placeholder="value4"></td></tr></table>

##### List of elements
The List of Elements data type accommodates multiple values within a single field. This feature can be highly beneficial when a value appears multiple times within the text and it is uncertain which instance is correct, or when a field is expected to have several attributes.
It is possible to create a list of various data types including:
- [String](#string)
- [Checkbox](#checkbox)
- [Key-Value pairs](#key-value-pair)
- [Tables](#table).

- ⚠️ Keep in mind that the list of tables is currently unstable, and you may encounter issues with its performance and scalability.

#### Extraction Plugin
An Extraction plugin is a microservice designed to build extracted data for a specific [Document Type](#document-type). Usually it doesn't do extraction, but rather working with already extracted raw data and it's main purpose - is to find and map correct values to required [Extracted Fields](#extracted-field). It tend to contain a code, written by Data Science team written by the Data Science team that utilizes machine learning, large language models, or custom business logic.

```mermaid
flowchart TD
    RD[Raw Document Exraction Result]
    EF1[Value 1]
    EF2[Value 2]
    EF3[Value 3]
    ED[Extracted Data]
    OUT[Output]
    RD --> EF1 & EF2 & EF3 --> ED --> OUT
```

#### Extraction Plugin Generator
The Extraction Plugin Generator is a cookiecutter template used for creating new Extraction Plugin microservices. It is designed to streamline the development process by automatically generating the foundational code required for each new plugin.

## Creating a new custom Extraction plugin microservice
To set up and launch a new Extraction Plugin microservice, follow these steps:

1. [Generate a new Extraction plugin](#generate-a-new-custom-extraction-plugin-microservice).
2. Configure all necessary [environment variables](#environment-variables-setup).
3. [Build an image](#building-an-Extraction-plugin-microservice-image)
4. Implement extraction logic.

### Generate a new custom Extraction plugin microservice
To create a new custom Extraction Plugin microservice, follow these steps:
- `pip install cookiecutter` - Install Cookiecutter.
- `python -m cookiecutter git+ssh://github-host/deps-extraction-plugin-generator.git` - Run the plugin generator.

You'll be asked to enter some variables during the service creation process. Here's a brief overview:

|         Variable          |                                              Description                                               |
|:-------------------------:|:------------------------------------------------------------------------------------------------------:|
|       document_type       |              [Document type](#document-type) code to be assigned during plugin connection              |
|       service_name        |                                           Name of the plugin                                           |
|       project_slug        | Snake-case representation of the service name, used for imports. The suggested value is typically used |
|         pkg_name          |                                              Package name                                              |
|      project_version      |                                            Project version                                             |
| project_short_description |                                    Short description of the project                                    |
|     docker_repository     |                             Repository from which to pull the docker image                             |
|     docker_base_image     |                                           Docker base image                                            |

At the end of the project generation, Cookiecutter will offer the option to push the project code to the remote repository `git@github-host/deps-extraction-plugins/<project_slug>.git`. Ensure this repository exists prior to pushing.
If your repository is located elsewhere, you may skip this step and push the code manually.

### Environment variables setup
In the project's root folder, create a `.env` file with the following content:
```shell
REPOSITORY_URL=artifactory-host
API_KEY=
```
To run the project, you must [obtain an API key](#setting-up-a-service-account-and-obtaining-an-api-key)

#### Setting up a service account and obtaining an API key

An API Key is a permanent key used to access DEPS services. Each API Key is associated with a single service account or
user.

To set up a service account and obtain an API key use the IAM service API `https://<env>/api/v5/docs#/Users/get_or_create_user_api_key_api_v5_iam_users_me_api_key_get` of your current
environment. Let's use [DEPS QA environment](https://qa-host/) as an example.

* Open [DEPS QA API documentation page](https://qa-host/api/iam/v1/docs).
* Create a new organisation using `POST /api/v5/iam/organisations` endpoint. Request body:

```json
{
  "pk": "test_organisation",
  "name": "Test Organisation"
}
```

* Set the organisation pk value to the `DEPS_TOKEN_ORGANISATION` environment variable.
* Create a service account using `POST /api/v5/iam/users` endpoint. Request body:

```json
{
  "user": {
    "email": "test@email.com",
    "username": "test_account",
    "firstName": "Test",
    "lastName": "Account",
    "organisation": "test_organisation"
  },
  "createAPIKey": true
}
```

* Copy the `api-key` header value from the response headers. Set this value to the `API-KEY` environment variable.

You can also invite users to your newly created organisation so they can view documents from that organisation:

* Send an invitation to a user you want to add to the organisation using
  `POST /api/v5/iam/organisations/<organisation-pk>/invite` endpoint. Request body:

```json
[
  {
    "email": "user_email@email.com"
  }
]
```

### Building an Extraction plugin microservice image
To build an Extraction Plugin microservice image, follow these steps:
- Install [Make](https://www.gnu.org/software/make/).
- Execute `make build` to start the project build

You can now run the Extraction Plugin!

## Running Extraction Plugin microservice

#### Run tests and CI
- `make format` - Formats the project code.
- `make ci` - Runs the formatter, linter and tests consequently

### Run the Extraction plugin
There are 3 ways to run an Extraction plugin: 
1. [Local Run](#local-run), 
2. [Local Plugin + Cloud DEPS](#local-plugin--cloud-deps),
3. [Cloud Run](#cloud-run) 

All three methods utilize the make run command; however, the configurations vary. When executed, the Extraction Plugin connects to the message queue and registers itself among other extraction plugins. Specifically, it creates a new [Document Type](#document-type).

#### Local run
To run the plugin locally, complete the following steps:
1. Open the file `/etc/<plugin_name>/env/.dev.env`.
2. This file contains placeholders for various service-related parameters such as `DOCUMENT_TYPE_URL`, etc. Fill in these with the correct values for local services. You may leave an environment variable blank if you do not plan to use that particular service.
```dotenv
DOCUMENT_TYPE_URL=http://nginx:8080/api/document-type/v1
UNIFIER_URL=http://nginx:8080/api/unifier/v1
EXTRACTION_URL=http://nginx:8080/api/extraction/v2
OCR_URL=http://nginx:8080/api/ocr/v2
FILE_STORAGE_URL=http://nginx:8080/api/storage/v1
DOCUMENT_URL=http://nginx:8080
NER_URL=http://nginx:8080/api/ner/v1
OMR_URL=http://nginx:8080/api/omr
TABLES_URL=http://nginx:8080/api/tables/v1
PARSING_URL=http://nginx:8080/api/parsing/v1
```
3. [Obtain and set a valid API_KEY from your local IAM service](#setting-up-a-service-account-and-obtaining-an-api-key) 
4. Ensure that all DEPS services are up and running.
5. Execute the command `make run`

#### Local plugin + Cloud DEPS
To operate the plugin locally while connecting it to the active cloud DEPS environment, perform the following steps:
Update the variable values in `/etc/<plugin_name>/env/.dev.env` to match those of the chosen cloud environment. Ensure you also set a [valid API key](#setting-up-a-service-account-and-obtaining-an-api-key) for that environment.
For instance, to link the plugin with the QA environment, modify the variables as follows: 
```dotenv
MESSAGING_DRIVER=<QA env MQ driver>
MESSAGE_BROKER_CONNECTION_STRING=<QA env MQ connection string>
```

```dotenv
DOCUMENT_TYPE_URL=https://qa-host/api/document-type/v1
UNIFIER_URL=https://qa-host/api/unifier/v1
EXTRACTION_URL=https://qa-host/api/extraction/v2
OCR_URL=https://qa-host/api/ocr/v2
FILE_STORAGE_URL=https://qa-host/api/storage/v1
DOCUMENT_URL=https://qa-host
NER_URL=https://qa-host/api/ner/v1
OMR_URL=https://qa-host/api/omr
TABLES_URL=https://qa-host/api/tables/v1
PARSING_URL=https://qa-host/api/parsing/v1
API_KEY=<QA env user api key>
```

#### Cloud run
If you are deploying the service within a Kubernetes environment, ensure to configure the necessary variables within a cluster ConfigMap or Secrets.

## Extraction Plugin Structure
This section provides a brief overview of the structure and features of the Extraction plugin.

### DocumentExtractor Class
The DocumentExtractor class is where the extraction code should be implemented. Let's examine its role and capabilities:
#### The ._build_plugin method
The _build_plugin method is structured as follows:
```python
    @staticmethod
    def _build_plugin() -> Plugin:
        return (
            PluginBuilder.with_name("Just_Do_DEPS_Best")
            .with_engine("TESSERACT")
            .with_language("eng")
            .with_string("string_field_code", "string_field_name")
            .with_key_value_pair("kv_pair_code", "kv_pair_name")
            .with_string_key(CharType.ALPHABETIC)
            .with_string_value(CharType.ALPHABETIC)
            .build()
        )
```
This method facilitates the creation of an extraction plugin with the following specified attributes: 
- specified name (`.with_name`)
- language (`.with_language)
- expected fields (`.with_string`, `.with_enum`, `.with_checkbox`, `.with_date`, `.with_key_value_pair`, `.with_table`, `.with_string_list`, `.with_checkbox_list`, `.with_enum_list`, `.with_key_value_pair_list`, `.with_table_list`)
The .build() method finalizes the build process and generates a Plugin instance.
Upon successful plugin initialization and run, the plugin will create a [Document Type](#document-type) with the [Fields](#document-type-field) specified in the plugin configuration.
For additional examples of plugin construction, please refer to these tests:
- [test_plugin.py](https://github_host/deps-extracted-data/-/blob/develop/tests/plugin/test_plugin.py)
- [Plugin fields of different types tests](https://github_host/deps-extracted-data/-/tree/develop/tests/plugin/fields)

#### The .extract method
The `.extract` method is designed to handle data extraction logic. Here is an example of how it is implemented:
The idea here is to get some data, process it with business logic you've defined, and put the valid values into valid fields with the builder. That's it!
You'll find some example how to get the data from different sources.
##### How to get data from UnifiedData + OCR service
```python
    def extract(
        self,
        document_id: int,
        language: Optional[str] = None,
        engine: Optional[str] = None,
        **kwargs,
    ) -> ExtractedData:
        unified_data: UnifiedData = self._unified_data_client.find_unified_data(document_id)
        for unified_image in unified_data.images:
            image = self._file_downloader.download_content(unified_image.blob_name)
            ocr_text_result = self._ocr_service.extract_text(
                io.BytesIO(image),
                ocr_engine=engine or self.plugin.engine,
                language=language or self.plugin.language,
            )
            value_from_text, confidence, coordinates = some_function_to_get_value(ocr_text_result)
            self.plugin.for_field("string_field_code").add_extracted_data().with_value(
                value_from_text).with_coordinates(coordinates).with_confidence(confidence).build() 
        return self.plugin.make_extracted_data(document_id)
```
##### How to get data from document layout
```python
def extract(
        self,
        document_id: int,
        language: Optional[str] = None,
        engine: Optional[str] = None,
        **kwargs,
    ) -> ExtractedData:
        unified_data = self._unified_data_client.find_unified_data(document_id)
        image_ids = {image.page: image.id for image in unified_data.images}
        layout = self._parsing_proxy.get_document_layout(
            document_id=document_id,
            parsing_type="AZURE_FORM_RECOGNIZER",
            tenant_id=user.get()["organisation"],
            features=["tables"],
        )
        builder = self.plugin.for_field(FIELD_CODE).add_extracted_data()

        for page in layout.pages:
            for table in page.tables:
                builder = (
                    builder.with_element()
                    .with_columns(float(0) for _ in range(table.column_count))
                    .with_rows(float(0) for _ in range(table.row_count))
                    .with_cells(
                        [
                            (
                                cell.content,
                                table.confidence or float("-1"),
                                TableCellCoordinates(
                                    column=cell.column_index,
                                    row=cell.row_index,
                                    column_span=cell.column_span,
                                    row_span=cell.row_span,
                                ),
                                [
                                    SourceBboxCoordinates(
                                        value=image_ids[page.page_number].value,
                                        bboxes=[self._polygone_to_bbox(cell.polygon)],
                                    ),
                                ],
                                None,
                            )
                            for cell in table.cells
                        ],
                    )
                    .with_coordinates(
                        SourceBboxCoordinates(
                            value="",
                            bboxes=[Bbox(x=float(0), y=float(0), w=float(0), h=float(0))],
                        ),
                    )
                )
        builder.build()
        return self.plugin.make_extracted_data(document_id)
```
- [🌐Source](https://github_host/deps-extraction-plugins/deps-tables-plugin/-/blob/master/src/deps_azure_tables/document_extractor.py)

- ℹ️ This code and accompanying diagram exclude any specific business logic, as the implementation details are unique and must be manually created for each case.

#### Extracted Data Builder
- ⚠️ It's essential to use the predefined builder methods for creating extracted data. These builders protect data integrity, enforce dependencies, and prevent errors. Bypassing these methods by using initialization methods directly can lead to widespread issues, often surfacing in other services. About 95% of attempts to sidestep builders result in costly, time-consuming problems.
Here's a quick overview of the plugin extracted data builder.
For each [Extractor field](#extractor-field), you should do the following:
 
0. Find a field value somewhere in the data.
1. Call this with your [Extractor field](#extractor-field) code: 
```python
self.plugin.for_field(field_code).add_extracted_data()
```
2. Pass all necessary data to the builder
If the field is found, the plugin will return this field-specific builder. The builder methods depend on a field type. Let's overview some of them:
##### String field builder
```python
builder.with_value('string_value').with_confidence(0.5).with_coordinates()
```
##### Checkbox field builder
```python
builder.with_value(CheckboxValue.CHECKED).with_confidence(0.5).with_coordinates()
```
The `CheckboxValue` enum should be imported from `deps_extracted_data.model`.

##### Key-Value Pair field builder
For a key-value pair, you should pass the key and values, whose inner builders are [String Field Builder](#string-field-builder) or [Checkbox Field Builder](#checkbox-field-builder).
```python
(builder.with_key('Key value').with_coordinates([]).with_confidence(0.5)
        .with_value('Value value').with_coordinates([])).with_confidence(0.5)
)
``` 
##### Table
Working with tables, you have to pass the relative coordinates of each column line and row line as a list:
```python
builder = builder.with_rows([0.1, 0.5]).with_columns([0.1, 0.5])
```
Then, using the method `.with_cells`, you can fill your table.
- ℹ️ TableCellCoordinates is a dataclass, storing column, row, column_span, row_span.
```python
RawCell = tuple[Content, Confidence, TableCellCoordinates, Coordinates, Union[EntityId, None]]

builder = builder.with_cells([('cell_content', 0.5, TableCellCoordinates(0,0,1,1), ), [], None])
```
##### List of something field builder
While building list-type fields, you have to call `.with_element` to separate list elements. to separate list elements. Element builder methods are the same as for single objects of the corresponding types.
Let's demonstrate it on [String Field Builder](#string-field-builder).
```python
(
        builder
        .with_element().with_value('value1').with_confidence(0.5).with_coordinates([])
        .with_element().with_value('value2').with_confidence(0.6).with_coordinates([])
        .with_element().with_value('value3').with_confidence(0.6).with_coordinates([])
)
```

3. When all field data is passed, call `.build()`. It will add the [Extracted Field](#extracted-field) to the document's [Extracted Data](#extracted-data).  
4. If there are other fields to build, go to step 0.

### Proxies
Instead of attempting to implement functionality yourself, utilize the available proxies. Most likely, the functionality you need has already been developed, so using these can save you time.
Import the necessary proxies from `deps_el_chyn` like so:

```python
from deps_el_chyn import file_storage_proxy, ocr_proxy, unifier_proxy, parsing_proxy
```
Most proxies are already imported in cookiecutter template. You may need to remove those that are not required for your specific use case. 

| Proxy             | Functionality                                                                                                | Why do I need this?                                                                                             |
|-------------------|--------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| DocumentProxy     | `find_document_original_file` downloads the original file uploaded to DEPS                                   | Useful when extracting data from custom-type files is easier than working with UnifiedData                      |
| FileStorageProxy  | `download_content` allows you to download a file by it's path                                                | UnifiedData contains only path to file. To retrieve the file content, it has to be downloaded from file storage |
| OCRProxy          | `.extract_text` extracts all text from a file, `.extract_area` extract text within a specific area on a page | Essential for text extraction tasks                                                                             |
| UnifierProxy      | `find_unified_data` retrieves unified data of a specified document                                           | The primary source for data extraction, offers pre-prepared documents.                                          |
| DocumentTypeProxy | `attach_extraction_plugin` is used to connect your plugin to the document type, managed internally           | Typically handled automatically, minimal direct interaction required.                                           |
| ExtractionProxy   | Methods like `save_extracted_data`, `save_table_info`, `save_table_chunk` are used to store extracted data   | Critical for saving the extracted data after processing                                                         |
| ParsingProxy      | `get_document_layout` downloads `DocumentLayout` for specific document.                                      | DocumentLayout is a more advanced format and is recommended over UnifiedData.                                   |

