# Third-Party Software and Materials

## Project Information

- Project: Secure Sensor Messaging
- Course: CSC 4220 - Computer Networks
- Team Members: Tony Nguyen and Shrey Bodapati
- Verification Date: December 6, 2026

This document identifies third-party software, libraries,
dependencies, and materials associated with the project.

## 1. Python Runtime

| Software | Version | License | Source | Purpose |
|---|---|---|---|---|
| Python | 3.9.6 | PSF License Version 2 | https://www.python.org/ | Programming language and runtime |
| pip | 26.0.1 | MIT | https://pypi.org/project/pip/ | Package installation in the development environment |

The project was developed and tested on macOS using
a Python virtual environment.

## 2. Directly Used Third-Party Libraries

| Library | Version | License | Source | Purpose |
|---|---|---|---|---|
| cryptography | 51.0.1 | Apache-2.0 OR BSD-3-Clause | https://pypi.org/project/cryptography/51.0.1/ | AES-256-GCM encryption, authentication, and tamper detection |
| pandas | 2.3.3 | BSD License | https://pypi.org/project/pandas/2.3.3/ | Processing experimental CSV files and calculating performance metrics |
| matplotlib | 3.9.4 | Matplotlib license, based on the PSF license | https://pypi.org/project/matplotlib/3.9.4/ | Generating experimental graphs |

### Library Usage

- cryptography: Used in security.py, test_security.py,
  udp_server.py, udp_publisher.py, and udp_subscriber.py.
- pandas: Used in analyze_results.py for processing
  experimental measurements and generating summary tables.
- matplotlib: Used in analyze_results.py to generate
  performance visualizations.

## 3. Supporting Dependencies and Development Tools

The following packages are included in requirements.txt.
They provide supporting functionality for the primary
libraries or development and testing tools.

They are not directly imported by the project's Python
source files.

| Package | Version | License | Source | Purpose |
|---|---|---|---|---|
| cffi | 2.0.0 | MIT | https://pypi.org/project/cffi/2.0.0/ | Foreign function interface support |
| contourpy | 1.3.0 | BSD License | https://pypi.org/project/contourpy/1.3.0/ | Plotting and contour calculations |
| cycler | 0.12.1 | BSD License | https://pypi.org/project/cycler/0.12.1/ | Plot styling and property cycling |
| exceptiongroup | 1.3.2 | MIT | https://pypi.org/project/exceptiongroup/1.3.2/ | Exception group compatibility |
| fonttools | 4.60.2 | MIT | https://pypi.org/project/fonttools/4.60.2/ | Font processing for visualizations |
| importlib_resources | 6.5.2 | Apache Software License | https://pypi.org/project/importlib-resources/6.5.2/ | Package resource access |
| iniconfig | 2.1.0 | MIT | https://pypi.org/project/iniconfig/2.1.0/ | Testing configuration support |
| kiwisolver | 1.4.7 | BSD License | https://pypi.org/project/kiwisolver/1.4.7/ | Plot layout constraint solving |
| numpy | 2.0.2 | BSD License | https://pypi.org/project/numpy/2.0.2/ | Numerical and array processing |
| packaging | 26.3 | Apache-2.0 OR BSD-2-Clause | https://pypi.org/project/packaging/26.3/ | Package version and dependency handling |
| pillow | 11.3.0 | MIT-CMU | https://pypi.org/project/pillow/11.3.0/ | Image processing and graph export support |
| pluggy | 1.6.0 | MIT | https://pypi.org/project/pluggy/1.6.0/ | Testing plugin infrastructure |
| pycparser | 2.23 | BSD-3-Clause | https://pypi.org/project/pycparser/2.23/ | C language parsing support |
| Pygments | 2.21.0 | BSD-2-Clause | https://pypi.org/project/Pygments/2.21.0/ | Syntax highlighting support |
| pyparsing | 3.3.3 | MIT | https://pypi.org/project/pyparsing/3.3.3/ | Text and expression parsing |
| pytest | 8.4.2 | MIT | https://pypi.org/project/pytest/8.4.2/ | Available development testing framework |
| python-dateutil | 3.0.0 | Dual BSD and Apache licensing | https://pypi.org/project/python-dateutil/3.0.0/ | Date and time processing |
| pytz | 2026.6 | MIT | https://pypi.org/project/pytz/2026.6/ | Time zone support |
| six | 1.17.0 | MIT | https://pypi.org/project/six/1.17.0/ | Python compatibility support |
| tomli | 2.5.0 | MIT | https://pypi.org/project/tomli/2.5.0/ | TOML configuration parsing |
| typing_extensions | 4.16.0 | PSF-2.0 | https://pypi.org/project/typing-extensions/4.16.0/ | Python typing compatibility |
| tzdata | 2026.6 | Apache-2.0 | https://pypi.org/project/tzdata/2026.6/ | Time zone database support |
| zipp | 3.23.1 | MIT | https://pypi.org/project/zipp/3.23.1/ | ZIP-based package resource support |

