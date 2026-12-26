# pdf-ollama

Extracts key information from a PDF as JSON, using a model running locally in Ollama.

```sh
pip install -r requirements.txt
python main.py input.pdf --model qwen3:0.6b
```

Scanned PDFs have no text to read; this tool does not do OCR.

## Test

```sh
pip install -r requirements.txt pytest
pytest -q
```
