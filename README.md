# kubedeploy

Automated build discovery and deploy system for Kubernetes. Point it at a Git repo,
and it detects the language, builds a Docker image, pushes it to a registry,
and deploys to a Kubernetes cluster — with a dashboard for observability.

## Status

🚧 Early development. Not yet usable.

## Requirements

- Python 3.12+
- Docker
- A Kubernetes cluster (kind recommended for local development)

## Development

```bash
# Install dependencies
uv sync

# Run the dev server
uv run uvicorn kubedeploy.main:app --reload

# Visit http://localhost:8000/docs
```

## License

MIT (see LICENSE).