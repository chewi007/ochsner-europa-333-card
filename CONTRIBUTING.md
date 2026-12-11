# Contributing

Use a feature branch and keep changes focused. Do not change register scaling or write limits without evidence from the applicable hardware documentation. Never include secrets or live household data. Tests use mock Home Assistant data.

Install Node.js 22 and Python 3.12 or newer, then:

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
node --check europa-333-control.js
node test.cjs
python test-browser.py
python test-control.py
python test-entity-links.py
python test-community.py
```

Tests use system Chromium if available, otherwise Playwright's browser. Set `CHROMIUM_PATH` to override. On Linux, Playwright may require `python -m playwright install --with-deps chromium`. Include screenshots for visual changes and describe real-device tests separately from mocks.
