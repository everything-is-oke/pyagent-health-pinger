# pyagent-health-pinger

> HTTP health check service that monitors endpoints, tracks uptime SLAs, and sends alerts via webhooks and email

## Installation

```bash
pip install pyagent-health-pinger
```

Or run directly:

```bash
python -m health_pinger.cli target/
```

## Quick Start

```python
from health_pinger import HealthPinger

tool = HealthPinger()
result = tool.analyze("path/to/target")
print(tool.report())
```

## CLI Usage

```bash
# Basic analysis
health-pinger ./src/

# JSON output
health-pinger ./src/ --format json

# Verbose mode with output file
health-pinger ./src/ --verbose --output report.md --format markdown

# Limit findings
health-pinger ./src/ --max-items 50
```

## Features

- **AI-Powered Analysis**: Uses intelligent pattern recognition to detect issues
- **Multiple Output Formats**: Text, JSON, and Markdown reporting
- **CLI & Library**: Use as command-line tool or import as Python library
- **Configurable**: Customize behavior through config dict or CLI args
- **Extensible**: Override `_process` and `_analyze_file` for custom logic

## API Reference

### `HealthPinger(config=None)`

Main class for health-pinger operations.

**Parameters:**
- `config` (dict, optional): Configuration options
  - `verbose` (bool): Enable verbose logging
  - `output_format` (str): Default output format (text|json|markdown)
  - `max_items` (int): Maximum findings to collect
  - `timeout` (int): Operation timeout in seconds

### `analyze(target, **kwargs)`

Run analysis on target file or directory.

**Returns:** `Dict[str, Any]` with findings, summary, and metadata.

### `report(output_format=None)`

Generate report from collected results.

## License

MIT License - Part of [PyAgent](https://github.com/everything-is-oke/pyagent-health-pinger)

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request
