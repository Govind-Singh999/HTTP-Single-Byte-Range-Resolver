# HTTP Single Byte Range Resolver

**GOVIND AI LABS — Govind Singh Kushwah**

Resolve a single hypothetical byte range against a known representation length without network access.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Limited educational parser for bytes=N-M, bytes=N- and bytes=-N; inclusive endpoints. Returns unsatisfiable separately from malformed input. No multi-range requests, response headers or live HTTP implementation.

## Research Context and Attribution

- [microsoft/playwright](https://github.com/microsoft/playwright) — register #45, reported license: Apache-2.0; research reference only.
- [danielhagever/job-board-apis](https://github.com/danielhagever/job-board-apis) — register #90, reported license: MIT; research reference only.
- [scrapy/scrapy](https://github.com/scrapy/scrapy) — register #124, reported license: BSD-3-Clause; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
