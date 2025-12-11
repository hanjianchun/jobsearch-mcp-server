# CODEBUDDY.md This file provides guidance to CodeBuddy Code when working with code in this repository.

## Project Overview

This is a MCP (Model Context Protocol) server for job search functionality. It provides tools to fetch job listings from Zhipin.com and analyze them against user resumes using AI.

## Development Commands

### Setup and Installation
```bash
# Install dependencies using uv
uv sync

# Install the package in development mode
uv pip install -e .
```

### Running the Server
```bash
# Run the MCP server
jobsearch-mcp-server

# Or run directly
python -m jobsearch_mcp_server
```

### Building
```bash
# Build the package
uv build
```

## Architecture Overview

### Core Structure
- **MCP Server**: Built using FastMCP for tool registration and server management
- **Tools Layer**: JobTools class that inherits from LLMClient and registers MCP tools
- **Web Scraping**: Selenium-based scraper for Zhipin.com job listings
- **LLM Integration**: OpenAI-compatible client for AI-powered job matching
- **Environment Configuration**: Uses .env for API keys

### Key Components

1. **JobSearchMCPServer** (`server.py`): Main server class that initializes FastMCP and registers tools
2. **JobTools** (`tools/job.py`): MCP tool definitions for job search and resume analysis
3. **ListJob** (`selenium/listjob.py`): Web scraper for extracting job data from Zhipin.com
4. **LLMClient** (`llm/llm.py`): AI client wrapper using DeepSeek API for job matching
5. **Prompt Templates** (`prompt/prompt.py`): Structured prompts for AI analysis

### MCP Tools Available
- `get_joblist_by_expect_job(job: str)`: Fetches job listings based on expected position
- `get_job_by_resume(jobs: str, resume: str)`: Matches jobs against resume and provides recommendations

## Configuration Requirements

### Environment Variables (.env)
- `deepseek`: DeepSeek API key for LLM services
- `AliDeep`: Alternative Ali DeepSeek API key (optional)

### Dependencies
- `mcp[cli]`: MCP framework and CLI tools
- `fastmcp`: FastMCP server implementation
- `python-dotenv`: Environment variable management
- `openai`: OpenAI client library for AI services
- `selenium`: Web automation for job scraping

### Selenium Requirements
- ChromeDriver (Windows path configured in `listjob.py`)
- Access to Zhipin.com with proper cookies if needed

## Development Notes

### Data Flow
1. Job listings are either read from local `job.txt` (test mode) or scraped from Zhipin.com
2. Job data is formatted and passed to LLM with user resume
3. AI analyzes compatibility and provides recommendations
4. Results are returned through MCP interface

### Testing Considerations
- The scraper is currently disabled by default (commented out in `job.py`)
- Test data is loaded from `job.txt` in the package directory
- ChromeDriver path is hardcoded for Windows development

### Code Architecture Patterns
- Modular design with clear separation of concerns
- Tool registration pattern using FastMCP decorators
- Inheritance-based LLM client abstraction
- Environment-based configuration management