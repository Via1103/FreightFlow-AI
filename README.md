# FreightFlow AI 🚚

**AI-Powered Logistics Order Processing System**

FreightFlow AI is a Python-based logistics automation project that uses Generative AI to extract structured shipment information from customer order documents, validate the extracted details, and support shipment approval.

The goal is to reduce manual data entry, minimize processing errors, and make logistics order management more efficient.

## 🎯 Problem Statement

Logistics companies receive customer orders in different document formats. Manually reading these documents and entering shipment information can be time-consuming and prone to errors.

FreightFlow AI aims to automate this process using AI-powered document extraction and Python-based validation.

## ✨ Features

- **Document Upload:** Upload customer orders in PDF and TXT formats.
- **AI-Powered Extraction:** Uses Google's Gemini API to extract shipment details from documents.
- **Structured Data:** Converts unstructured order text into structured JSON.
- **Shipment Validation:** Checks required fields, quantity, and pickup date.
- **Shipment Approval:** Allows users to review and approve extracted shipment details.
- **Dashboard:** Provides a basic interface for shipment management.
- **Order History:** Displays processed shipments during the current Streamlit session.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend interface |
| Google Gemini API | AI-based document extraction |
| PyMuPDF | PDF text extraction |
| JSON | Structured shipment data |
| Git & GitHub | Version control |

## ⚙️ How It Works

1. User uploads a customer order document.
2. The application extracts text from the PDF or TXT file.
3. Gemini AI identifies the shipment information.
4. Extracted information is converted into structured JSON.
5. Python validates the shipment details.
6. User reviews and approves the shipment.
7. Approved shipments appear in the order history.

## 📦 Shipment Information Extracted

The system currently extracts:

- Order ID
- Customer Name
- Pickup Location
- Delivery Location
- Freight Type
- Quantity
- Pickup Date

## 📁 Project Structure

```text
FrightFlow-AI/
│
├── backend/
│   ├── __init__.py
│   └── services/
│       ├── __init__.py
│       ├── gemini_extractor.py
│       └── shipment_services.py
│
├── frontend/
│   └── app.py
│
├── tests/
│
├── data/
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
├── check_gemini.py
└── sample_order.txt
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/FreightFlow-AI.git
cd FreightFlow-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
python -m streamlit run frontend/app.py
```

Open the local URL displayed in your terminal to access the application.

## 🔮 Future Enhancements

- Separate frontend and backend using FastAPI.
- Integrate a database using SQLite.
- Implement persistent shipment storage.
- Build an approval queue and shipment status management.
- Improve document processing with OCR for scanned PDFs.
- Add duplicate order detection and exception handling.
- Explore AI-powered logistics workflow automation.

## 📌 Current Development Status

**Phase 1 — AI-Based Order Processing: Completed**

- Document upload
- Gemini-based information extraction
- Shipment validation
- Shipment approval workflow
- Basic Streamlit dashboard

**Phase 2 — Backend API Development: Upcoming**

- FastAPI integration
- REST API endpoints
- Frontend-backend communication

## 👩‍💻 Author

**Vineeta Sharma**

B.Tech Computer Science | AI Specialization

GitHub: https://github.com/Via1103

---

*FreightFlow AI is an ongoing portfolio project focused on applying Python, Generative AI, and automation to real-world logistics workflows.*
