# SEV Ticket MCP Server

A simple MCP server for querying SEV tickets (learning project).

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
./venv/bin/python server.py
```

## Future Goals
- Connect to vector database for SEV ticket search
- Expose via CI/CD pipelines
