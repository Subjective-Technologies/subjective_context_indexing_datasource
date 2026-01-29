import os
from subjective_abstract_data_source_package import SubjectiveDataSource
from brainboost_data_source_logger_package.BBLogger import BBLogger

class SubjectiveContextIndexingDataSource(SubjectiveDataSource):
    def fetch(self):
        return []


    def get_connection_data(self) -> dict:
        return {"connection_type": "Custom", "fields": ["connection_name"]}
