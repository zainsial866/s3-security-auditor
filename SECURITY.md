# 🛡️ Security Policy

## AWS Credentials Handling

**⚠️ NEVER:**
- Commit AWS access keys to Git
- Hardcode credentials in source code
- Share credentials in issues or documentation

**DO:**
- Use `aws configure` to store credentials locally (~/.aws/credentials)
- Use IAM roles when running on EC2/Lambda
- Rotate access keys regularly
- Use temporary credentials (STS) for restricted access

## Report Files

Audit reports may contain sensitive information about your S3 buckets:
- **DO NOT** commit `audit_report.json` to Git
- **DO NOT** share reports via unencrypted channels
- **DO** treat reports as sensitive documents

## IAM Permissions Required

Minimum permissions needed for this tool:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListAllMyBuckets",
        "s3:GetBucketEncryption",
        "s3:GetBucketVersioning",
        "s3:GetBucketLogging",
        "s3:GetPublicAccessBlock"
      ],
      "Resource": "*"
    }
  ]
}
```

**Principle of Least Privilege:** This tool only READS bucket configurations. It does NOT modify anything.

## Responsible Disclosure

If you discover a vulnerability in this tool:
1. Email: zainsial866@gmail.com
2. Do NOT create a public GitHub issue
3. Include proof of concept if possible
4. Allow 30 days for response

## Compliance

This tool helps audit for:
- ✓ AWS Security Best Practices
- ✓ CIS AWS Foundations Benchmark
- ✓ HIPAA/PCI-DSS requirements (Encryption, Versioning, Logging)

It is NOT a substitute for professional security assessments.

---

**Last Updated:** August 2024
