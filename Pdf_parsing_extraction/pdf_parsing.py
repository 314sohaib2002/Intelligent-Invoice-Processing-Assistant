import os
import json
import base64
import shutil
from pathlib import Path
from typing import List, Optional
from pdf2image import convert_from_path
from pydantic import BaseModel, Field
from openai import AzureOpenAI

# ==================== PYDANTIC MODELS ====================

from pydantic import BaseModel, Field, field_validator  
from typing import List, Optional, Any  
  
class InvoiceData(BaseModel):  
    """Pydantic model for structured invoice data extraction"""  
    invoice_number: Optional[str] = Field(None, description="Unique invoice number")  
    account_number: Optional[str] = Field(None, description="Customer account number")  
    customer_name: Optional[str] = Field(None, description="Name of the customer/vendor")  
    invoice_date: Optional[str] = Field(None, description="Date of the invoice")  
    due_date: Optional[str] = Field(None, description="Payment due date")  
    total_amount: Optional[str] = Field(None, description="Total invoice amount")  
    currency: Optional[str] = Field(None, description="Currency code (e.g., USD, EUR)")  
    vendor_name: Optional[str] = Field(None, description="Name of the vendor/supplier")  
    vendor_address: Optional[str] = Field(None, description="Vendor's address")  
    customer_address: Optional[str] = Field(None, description="Customer's address")  
    line_items: Optional[List[dict]] = Field(None, description="List of itemized line items")  
    tax_amount: Optional[str] = Field(None, description="Tax amount")  
    subtotal: Optional[str] = Field(None, description="Subtotal before tax")  
    payment_terms: Optional[str] = Field(None, description="Payment terms (e.g., Net 30)")  
    purchase_order: Optional[str] = Field(None, description="Purchase order number")  
  
    @field_validator('*', mode='before')  
    @classmethod  
    def convert_numeric_to_string(cls, v: Any, info) -> Any:  
        """Convert numeric values to strings for fields that expect strings"""  
        # Fields that should be strings but might come as numbers  
        string_fields = {  
            'total_amount', 'tax_amount', 'subtotal',   
            'invoice_number', 'account_number', 'purchase_order'  
        }  
          
        if info.field_name in string_fields and v is not None:  
            if isinstance(v, (int, float)):  
                return str(v)  
        return v  
    

# ==================== HELPER FUNCTIONS ====================

def load_environment():
    """Load environment variables from .env file"""
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()
    else:
        print(f"Warning: .env file not found at {env_path}")

def find_poppler_path() -> Optional[str]:
    """
    Find poppler installation path in system PATH or environment variable
    
    Returns:
        Path to poppler directory or None if not found
    """
    # First, check if POPPLER_PATH environment variable is set
    env_poppler_path = os.getenv("POPPLER_PATH")
    if env_poppler_path:
        env_poppler_path = env_poppler_path.strip()
        if os.path.isdir(env_poppler_path):
            print(f"✓ Found poppler from POPPLER_PATH: {env_poppler_path}")
            return env_poppler_path
        else:
            print(f"⚠ Warning: POPPLER_PATH set but directory not found: {env_poppler_path}")
    
    # Try to find pdftoimage executable in PATH
    poppler_exe = shutil.which("pdftoimage")
    if poppler_exe:
        poppler_path = os.path.dirname(poppler_exe)
        print(f"✓ Found poppler in system PATH: {poppler_path}")
        return poppler_path
    
    # Try alternate executable names
    for exe_name in ["pdftoppm", "pdfinfo"]:
        poppler_exe = shutil.which(exe_name)
        if poppler_exe:
            poppler_path = os.path.dirname(poppler_exe)
            print(f"✓ Found poppler in system PATH via {exe_name}: {poppler_path}")
            return poppler_path
    
    # Check common installation paths
    common_paths = [
        "/usr/bin",
        "/usr/local/bin",
        "/opt/poppler/bin",
    ]
    
    for path in common_paths:
        if os.path.isdir(path):
            # Check for any poppler executable
            for exe in ["pdftoimage", "pdftoppm", "pdfinfo"]:
                if os.path.isfile(os.path.join(path, exe)):
                    print(f"✓ Found poppler at: {path}")
                    return path
    
    # Windows-specific search
    if os.name == "nt":  # Windows
        try:
            program_files = [
                os.environ.get("ProgramFiles", "C:\\Program Files"),
                os.environ.get("ProgramFiles(x86)", "C:\\Program Files (x86)"),
            ]
            
            for pf in program_files:
                if os.path.isdir(pf):
                    for item in os.listdir(pf):
                        if item.lower().startswith("poppler"):
                            potential_path = os.path.join(pf, item, "Library", "bin")
                            if os.path.isdir(potential_path):
                                print(f"✓ Found poppler at: {potential_path}")
                                return potential_path
        except Exception as e:
            print(f"  Note: Could not search Program Files: {e}")
    
    return None

