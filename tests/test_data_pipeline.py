from src.data_pipeline.dataset_loader import DatasetLoader
from src.data_pipeline.download_datasets import download_datasets
from src.data_pipeline.preprocessor import DataPreprocessor


def test_download_and_load_dataset(tmp_data_dir):
    download_datasets(tmp_data_dir)
    rows = DatasetLoader(tmp_data_dir).load_domain_dataset("finance")
    assert rows and "input" in rows[0] and "output" in rows[0]


def test_preprocessor_outputs_input_ids():
    records = [{"input": "hello", "output": "world"}]
    output = DataPreprocessor().preprocess(records)
    assert output[0]["input_ids"]
