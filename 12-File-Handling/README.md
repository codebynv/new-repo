# 12 - File Handling

Safe file I/O in Python using `with` context managers, UTF-8 encoding,
`pathlib.Path`, CSV processing, and JSON configuration persistence.

## Topics Covered

- Reading, writing, appending, and counting lines in UTF-8 text files
- Processing CSV reports with `csv.DictReader`/`DictWriter` and skipping invalid rows
- Managing JSON configurations with `pathlib.Path` and graceful error fallback
- Using `tempfile.TemporaryDirectory` for clean, reproducible file tests

## Programs

| File | Level | Description |
| :--- | :--- | :--- |
| [01_text_file_read_write.py](01_text_file_read_write.py) | Beginner | UTF-8 text file write, append, line counting, and missing-file guard |
| [02_csv_report_processor.py](02_csv_report_processor.py) | Intermediate | CSV parsing, malformed row filtering, and category aggregation |
| [03_json_config_and_pathlib.py](03_json_config_and_pathlib.py) | Advanced | `pathlib.Path` JSON config loader/saver with defaults and recovery |

## Running the Examples

```bash
python 01_text_file_read_write.py
python 02_csv_report_processor.py
python 03_json_config_and_pathlib.py
```
