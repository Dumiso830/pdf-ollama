"""Extract key information from a PDF with a local Ollama model."""
import argparse
import json
import urllib.request


def extract_text(pdf_path):
    from pypdf import PdfReader
    return "\n".join(page.extract_text() or "" for page in PdfReader(pdf_path).pages)


def ask_ollama(prompt, model, host="http://localhost:11434"):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "format": "json"}).encode()
    request = urllib.request.Request(host + "/api/generate", body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["response"]


def extract_info(text, model="qwen3:0.6b", ask=ask_ollama):
    if not text.strip():
        raise ValueError("No text found in the PDF.")
    prompt = "Return the key information in this document as JSON.\n\n" + text[:12000]
    return json.loads(ask(prompt, model))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("--model", default="qwen3:0.6b")
    args = parser.parse_args(argv)
    print(json.dumps(extract_info(extract_text(args.pdf), args.model), indent=2))


if __name__ == "__main__":
    main()