def get_pdf_files(input_folder: str = "Input data") -> List[str]:
    """
    Retrieve all PDF files from the specified input folder
    
    Args:
        input_folder: Path to the folder containing PDF files
        
    Returns:
        List of absolute paths to PDF files
    """
    input_path = Path(__file__).parent.parent / input_folder
    
    if not input_path.exists():
        print(f"Error: Input folder not found at {input_path}")
        return []
    
    pdf_files = list(input_path.glob("*.pdf"))
    print(f"Found {len(pdf_files)} PDF files in {input_path}")
    
    return [str(pdf) for pdf in pdf_files]

def convert_pdf_to_images(pdf_path: str, poppler_path: Optional[str] = None) -> List[bytes]:
    """
    Convert PDF to images and return as bytes
    
    Args:
        pdf_path: Path to the PDF file
        poppler_path: Path to poppler installation (optional, auto-detect if not provided)
        
    Returns:
        List of image data in bytes format
    """
    try:
        print(f"Converting {Path(pdf_path).name} to images...")
        
        # Use poppler_path if provided, otherwise let pdf2image use system PATH
        if poppler_path:
            images = convert_from_path(pdf_path, poppler_path=poppler_path)
        else:
            images = convert_from_path(pdf_path)
        
        print(f"Generated {len(images)} image(s) from PDF")
        
        # Convert PIL images to bytes
        image_bytes_list = []
        for i, img in enumerate(images):
            temp_path = f"/tmp/temp_invoice_{i}.png"
            img.save(temp_path)
            with open(temp_path, "rb") as f:
                image_bytes_list.append(f.read())
            # Clean up temp file
            if os.path.exists(temp_path):
                os.remove(temp_path)
        
        return image_bytes_list
    except Exception as e:
        print(f"Error converting PDF to images: {e}")
        print(f"  Ensure poppler-utils is installed and in your system PATH")
        print(f"  Ubuntu/Debian: sudo apt-get install poppler-utils")
        print(f"  macOS: brew install poppler")
        return []

def encode_image_to_base64(image_bytes: bytes) -> str:
    """
    Encode image bytes to base64 string
    
    Args:
        image_bytes: Image data in bytes
        
    Returns:
        Base64 encoded string
    """
    return base64.b64encode(image_bytes).decode('utf-8')

