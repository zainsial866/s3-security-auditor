import boto3
import json
import sys
from datetime import datetime

class S3SecurityAuditor:
    """S3 Bucket Security Auditor - Analyze buckets for security best practices"""
    
    def __init__(self, demo_mode=False):
        self.demo_mode = demo_mode
        if not demo_mode:
            self.s3 = boto3.client('s3')
        self.report = {
            "timestamp": datetime.now().isoformat(),
            "buckets": [],
            "summary": {}
        }
    
    def audit_s3_buckets(self):
        """Audit all S3 buckets for security best practices"""
        
        print("=" * 70)
        print("🔒 AWS S3 SECURITY AUDIT TOOL")
        print("=" * 70)
        print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        if self.demo_mode:
            self._demo_audit()
        else:
            self._real_audit()
        
        self._print_summary()
    
    def _real_audit(self):
        """Perform real audit against AWS account"""
        try:
            response = self.s3.list_buckets()
            buckets = response['Buckets']
            
            if not buckets:
                print("⚠️  No S3 buckets found in your account.\n")
                return
            
            for bucket in buckets:
                self._audit_single_bucket(bucket['Name'])
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            sys.exit(1)
    
    def _audit_single_bucket(self, bucket_name):
        """Audit a single bucket"""
        bucket_info = {"name": bucket_name, "checks": {}}
        
        print(f"📦 Bucket: {bucket_name}")
        
        # Check encryption
        try:
            self.s3.get_bucket_encryption(Bucket=bucket_name)
            print("  ✓ Encryption: ENABLED")
            bucket_info["checks"]["encryption"] = True
        except:
            print("  ✗ Encryption: DISABLED")
            bucket_info["checks"]["encryption"] = False
        
        # Check versioning
        versioning = self.s3.get_bucket_versioning(Bucket=bucket_name)
        status = versioning.get('Status', 'Disabled')
        is_enabled = status == 'Enabled'
        print(f"  {'✓' if is_enabled else '✗'} Versioning: {status.upper()}")
        bucket_info["checks"]["versioning"] = is_enabled
        
        # Check logging
        try:
            self.s3.get_bucket_logging(Bucket=bucket_name)
            print("  ✓ Logging: ENABLED")
            bucket_info["checks"]["logging"] = True
        except:
            print("  ✗ Logging: DISABLED")
            bucket_info["checks"]["logging"] = False
        
        # Check public access block
        try:
            block = self.s3.get_public_access_block(Bucket=bucket_name)
            config = block['PublicAccessBlockConfiguration']
            all_blocked = all([
                config['BlockPublicAcls'],
                config['BlockPublicPolicy'],
                config['IgnorePublicAcls'],
                config['RestrictPublicBuckets']
            ])
            print(f"  {'✓' if all_blocked else '✗'} Public Access Block: {'ALL BLOCKED' if all_blocked else 'PARTIALLY OPEN'}")
            bucket_info["checks"]["public_block"] = all_blocked
        except:
            print("  ⚠️  Public Access Block: NOT CONFIGURED")
            bucket_info["checks"]["public_block"] = False
        
        print()
        self.report["buckets"].append(bucket_info)
    
    def _demo_audit(self):
        """Run demo audit with sample data"""
        demo_buckets = [
            {
                "name": "production-data-bucket",
                "checks": {
                    "encryption": True,
                    "versioning": True,
                    "logging": True,
                    "public_block": True
                }
            },
            {
                "name": "logs-archive-bucket",
                "checks": {
                    "encryption": True,
                    "versioning": False,
                    "logging": True,
                    "public_block": True
                }
            },
            {
                "name": "dev-testing-bucket",
                "checks": {
                    "encryption": False,
                    "versioning": False,
                    "logging": False,
                    "public_block": False
                }
            }
        ]
        
        for bucket in demo_buckets:
            print(f"📦 Bucket: {bucket['name']}")
            
            enc = bucket["checks"]["encryption"]
            print(f"  {'✓' if enc else '✗'} Encryption: {'ENABLED' if enc else 'DISABLED'}")
            
            ver = bucket["checks"]["versioning"]
            print(f"  {'✓' if ver else '✗'} Versioning: {'ENABLED' if ver else 'DISABLED'}")
            
            log = bucket["checks"]["logging"]
            print(f"  {'✓' if log else '✗'} Logging: {'ENABLED' if log else 'DISABLED'}")
            
            pub = bucket["checks"]["public_block"]
            print(f"  {'✓' if pub else '✗'} Public Access Block: {'ALL BLOCKED' if pub else 'PARTIALLY OPEN'}")
            
            print()
            self.report["buckets"].append(bucket)
    
    def _print_summary(self):
        """Print audit summary"""
        total = len(self.report["buckets"])
        if total == 0:
            return
        
        secure_count = 0
        for bucket in self.report["buckets"]:
            if all(bucket["checks"].values()):
                secure_count += 1
        
        print("=" * 70)
        print("📊 AUDIT SUMMARY")
        print("=" * 70)
        print(f"Total Buckets: {total}")
        print(f"Secure Buckets: {secure_count}/{total}")
        print(f"Compliance Rate: {(secure_count/total)*100:.1f}%")
        print("=" * 70 + "\n")
        
        self.report["summary"] = {
            "total_buckets": total,
            "secure_buckets": secure_count,
            "compliance_rate": round((secure_count/total)*100, 1)
        }
    
    def export_report(self, filename="audit_report.json"):
        """Export audit report as JSON"""
        with open(filename, 'w') as f:
            json.dump(self.report, f, indent=2, default=str)
        print(f"✓ Report exported to {filename}")


if __name__ == "__main__":
    # Use demo_mode=True to test without AWS credentials
    # Use demo_mode=False with real AWS account
    
    demo = "--demo" in sys.argv
    
    auditor = S3SecurityAuditor(demo_mode=demo)
    auditor.audit_s3_buckets()
    
    if "--export" in sys.argv:
        auditor.export_report()
