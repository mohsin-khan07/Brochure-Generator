# AI-Powered Brochure Generator

An AI-powered Python application that automatically extracts information from company websites and transforms it into professionally structured marketing brochures using Large Language Models (LLMs).

The application scrapes relevant website pages, processes the extracted content, sends it to an LLM for content generation, and converts the resulting Markdown into a PDF document.

## Project Overview

The Brochure Generator automates the process of creating company brochures using publicly available website information.

**Workflow:**

1. Accept a company website URL as input.
2. Identify and filter relevant internal website links.
3. Scrape website pages individually.
4. Extract and clean webpage content.
5. Store the collected information in a structured JSON file.
6. Send the scraped content to an LLM along with custom system prompts.
7. Generate brochure content in Markdown format.
8. Convert the Markdown document into a PDF.

## Features

- Automated website content extraction.
- Internal link discovery and filtering.
- Page-by-page website scraping.
- Structured JSON data storage.
- LLM-powered content generation.
- Custom system prompts for brochure generation.
- Markdown-based document creation.
- PDF document generation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenAI API | AI-powered content generation |
| Requests | Fetching webpage HTML |
| BeautifulSoup | HTML parsing and content extraction |
| JSON | Storing scraped website information |
| Markdown | Structuring generated brochure content |
| PDF Generation Library | Converting Markdown into PDF |

## Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd brochure-generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root and add your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

### 5. Run the application

```bash
python main.py
```

Enter the company website URL when prompted.

The application will scrape the relevant pages, generate brochure content, and export the final PDF.

## Output

The application generates two primary files:

- `brochure.md` – AI-generated brochure content in Markdown.
- `brochure.pdf` – Final formatted PDF brochure.

## Key Learning Outcomes

This project was developed to understand the fundamentals of building AI-powered applications using Python.

Key concepts explored:

- Connecting Python applications to LLM APIs.
- Understanding system prompts and user prompts.
- Extracting and processing information from websites.
- Working with HTML parsing and web scraping.
- Handling structured data using JSON.
- Separating application logic into reusable Python modules.
- Generating content using LLMs.
- Converting AI-generated content into formatted documents.

## Future Improvements

- Add automated company profile generation.
- Introduce competitor research and competitive analysis.
- Improve website crawling and content extraction.
- Implement structured LLM outputs using Pydantic.
- Add AI agent capabilities for autonomous research.
- Improve PDF layouts with customizable branding and design templates.