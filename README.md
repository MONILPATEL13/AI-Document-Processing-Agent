# AI Document Processing Agent

Reads invoice PDFs and turns them into JSON and an Excel report using a local LLM (Ollama).
After the one-time setup, it works offline and documents stay on your computer.

## Features
- Extracts vendor, invoice number, date, line items, tax and total
- Checks the answer (date format, totals) and asks the model to correct mistakes, up to 3 attempts
- Marks doubtful results as "Needs review"
- Processes a whole folder, or files uploaded in a Streamlit screen

## How it works
```
PDF -> Text extraction -> Local LLM (Ollama) -> Checks -> JSON + Excel
                              ^                  |
                              +--- retry if wrong+
```

## Tech stack
Python, Ollama, pdfplumber, pandas, openpyxl, Streamlit

## Setup
1. Install [Python](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download).
2. Download the model: `ollama pull llama3.2:3b`
3. Install packages: `pip install -r requirements.txt`

## Run
```bash
streamlit run app.py          # web screen
python batch.py sample_data   # whole folder, saves to output/
python -m unittest discover tests
```

## Limitations
- Scanned (image) PDFs are not supported
- A small model can make mistakes, so verify important values
- Invoices with discounts or extra charges may be marked "Needs review"
- Very long documents may not fit in the model's context

## Future improvements
- OCR for scanned PDFs
- Discount and extra-charge fields
- Accuracy measurement on a larger test set

The invoices in `sample_data/` contain fake data.
