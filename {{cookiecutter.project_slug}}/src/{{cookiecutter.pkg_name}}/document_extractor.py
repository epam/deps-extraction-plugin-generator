import io
import logging
from typing import Optional

from deps_el_chyn import (
    document_proxy,
    file_storage_proxy,
    ner_proxy,
    ocr_proxy,
    omr_proxy,
    tables_proxy,
    unifier_proxy,
    parsing_proxy
)
from deps_el_chyn.infrastructure.services.proxies import (
    DocumentProxy,
    NERProxy,
    OCRProxy,
    OMRProxy,
    TablesProxy,
    ParsingProxy
)
from deps_extracted_data.constants import CharType
from deps_extracted_data.model import (
    Bbox,
    CharRange,
    ExtractedData,
    SourceBboxCoordinates,
    SourceTextCoordinates,
)
from deps_extracted_data.model.plugin import Plugin, PluginBuilder
from deps_unified_data import UnifiedData
from urllib3 import disable_warnings
from urllib3.exceptions import InsecureRequestWarning

from {{ cookiecutter.pkg_name }}.settings import Settings

disable_warnings(InsecureRequestWarning)


class DocumentExtractor:
    def __init__(self, settings: Settings):
        self._file_downloader = file_storage_proxy()
        self._unified_data_client = unifier_proxy()
        self._document_service: DocumentProxy = document_proxy()
        self._ocr_service: OCRProxy = ocr_proxy()
        self._omr_service: OMRProxy = omr_proxy()
        self._ner_service: NERProxy = ner_proxy()
        self._tables_service: TablesProxy = tables_proxy()
        self._parsing_service: ParsingProxy = parsing_proxy()
        self._logger = logging.getLogger(self.__class__.__name__)
        self._plugin = self._build_plugin()

    @property
    def plugin(self) -> Plugin:
        return self._plugin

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
            ocr_area_result = self._ocr_service.extract_area(filename=unified_image.blob_name)
            self._logger.info("Ocr_text result: %s", ocr_text_result)
            self._logger.debug("Ocr_area result: %s", ocr_area_result)
            self.plugin.for_field("string_field_code").add_extracted_data().with_value(
                "your_value"
            ).with_coordinates(
                [
                    self._build_source_bbox_coordinates(
                        bboxes=[(0.2, 0.3, 0.4, 0.5)], source_id=unified_image.id.value
                    )
                ]
            ).with_confidence(
                0.87
            ).build()
            self.plugin.for_field("kv_pair_code").add_extracted_data().with_key(
                "kv_pair_key_value"
            ).with_confidence(0.9).with_coordinates(
                [
                    self._build_source_text_coordinates(
                        [(1, 2)], source_id=unified_image.id.value
                    )
                ]
            ).with_value(
                "kv_pair_value_value"
            ).with_confidence(
                0.8
            ).with_coordinates(
                [
                    self._build_source_text_coordinates(
                        [(1, 2)], source_id=unified_image.id.value
                    )
                ]
            ).build()
        return self.plugin.make_extracted_data(document_id)

    @staticmethod
    def _build_source_bbox_coordinates(bboxes: list[tuple], source_id: str) -> SourceBboxCoordinates:
        return SourceBboxCoordinates(value=source_id, bboxes=[Bbox(*elem) for elem in bboxes])

    @staticmethod
    def _build_source_text_coordinates(
        char_ranges: list[tuple],
        source_id: str,
    ) -> SourceTextCoordinates:
        return SourceTextCoordinates(value=source_id, char_ranges=[CharRange(*elem) for elem in char_ranges])
