# GitHub Buddy

A small FastAPI service that shows the state of a repository's open issues and helps contributors find one to work on.

**Version 1.0**

## Features

- Count a repository's open issues and how many have a linked pull request
- See the percentage of issues with no linked pull request
- List open issues by label (default: `good first issue`)
- Validate repository URLs before calling GitHub
- Return clear errors for rate limits, timeouts and missing repositories
- Simple web interface for both endpoints

## Tech Stack

Python, FastAPI, Pydantic, HTTPX, Uvicorn, HTML, CSS, JavaScript

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git

### Installation

```bash
git clone <your-repository-url>
cd <repository-folder>
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Run

```bash
uvicorn app.main:app --reload
```

Open the interactive API docs at <http://127.0.0.1:8000/docs>.

## Frontend

A simple page built with plain HTML, CSS and JavaScript is in `frontend/index.html`.

1. Start the API with `uvicorn app.main:app --reload`
2. Open `frontend/index.html` in your browser

The API allows requests from the page through CORS (configured in `app/main.py`). If the API runs somewhere else, change the address under "API address" on the page.

## API Reference

### `GET /issues/stats`

Returns issue statistics for a repository.

| Parameter | Required | Description |
|---|---|---|
| `url` | Yes | Repository URL, such as `github.com/sympy/sympy` |

```
GET /issues/stats?url=github.com/sympy/sympy
```

Example response (values are illustrative):

```json
{
  "Total Issues": 4000,
  "Issues with a linked PR": 1000,
  "Percent Of unclaimed issues": "75.00 %"
}
```

### `GET /issue/label`

Lists open issues that have a given label.

| Parameter | Required | Default | Description |
|---|---|---|---|
| `repo_url` | Yes | | Repository URL |
| `label` | No | `good first issue` | Exact label name used by the repository |
| `limit` | No | `20` | Number of results, from 1 to 100 |

```
GET /issue/label?repo_url=github.com/sympy/sympy&label=Easy to Fix
```

Example response:

```json
[
  {
    "number": 23161,
    "title": "misc nits",
    "url": "https://github.com/sympy/sympy/issues/23161"
  }
]
```

If nothing matches:

```json
{ "message": "No Data Found" }
```

## Errors

| Status | Meaning |
|---|---|
| 422 | Invalid URL or parameter |
| 404 | Repository does not exist or is private |
| 429 | GitHub rate limit reached |
| 502 | Could not connect to GitHub |
| 504 | GitHub took too long to respond |
| 500 | Unexpected error from GitHub |

## Project Structure

```
app/
├── main.py       # Application entry point
├── routes.py     # API endpoints
├── schemas.py    # URL validation
└── _github.py    # GitHub API calls
frontend/
└── index.html    # Simple web interface
```

## Limitations

- Uses GitHub without authentication, which allows about 10 searches per minute. Each `/issues/stats` call uses two.
- Label names containing `&` or `#` are not supported.
- Only the first batch of label results is returned.

## Roadmap

- [ ] Rate limiter
- [ ] Automated tests
- [ ] Caching
- [ ] Free deployment
- [ ] Accept any GitHub link related to a repository