The listed purposes describe the packages' general roles.
Not every supporting package is necessarily exercised
during each project execution.

Although pytest is installed, the submitted automated
tests are executed directly using Python and shell scripts.

## 4. Python Standard Library

The following modules are included with Python 3.9.6
and do not require separate installation.

Source: https://docs.python.org/3.9/library/

License information:
https://docs.python.org/3.9/license.html

| Module | Purpose |
|---|---|
| socket | TCP and UDP network communication |
| threading | Concurrent TCP client connections |
| json | Message serialization and deserialization |
| random | Synthetic sensor readings and simulated packet loss |
| time | Timestamps, latency measurement, and timeouts |
| argparse | Command-line argument processing |
| uuid | Unique publisher session identifiers |
| base64 | Encoding and decoding encrypted messages |
| os | File operations and secure random byte generation |
| pathlib | File and directory path management |
| csv | Recording experimental measurements |
| re | Extracting performance metrics from publisher logs |
| signal | Controlled termination of experiment processes |
| subprocess | Automated execution of networking programs |
| sys | Python interpreter and process management |
| datetime | Timestamped experiment directories |

The setup and testing scripts also use standard Python
environment and file-management functionality.

## 5. Datasets and Experimental Materials

### Synthetic Sensor Data

- Source: Project publisher programs.
- Version: Submitted project revision.
- Ownership: Project team-generated material.
- Purpose: Simulating temperature sensor measurements.

Temperature values are generated programmatically.
No external sensor dataset is required.

### Experimental Results

- Source: Project networking programs.
- Location: results/ and logs/.
- Ownership: Project team-generated material.
- Purpose: Evaluating packet delivery ratio, latency,
  retransmissions, throughput, and experiment duration.

The formal experimental evaluation consists of seven
scenarios with 100 original messages per scenario,
for a total of 700 original messages.

### Performance Graphs

- Source: analyze_results.py.
- Location: figures/.
- Ownership: Project team-generated visualizations.
- Purpose: Presenting measured experimental results.

### Result Screenshots

- Source: Actual project output and generated graphs.
- Location: screenshots/.
- Ownership: Project team-generated screenshots.
- Purpose: Demonstrating normal operation, simulated
  packet loss, recovery, security, and performance.

Screenshot descriptions are provided in
screenshots/CAPTIONS.md.

## 6. External Code and Other Materials

No separately downloaded third-party datasets, external
packet captures, stock images, or copied code samples
have been identified in the implementation reviewed
for this document.

Both team members must confirm whether additional
external materials were reused and document them here
before final submission.

Any external academic references used in the final
report should also be included in its reference section.

## 7. AI-Assisted Development

ChatGPT was used to assist with project planning,
implementation, debugging, experiment design, data
analysis, testing scripts, and documentation.

AI-assisted material is disclosed separately in
AI_USE.md and the relevant AI interaction records.

The project team is responsible for reviewing,
testing, and validating the submitted implementation.

## 8. License and Dependency Verification

Package versions were obtained from requirements.txt
and the installed Python virtual environment.

License information was obtained from installed
package metadata using Python's importlib.metadata
module on December 6, 2026.

Some packages report general license categories rather
than precise SPDX license identifiers. Their original
distribution license files provide the authoritative
license terms, including notices for bundled components.

Package source links refer to version-specific PyPI
distribution pages.

Dependencies are installed using requirements.txt.
The project submission does not redistribute the
virtual environment or installed dependency binaries.

