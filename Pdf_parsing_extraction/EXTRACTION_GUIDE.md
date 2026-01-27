# Invoice Data Extraction Guide

## Overview
This guide documents the intelligent invoice processing system that extracts structured data from PDF invoices using Azure OpenAI's GPT-4 Vision capabilities.

## Features
- **PDF to Image Conversion**: Automatically converts multi-page PDFs to images
- **Base64 Encoding**: Encodes images for transmission to Azure OpenAI
- **Vision-based Extraction**: Uses GPT-4 Vision to analyze invoice images
- **Structured Data Models**: Pydantic-based models for type-safe data extraction
- **Batch Processing**: Processes multiple PDFs in a loop with results aggregation
- **JSON Output**: Exports extracted data to `extracted_invoices.json`

## Extracted Fields

The script extracts the following information from invoices:

| Field | Description |
|-------|-------------|
| `invoice_number` | Unique invoice identifier |
| `account_number` | Customer account number |
| `customer_name` | Name of the customer |
| `invoice_date` | Invoice creation date |
| `due_date` | Payment due date |
| `total_amount` | Total invoice amount |
| `currency` | Currency code (USD, EUR, etc.) |
| `vendor_name` | Vendor/supplier name |
| `vendor_address` | Vendor's address |
| `customer_address` | Customer's billing address |
| `line_items` | Array of itemized products/services |
| `tax_amount` | Tax amount |
| `subtotal` | Subtotal before tax |
| `payment_terms` | Payment terms (e.g., Net 30) |
| `purchase_order` | Purchase order number |

## Requirements

- Python 3.8+
- Azure OpenAI account with GPT-4 Vision access
- Required packages:
  - `pdf2image` - PDF to image conversion
  - `pydantic` - Data validation and serialization
  - `openai` - Azure OpenAI client library
  - `poppler-utils` - System dependency for PDF processing

## Installation

### 1. Setup Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Python Packages
```bash
pip install pdf2image pydantic openai
```

### 3. Install System Dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get install poppler-utils
```

**macOS:**
```bash
brew install poppler
```

**Windows:**
Download from: https://github.com/oschwartz10612/poppler-windows/releases/

## Configuration

Create a `.env` file in the project directory:

```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com/
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_API_VERSION=2024-12-01-preview
```

## Project Structure

```
Intelligent_Invoice_Processing_Assistant/
├── Input data/                    # Place invoice PDFs here
│   ├── Invoice_1.pdf
│   ├── Invoice_2.pdf
│   └── ...
├── Intelligent-Invoice-Processing-Assistant/
│   ├── pdf_parsing.py            # Main extraction script
│   ├── extracted_invoices.json   # Output (generated)
│   ├── .env                      # Configuration (create this)
│   └── README.md
└── EXTRACTION_GUIDE.md           # This file
```

## Usage

### Basic Execution
```bash
cd Intelligent-Invoice-Processing-Assistant
python pdf_parsing.py
```

### Output
The script generates `extracted_invoices.json` with all extracted data:

```json
{
  "Invoice_1.pdf": {
    "invoice_number": "INV-2024-001",
    "account_number": "ACC-12345",
    "customer_name": "Acme Corporation",
    "invoice_date": "2024-01-15",
    "due_date": "2024-02-14",
    "total_amount": "5000.00",
    "currency": "USD",
    "vendor_name": "Tech Supplies Inc",
    "vendor_address": "123 Business St, City, State",
    "customer_address": "456 Corporate Ave, City, State",
    "line_items": [
      {
        "description": "Software License",
        "quantity": "5",
        "unit_price": "500.00",
        "total_price": "2500.00"
      },
      {
        "description": "Support Services",
        "quantity": "1",
        "unit_price": "2000.00",
        "total_price": "2000.00"
      }
    ],
    "tax_amount": "500.00",
    "subtotal": "4500.00",
    "payment_terms": "Net 30",
    "purchase_order": "PO-2024-5678"
  },
  "Invoice_2.pdf": {
    ...
  }
}
```

## Processing Workflow

```
1. Load PDFs from "Input data/" folder
   ↓
2. Convert each PDF to image(s)
   ↓
3. Encode images to Base64
   ↓
