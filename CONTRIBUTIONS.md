# Team Contribution Statement

## Project Information

- **Project:** Secure Sensor Messaging
- **Course:** CSC 4220 – Computer Networks
- **Team Members:** Tony Nguyen and Shrey Bodapati

## 1. Tony Nguyen

### Planned Responsibilities

- Design the sensor messaging system architecture.
- Implement TCP and UDP communication.
- Implement reliable UDP communication.
- Implement message encryption and authentication.
- Develop performance measurement and experiment automation tools.
- Maintain the GitHub repository and technical documentation.

### Completed Work

- Implemented the TCP publisher, server, and subscriber.
- Implemented UDP best-effort and reliable delivery modes.
- Implemented acknowledgments, timeouts, retransmissions, and duplicate detection.
- Integrated AES-256-GCM encryption and message authentication.
- Implemented simulated packet loss.
- Developed CSV-based performance logging.
- Conducted the seven formal experimental scenarios involving 700 original sensor messages.
- Developed the data analysis script and generated performance graphs.
- Created automated setup, testing, and experiment reproduction scripts.
- Verified project installation and execution using a fresh GitHub clone.
- Prepared technical documentation, result screenshots, and third-party software documentation.

### Primary Code and Test Ownership

| File or Directory | Responsibility |
|---|---|
| `server.py` | TCP server implementation |
| `publisher.py` | TCP publisher implementation |
| `subscriber.py` | TCP subscriber implementation |
| `udp_server.py` | UDP server and packet loss simulation |
| `udp_publisher.py` | UDP publisher and reliable delivery |
| `udp_subscriber.py` | UDP subscriber and duplicate detection |
| `security.py` | Encryption and authentication |
| `metrics.py` | Performance measurement |
| `test_security.py` | Security verification |
| `test_metrics.py` | Performance logging verification |
| `analyze_results.py` | Data processing and visualization |
| `scripts/` | Automated setup, testing, and reproduction |
| `config/` | Safe sample configuration |
| `README.md` | Technical documentation |
| `THIRD_PARTY.md` | Third-party software attribution |
| `screenshots/` | Experimental evidence and captions |

### Report Contributions

Provided technical implementation details, experimental measurements, performance graphs, security explanations, and reproducibility information for the final report.

### Peer Review

Participated in reviewing testing procedures, debugging findings, and experimental results with Shrey Bodapati.

## 2. Shrey Bodapati

### Planned Responsibilities

- Test the networking system.
- Identify and assist with resolving implementation bugs.
- Review system functionality and reliability.
- Prepare and organize the final project report.
- Document experimental findings and project limitations.

### Completed Work

- Participated in system testing and validation.
- Assisted with identifying and resolving implementation issues.
- Participated in reviewing project functionality.
- Specific completed tests and bug fixes: [Confirm with Shrey before submission.]

### Primary Code and Test Ownership

| Component | Responsibility |
|---|---|
| System integration | Testing and validation |
| TCP communication | Functional testing |
| UDP communication | Functional and reliability testing |
| Debugging | Identifying and assisting with resolving implementation issues |
| Final report | Primary report preparation |

Specific test cases and code changes owned by Shrey: [Confirm with Shrey before submission.]

### Report Contributions

Primary responsibility for preparing the final report, including the following planned sections:

- Problem statement and objectives
- Relevant computer networking concepts
- System design and implementation
- Experimental methodology
- Experimental results and discussion
- Security analysis
- Project limitations
- Conclusion and references

Completed report sections: [Confirm after the report is finalized.]

### Peer Review

Participated in reviewing Tony Nguyen's networking implementation and testing its functionality.

Specific code reviewed and feedback provided: [Confirm with Shrey before submission.]

## 3. Shared Responsibilities

Both team members contributed to the following project activities:

- Project planning and coordination.
- Discussion of system requirements.
- Testing and debugging.
- Reviewing experimental findings.
- Preparing the final project submission.
- Reviewing project accuracy and completeness.
- Disclosing relevant AI-assisted work.

## 4. AI-Assisted Contributions

Both team members used AI assistance during project development.

AI usage is documented separately in `AI_USE.md` and the accompanying AI interaction records.

Each team member is responsible for reviewing, understanding, and validating AI-assisted material used in their contributions.

## 5. Team Verification

Both team members must review this contribution statement and confirm that it accurately reflects their individual and shared contributions before final submission.

- Tony Nguyen: Pending final confirmation
- Shrey Bodapati: Pending final confirmation