def extract_invoice_data(client: AzureOpenAI, base64_images: List[str], pdf_filename: str) -> InvoiceData:
    """
    Send images to Azure OpenAI and extract invoice data
    
    Args:
        client: AzureOpenAI client instance
        base64_images: List of base64 encoded images
        pdf_filename: Name of the PDF file being processed
        
    Returns:
        InvoiceData object with extracted information
    """
    
    # Build message content with images
    content = [
        {
            "type": "text",
            "text": """Please analyze the invoice image(s) and extract the following information in JSON format:
            - invoice_number
            - account_number
            - customer_name
            - invoice_date
            - due_date
            - total_amount
            - currency
            - vendor_name
            - vendor_address
            - customer_address
            - line_items (array of items with description, quantity, unit_price, total_price)
            - tax_amount
            - subtotal
            - payment_terms
            - purchase_order
            
            Return ONLY valid JSON with these fields. Use null for missing fields."""
        }
    ]
    
    # Add images to content
    for base64_image in base64_images:
        content.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:image/png;base64,{base64_image}"
            }
        })
    
    try:
        print(f"Sending {len(base64_images)} image(s) to Azure OpenAI for {pdf_filename}...")
        
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert invoice data extraction assistant. Extract all invoice details accurately and return only valid JSON.",
                },
                {
                    "role": "user",
                    "content": content
                }
            ],
            model="gpt-4.1-nano")
        
        # Parse response
        response_text = response.choices[0].message.content
        print(response_text)
        # Extract JSON from response
        json_start = response_text.find('{')
        json_end = response_text.rfind('}') + 1
        
        if json_start != -1 and json_end > json_start:
            json_str = response_text[json_start:json_end]
            data_dict = json.loads(json_str)
            invoice_data = InvoiceData(**data_dict)
            return invoice_data
        else:
            print(f"Error: Could not extract JSON from response for {pdf_filename}")
            return InvoiceData()
            
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON response: {e}")
        return InvoiceData()
    except Exception as e:
        print(f"Error calling Azure OpenAI: {e}")
        return InvoiceData()

# ==================== MAIN EXECUTION ====================

def main():
    """Main function to orchestrate invoice processing"""
    
    # Load environment variables
    load_environment()
    
    # Find poppler installation
    print("Checking for poppler installation...")
    poppler_path = find_poppler_path()
    
    if not poppler_path:
        print("✗ Error: poppler not found")
        print("\nTo fix this, you have two options:")
        print("\nOption 1: Set POPPLER_PATH environment variable")
        print("  Add to your .env file:")
        print("  POPPLER_PATH=C:\\Program Files\\poppler-24.08.0\\Library\\bin")
        print("\nOption 2: Install poppler system-wide")
        print("  Windows: https://github.com/oschwartz10612/poppler-windows/releases/")
        print("  Ubuntu/Debian: sudo apt-get install poppler-utils")
        print("  macOS: brew install poppler")
        print("\nThen add the poppler bin directory to your system PATH.")
        return
    
    # Initialize Azure OpenAI client
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview")
    
    if not endpoint or not subscription_key:
        print("Error: AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY must be set in .env")
        return
    
    client = AzureOpenAI(
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=subscription_key,
    )
    
    # Get all PDF files from Input data folder
    pdf_files = get_pdf_files()
    
    if not pdf_files:
        print("No PDF files found.")
        return
    
    # Process each PDF
    all_results = {}
    
    for pdf_path in pdf_files:
        pdf_filename = Path(pdf_path).name
        print(f"\n{'='*60}")
        print(f"Processing: {pdf_filename}")
        print(f"{'='*60}")
        
        # Convert PDF to images (pass poppler_path)
        image_bytes_list = convert_pdf_to_images(pdf_path, poppler_path)
        
        if not image_bytes_list:
            print(f"Skipping {pdf_filename} - could not convert to images")
            continue
        
        # Encode images to base64
        base64_images = [encode_image_to_base64(img_bytes) for img_bytes in image_bytes_list]
        
        # Extract invoice data using LLM
        invoice_data = extract_invoice_data(client, base64_images, pdf_filename)
        
        # Store results
        all_results[pdf_filename] = invoice_data.model_dump()
        
        # Print results
        print(f"\nExtracted Data for {pdf_filename}:")
        print(json.dumps(invoice_data.model_dump(), indent=2))
    
    # Save all results to JSON file
    output_path = Path(__file__).parent / "extracted_invoices.json"
    with open(output_path, "w") as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n{'='*60}")
    print(f"Processing completed. Results saved to {output_path}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()