# AI Policy Summarisation & Scenario Generator

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![NLP](https://img.shields.io/badge/NLP-NLTK-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Overview
An AI-powered web application that summarizes government policy documents and generates scenario-based policy drafts using Natural Language Processing and GPT-2.

## Features
- 📄 **Policy Summarisation** — Extracts key sentences from lengthy policy documents using NLTK-based extractive summarization
- 🤖 **Scenario-Based Generation** — Generates formal government policy drafts using GPT-2 based on 3 scenarios:
  - 💰 Budget Crisis
  - 🌾 Rural Inclusion
  - 🔒 Cybersecurity Threat
- ⚡ **Interactive UI** — Built with Streamlit for easy use

## How It Works
1. Paste a government policy document
2. Click **"Generate Summary"** — AI extracts the most important sentences
3. Select a scenario
4. Click **"Generate Policy Draft"** — GPT-2 generates a formal policy draft

## Tools & Technologies
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web interface |
| NLTK | Text preprocessing & summarization |
| GPT-2 (HuggingFace) | Policy draft generation |
| Transformers | Model pipeline |

## Installation
```bash
git clone https://github.com/Pathum-Ath/[repo-name]
cd [repo-name]
pip install streamlit nltk transformers torch
python -m nltk.downloader punkt stopwords
streamlit run app.py
```

## Project Structure
