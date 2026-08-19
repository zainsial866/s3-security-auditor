# 🔒 S3 Security Auditor

[![Language](https://img.shields.io/badge/Language-Python-3776ab?style=flat&logo=python)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-AWS-FF9900?style=flat&logo=amazon-aws)](https://aws.amazon.com/)
[![SDK](https://img.shields.io/badge/SDK-boto3-ff9999?style=flat)](https://boto3.amazonaws.com/)
[![Topic](https://img.shields.io/badge/Topic-Cloud%20Security-0066cc?style=flat)](https://github.com/topics/cloud-security)
[![Compliance](https://img.shields.io/badge/Compliance-S3%20Audit-green?style=flat)](https://docs.aws.amazon.com/AmazonS3/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=flat)](LICENSE)

A lightweight, security-focused Python tool for auditing AWS S3 buckets against cloud security best practices. Built for Cloud Security Engineers to quickly identify misconfigurations and compliance gaps.

```
┌─────────────────────────────────────────────────────────┐
│         AWS S3 SECURITY AUDIT WORKFLOW                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  1. INVENTORY      →  List all S3 buckets              │
│  2. AUDIT          →  Check security controls          │
│  3. REPORT         →  Export findings & compliance      │
│  4. REMEDIATE      →  Take action on gaps              │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📋 Features

| Check | Description | Compliance |
|-------|-------------|-----------|
| **Encryption** | Server-side encryption (SSE-S3/SSE-KMS) | AWS Best Practices, HIPAA, PCI-DSS |
| **Versioning** | Object version control for recovery | Data Protection, Backup Strategy |
| **Logging** | Access logs to CloudTrail/S3 | Compliance, Audit Trail, Forensics |
| **Public Access Block** | Prevents accidental public exposure | Security Best Practice, CIS Benchmark |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- AWS Account with S3 access
- boto3 library

### Installation

```bash
# Clone the repository
git clone https://github.com/zainsial866/s3-security-auditor.git
cd s3-security-auditor

# Install dependencies
pip install -r requirements.txt

# Configure AWS credentials
aws configure
```

### Usage

**Run audit against your AWS account:**
```bash
python src/auditor.py
```

**Run in demo mode (no AWS credentials needed):**
```bash
python src/auditor.py --demo
```

**Export audit report to JSON:**
```bash
python src/auditor.py --export
```

---

## 📊 Sample Output

```
======================================================================
🔒 AWS S3 SECURITY AUDIT TOOL
======================================================================
Started: 2024-08-19 14:35:22

📦 Bucket: production-data-bucket
  ✓ Encryption: ENABLED
  ✓ Versioning: ENABLED
  ✓ Logging: ENABLED
  ✓ Public Access Block: ALL BLOCKED

📦 Bucket: logs-archive-bucket
  ✓ Encryption: ENABLED
  ✗ Versioning: DISABLED
  ✓ Logging: ENABLED
  ✓ Public Access Block: ALL BLOCKED

📦 Bucket: dev-testing-bucket
  ✗ Encryption: DISABLED
  ✗ Versioning: DISABLED
  ✗ Logging: DISABLED
  ✗ Public Access Block: PARTIALLY OPEN

======================================================================
📊 AUDIT SUMMARY
======================================================================
Total Buckets: 3
Secure Buckets: 1/3
Compliance Rate: 33.3%
======================================================================
```

---

## 🛠️ Architecture

```
s3-security-auditor/
├── src/
│   └── auditor.py          # Main audit engine
├── docs/
│   ├── REMEDIATION.md      # How to fix findings
│   └── ARCHITECTURE.md     # Design & principles
├── tests/
│   └── test_auditor.py     # Unit tests
├── output/
│   └── sample_report.json  # Example output
├── requirements.txt        # Dependencies
├── .gitignore             # Git exclusions
├── SECURITY.md            # Security policy
└── README.md              # This file
```

---

## 🔍 How It Works

### Phase 1: Discovery
- Connect to AWS using boto3
- List all S3 buckets in account
- Establish baseline inventory

### Phase 2: Auditing
- Check encryption configuration
- Verify versioning status
- Validate logging setup
- Inspect public access controls

### Phase 3: Reporting
- Compile findings
- Calculate compliance rate
- Export results (JSON format)
- Identify remediation priorities

---

## 🛡️ Security Checks Explained

### Encryption
**Why?** Protects data at rest from unauthorized access.
```
COMPLIANT:   get_bucket_encryption() returns ServerSideEncryption config
NON-COMPLIANT: No encryption configured
FIX:         aws s3api put-bucket-encryption --bucket <name> ...
```

### Versioning
**Why?** Enables recovery from accidental deletion or modification.
```
COMPLIANT:   Versioning = Enabled
NON-COMPLIANT: Versioning = Suspended/Disabled
FIX:         aws s3api put-bucket-versioning --bucket <name> ...
```

### Logging
**Why?** Creates audit trail for compliance and forensics.
```
COMPLIANT:   Logging target configured
NON-COMPLIANT: No logging configured
FIX:         aws s3api put-bucket-logging --bucket <name> ...
```

### Public Access Block
**Why?** Prevents accidental public exposure of sensitive data.
```
COMPLIANT:   All four public access blocks enabled
NON-COMPLIANT: Any block is disabled
FIX:         aws s3api put-public-access-block --bucket <name> ...
```

---

## 📚 Skills Practiced

- **AWS SDK (boto3):** Client initialization, exception handling, API calls
- **Cloud Security:** S3 configuration audit, compliance assessment, best practices
- **Python OOP:** Class design, method organization, error handling
- **CLI Tools:** Argument parsing, demo modes, JSON export
- **Security Automation:** Systematic vulnerability assessment

---

## 🔐 Usage Scenarios

| Scenario | Command |
|----------|---------|
| Quick compliance check | `python src/auditor.py` |
| Test tool without AWS | `python src/auditor.py --demo` |
| Generate audit report | `python src/auditor.py --export` |
| Scheduled audits | `0 9 * * 1 python /path/to/auditor.py --export` |

---

## 📖 Lessons Learned

1. **boto3 patterns:** Error handling for missing configurations
2. **Security auditing:** Systematic approach to multi-faceted checks
3. **Cloud best practices:** Understanding Why each check matters
4. **Reporting:** Compliance metrics and actionable findings

---

## 🚀 Future Improvements

- [ ] CloudFront distribution audit
- [ ] IAM policy analysis
- [ ] KMS key rotation checks
- [ ] Automated remediation mode
- [ ] Web UI for report visualization
- [ ] Integration with GuardDuty findings
- [ ] Slack notifications for compliance gaps

---

## ⚠️ Disclaimer

This tool is for authorized security audits only. Unauthorized access to AWS accounts is illegal.

---

## 📄 License

MIT License - See LICENSE file

---

## 👤 Author

**Zain** - Cloud Security Engineer  
📧 zainsial866@gmail.com  
🔗 [GitHub](https://github.com/zainsial866) | [LinkedIn](https://linkedin.com/in/iamzsial/)

---

## 🤝 Contributing

Found a bug? Have a feature idea?
1. Fork the repo
2. Create a feature branch
3. Submit a pull request

---

**Last Updated:** August 2024  
**Status:** Active Development
