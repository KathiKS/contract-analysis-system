# Contract Analysis System (NLP)

This project demonstrates a simple NLP pipeline used to analyze contract documents.  
It extracts key clauses such as **party names, dates, obligations, payment terms**, etc.  
Companies like JPMorgan and Deloitte use similar systems to automate legal workflows.

---

## 🔍 Features
- Named Entity Recognition (NER) for:
  - Party/Obligor names  
  - Dates  
  - Money amounts  
  - Locations  
- Clause classification using keyword-based rule matching  
- Sample legal contract included  

---

## 📂 Project Files
- `contract_analyzer.py` — analyzes contract text  
- `sample_contract.txt` — sample contract used as input  
- `requirements.txt` — dependencies  
- `README.md` — project documentation  

---

## 🧠 How It Works
1. Load contract text  
2. Use spaCy pretrained NER model to extract:
   - PERSON  
   - ORG  
   - DATE  
   - MONEY  
3. Use simple keyword rules to detect clauses like:
   - Payment terms  
   - Termination clause  
   - Confidentiality clause  

---

## 🚀 Usage
This project is for academic demonstration only.  
The code is included for reference and does not need to be executed.

---

## 🏁 Purpose
This mini-project explains the foundations of NLP-based contract automation and is suitable for assignments and documentation.
