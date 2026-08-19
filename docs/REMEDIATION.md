# 🔧 S3 Security Remediation Guide

This guide walks through fixing each security finding from the audit.

---

## 1️⃣ Enable Encryption

### Problem
Bucket lacks server-side encryption.

### Solution (AWS CLI)

```bash
# Enable default encryption (AES256)
aws s3api put-bucket-encryption \
  --bucket <bucket-name> \
  --server-side-encryption-configuration '{
    "Rules": [
      {
        "ApplyServerSideEncryptionByDefault": {
          "SSEAlgorithm": "AES256"
        }
      }
    ]
  }'

# OR use KMS-managed keys (more control)
aws s3api put-bucket-encryption \
  --bucket <bucket-name> \
  --server-side-encryption-configuration '{
    "Rules": [
      {
        "ApplyServerSideEncryptionByDefault": {
          "SSEAlgorithm": "aws:kms",
          "KMSMasterKeyID": "arn:aws:kms:region:account:key/key-id"
        }
      }
    ]
  }'
```

### Verify
```bash
aws s3api get-bucket-encryption --bucket <bucket-name>
```

---

## 2️⃣ Enable Versioning

### Problem
Bucket versioning not enabled. Deleted objects cannot be recovered.

### Solution (AWS CLI)

```bash
# Enable versioning
aws s3api put-bucket-versioning \
  --bucket <bucket-name> \
  --versioning-configuration Status=Enabled

# To SUSPEND (not disable) versioning later
aws s3api put-bucket-versioning \
  --bucket <bucket-name> \
  --versioning-configuration Status=Suspended
```

### Verify
```bash
aws s3api get-bucket-versioning --bucket <bucket-name>
```

---

## 3️⃣ Enable Logging

### Problem
No access logs. Cannot audit who accessed the bucket.

### Solution (AWS CLI)

#### Step 1: Create a log bucket (if not exists)
```bash
aws s3api create-bucket \
  --bucket <log-bucket-name> \
  --region us-east-1
```

#### Step 2: Enable logging on target bucket
```bash
aws s3api put-bucket-logging \
  --bucket <bucket-name> \
  --bucket-logging-status '{
    "LoggingEnabled": {
      "TargetBucket": "<log-bucket-name>",
      "TargetPrefix": "logs/"
    }
  }'
```

### Verify
```bash
aws s3api get-bucket-logging --bucket <bucket-name>
```

---

## 4️⃣ Enable Public Access Block

### Problem
Bucket can be made public via misconfigured policies.

### Solution (AWS CLI)

```bash
# Block ALL public access (RECOMMENDED)
aws s3api put-public-access-block \
  --bucket <bucket-name> \
  --public-access-block-configuration \
    "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"
```

### Verify
```bash
aws s3api get-public-access-block --bucket <bucket-name>
```

---

## 🔄 Automated Remediation (Terraform)

```hcl
resource "aws_s3_bucket" "secure_bucket" {
  bucket = "my-secure-bucket"
}

# Encryption
resource "aws_s3_bucket_server_side_encryption_configuration" "example" {
  bucket = aws_s3_bucket.secure_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Versioning
resource "aws_s3_bucket_versioning" "example" {
  bucket = aws_s3_bucket.secure_bucket.id

  versioning_configuration {
    status = "Enabled"
  }
}

# Logging
resource "aws_s3_bucket_logging" "example" {
  bucket = aws_s3_bucket.secure_bucket.id

  target_bucket = aws_s3_bucket.log_bucket.id
  target_prefix = "logs/"
}

# Public Access Block
resource "aws_s3_bucket_public_access_block" "example" {
  bucket = aws_s3_bucket.secure_bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
```

---

## 📋 Priority Remediation Order

1. **🔴 CRITICAL:** Public Access Block (prevents accidental exposure)
2. **🟠 HIGH:** Encryption (protects data at rest)
3. **🟡 MEDIUM:** Logging (enables audit trail)
4. **🟢 LOW:** Versioning (enables recovery)

---

## ✅ Verification Checklist

After remediation, run the auditor again:
```bash
python src/auditor.py
```

Confirm all buckets show:
- ✓ Encryption: ENABLED
- ✓ Versioning: ENABLED
- ✓ Logging: ENABLED
- ✓ Public Access Block: ALL BLOCKED

---

## 🆘 Troubleshooting

### "AccessDenied" error
Your IAM user lacks permissions. Add these to your policy:
```json
{
  "Effect": "Allow",
  "Action": [
    "s3:PutBucketEncryption",
    "s3:PutBucketVersioning",
    "s3:PutBucketLogging",
    "s3:PutPublicAccessBlock"
  ],
  "Resource": "arn:aws:s3:::*"
}
```

### Logging setup fails
Ensure the log bucket exists and your bucket has permission:
```bash
# Add bucket policy to log bucket
aws s3api put-bucket-policy --bucket <log-bucket> \
  --policy '{
    "Version": "2012-10-17",
    "Statement": [
      {
        "Sid": "S3LoggingPolicy",
        "Effect": "Allow",
        "Principal": {
          "Service": "logging.s3.amazonaws.com"
        },
        "Action": "s3:PutObject",
        "Resource": "arn:aws:s3:::<log-bucket>/*"
      }
    ]
  }'
```

---

**Last Updated:** August 2024
