# license-lens

[![CI](https://github.com/Avapage/license-lens/actions/workflows/ci.yml/badge.svg)](https://github.com/Avapage/license-lens/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Avapage/license-lens)](https://github.com/Avapage/license-lens/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Licenses](https://img.shields.io/badge/recognizes-10%20licenses-green)](https://github.com/Avapage/license-lens)

**What license is this, actually?** license-lens reads a project's LICENSE file, identifies it by fingerprint phrases, returns the SPDX identifier, and explains in one plain sentence what the license allows.

## Use

```bash
license-lens ~/some-project        # find and read its LICENSE
license-lens LICENSE.md --json     # or point at the file itself
```

Example:

```text
/home/you/some-project/LICENSE: GPL-3.0
Strong copyleft. Derivatives must be shared under GPL-3.0 with source.
```

Recognizes MIT, BSD-2-Clause, BSD-3-Clause, Apache-2.0, ISC,
GPL-2.0, GPL-3.0, LGPL-3.0, MPL-2.0, and the Unlicense. If nothing
matches it says UNKNOWN and tells you to read the text, because
guessing about licenses is how projects get into trouble.

## Install

```bash
pip install git+https://github.com/Avapage/license-lens
```

Or download the wheel from the [latest release](https://github.com/Avapage/license-lens/releases).

Standard library only. No network, no token, read-only.

## License

MIT
