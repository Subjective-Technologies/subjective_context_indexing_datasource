import os
from subjective_abstract_data_source_package import SubjectiveDataSource
from brainboost_data_source_logger_package.BBLogger import BBLogger


class SubjectiveContextIndexingDataSource(SubjectiveDataSource):
    def fetch(self):
        # This datasource is used only for registering the connection in the UI.
        return []

    def get_connection_data(self) -> dict:
        return {"connection_type": "Custom", "fields": ["connection_name"]}

    def get_icon(self) -> str:
        """
        Return the SVG icon contents expected by the UI.
        Falls back to an empty string if the icon file cannot be read.
        """
        icon_path = os.path.join(os.path.dirname(__file__), "icon.svg")
        try:
            with open(icon_path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as exc:  # pragma: no cover
            BBLogger.log(f"[SubjectiveContextIndexingDataSource] Failed to read icon.svg: {exc}")
            return ""
