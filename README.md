
# PandasAI – Natural Language CSV Analysis (POC)

## Overview
This repository contains a **Proof of Concept (POC)** to validate whether **natural language queries** can be used to analyze **structured CSV data** using **PandasAI** and a **Large Language Model (LLM)**. The POC focuses on understanding the end-to-end workflow, technical dependencies, and limitations.

---

## Objective
- Validate end-to-end functionality when a CSV file is provided as input  
- Understand how PandasAI and LLMs interact with structured data  
- Identify dependencies, configuration requirements, and limitations  
- Document learnings for future extension or handover  

---

## Tech Stack
- **Language:** Python  
- **Data Processing:** Pandas  
- **LLM Interface:** PandasAI  
- **LLM Provider:** Groq (via LiteLLM)  
- **Input Format:** CSV  

---

## Project Structure
pandasai_poc/  
│  
├── askdf.py # Data loading and LLM configuration  
├── poc_demo.py # Executes natural language queries  
├── Employers_data.csv # Sample input dataset  
└── README.md

 
## How It Works
1. A CSV file is loaded using PandasAI.
2. An LLM is configured using Groq.
3. User queries are provided in plain English.
4. The LLM interprets the query intent.
5. Pandas executes the actual data computation locally.
6. The final result is returned to the user.

> **Note:** The full dataset is not sent to the LLM. Only limited context such as schema or sample rows is used.
 ## Setup Instructions  
 ### Install Dependencies  
 ``bash  pip  install  pandas  pandasai  pandasai-litellm  litellm``

### Configure API Key

Update the Groq API key in `askdf.py`:

`os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"` 

----------

## Run the POC

`python poc_demo.py` 

### Sample Queries

-   Who has the highest salary?
    
-   What is the average age of employees?
    
-   List all employees in the IT department
    
-   Who has the least experience?
    

----------

## Key Learnings

-   LLMs are used for **query interpretation**, not computation.
    
-   Pandas handles deterministic data processing.
    
-   Separating interpretation and execution improves reliability and cost efficiency.
    
-   LLM provider configuration is a critical dependency.
    

----------

## Limitations

-   Dependent on LLM provider availability and quota
    
-   Not optimized for large datasets
    
-   No production-level security or error handling
    

----------

## Future Enhancements

-   Add fallback logic for LLM failures
    
-   Integrate with RPA tools (e.g., UiPath)
    
-   Extend support to database sources
    
-   Add logging and validation
