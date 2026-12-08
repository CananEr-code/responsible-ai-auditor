# Responsible AI Auditor for ML Models

## Why this matters
AI systems can unintentionally produce biased outcomes. This tool evaluates machine learning models for fairness, bias, and explainability.

## Features
- Bias detection across sensitive attributes  
- Fairness metrics (demographic parity, equal opportunity)  
- Model explainability (SHAP, LIME)  
- Simple reporting output  

## Tech Stack
- Python
- pandas
- scikit-learn
- SHAP / LIME

## Run
Install dependencies:
pip install -r requirements.txt

Run:
python src/main.py

## Example Output
Bias evaluation completed successfully.

## Real-world relevance
Based on Responsible AI principles used in industry environments.

## Future Improvements
- Add dashboard (Streamlit)
- Add PDF reports
- Extend to NLP models

- ## 📸 Demo

**1. Title + Upload:**  
![Title & Upload](images/title_upload.png)

**2. Dataset Preview:**  
![Dataset Preview](images/dataset_preview.png)

**3. Bias Evaluation Result:**  
![Bias Result](images/bias_result.png)

---

## Research portfolio

### LLM Safety Evaluation Lab
A reproducible study of robustness and consistency in LLM safety evaluations, built around 20 prompt families and 60 controlled prompt variations. Includes a research protocol, scoring rubric, Python analysis pipeline, response templates, and automated tests.

**[Open the LLM Safety Evaluation Lab](projects/llm-safety-evaluation-lab/README.md)**


### Agentic AI Safety Monitor
A local simulation for evaluating runtime policy enforcement, prompt-injection signals, deny-by-default tool controls and human approval gates. Includes a threat model, policy, frozen scenarios, evaluation script and tests.

**[Open the Agentic AI Safety Monitor](projects/agentic-ai-safety-monitor/README.md)**