4. Send to Azure OpenAI GPT-4 Vision
   ↓
5. Parse JSON response using Pydantic
   ↓
6. Validate and structure data
   ↓
7. Aggregate results
   ↓
8. Save to extracted_invoices.json
```

## Code Architecture

### `InvoiceData` (Pydantic Model)
```python
class InvoiceData(BaseModel):
    invoice_number: Optional[str]
    account_number: Optional[str]
    customer_name: Optional[str]
    # ... more fields
```
- Type-safe data structure
- Automatic validation
- JSON serialization support

### Core Functions

| Function | Purpose |
|----------|---------|
| `load_environment()` | Load credentials from `.env` file |
| `get_pdf_files()` | Discover all PDFs in "Input data/" |
| `convert_pdf_to_images()` | Convert PDF pages to image bytes |
| `encode_image_to_base64()` | Encode images for API transmission |
| `extract_invoice_data()` | Send to LLM and parse response |
| `main()` | Orchestrate the entire workflow |

## LLM Processing Details

### Prompt Template
The script uses a sophisticated prompt that instructs GPT-4 Vision to:
1. Analyze invoice images
2. Extract specific fields (see Extracted Fields table)
3. Return valid JSON format
4. Use null for missing fields

### API Configuration
- **Model**: GPT-4 Vision
- **Temperature**: 0.0 (deterministic output)
- **Max Tokens**: 2048
- **Response Format**: JSON

### Image Transmission
- Images sent as Base64-encoded PNG
- Format: `data:image/png;base64,<encoded_data>`
- Supports multi-page PDFs (each page as separate image)

## Error Handling

| Error | Handling |
|-------|----------|
| PDF conversion fails | Logged, PDF skipped, processing continues |
| Missing `.env` file | Warning printed, script continues |
| Invalid JSON response | Empty `InvoiceData` object created |
| API connection error | Caught and logged gracefully |
| Missing credentials | Clear error message, execution stops |

## Performance Considerations

- **Processing Time**: ~5-10 seconds per invoice (varies by complexity)
- **Data Size**: Base64 encoding adds ~33% overhead
- **API Costs**: Each invoice counts as 1 API call
- **Rate Limits**: Respect Azure OpenAI rate limits
- **Batch Processing**: Process multiple invoices sequentially

## Troubleshooting

### Issue: "poppler not found"
**Solution**: Install poppler-utils (see Installation section)

### Issue: "AZURE_OPENAI_ENDPOINT not set"
**Solution**: Verify `.env` file exists in project directory with correct credentials

### Issue: "No module named 'pdf2image'"
**Solution**: Run `pip install pdf2image` in activated virtual environment

### Issue: "Extraction quality is poor"
**Solution**: Ensure invoices are clear, well-scanned PDFs. Poor quality images produce poor results.

### Issue: "Script runs but produces empty results"
**Solution**: 
- Check Azure OpenAI API quota
- Verify model deployment exists
- Review API response in logs

## Validation & Quality

The Pydantic model provides:
- **Type validation**: Ensures fields are correct types
- **Optional fields**: Handles missing invoice elements
- **JSON serialization**: Easy export and integration
- **IDE support**: Type hints for better code editing

## Integration with Excel Data

The extracted JSON can be integrated with the Excel file:

```python
import pandas as pd
import json

# Load extracted data
with open('extracted_invoices.json') as f:
    extracted = json.load(f)

# Load Excel data
excel_df = pd.read_excel('../Input data/invoice_data.xlsx')

# Merge on invoice number
merged = excel_df.merge(
    pd.DataFrame([
        {'file': k, **v} 
        for k, v in extracted.items()
    ]),
    left_on='Invoice Number',
    right_on='invoice_number'
)
```

## Next Steps

1. **Data Enrichment**: Query Excel file with extracted invoice numbers
2. **Analysis**: Answer business questions from the requirements
3. **Reporting**: Generate reports combining extracted and Excel data
4. **Validation**: Cross-check extracted data against source PDFs

## Support

For issues:
1. Check logs for error messages
2. Verify credentials in `.env`
3. Ensure PDF files are readable
4. Review API quota in Azure Portal
5. Check network connectivity to Azure OpenAI

