---
vulnerability_name: Software and Data Integrity Failures
filename: A08-2021-Software-and-Data-Integrity-Failures.md
date_generated: July 31, 2025
owasp_category: A08:2021
---

# A08:2021 – Software and Data Integrity Failures

## Overview

A new category focusing on "making assumptions related to software updates, critical data, and CI/CD pipelines without verifying integrity." It has one of the highest weighted impacts from CVE/CVSS data, reflecting the serious consequences when integrity controls fail.

## Description

This vulnerability occurs when code and infrastructure fail to protect against integrity violations. Key risks include:
- **Relying on plugins, libraries, or modules** from untrusted sources, repositories, and Content Delivery Networks (CDNs)
- **Insecure CI/CD pipelines** that could allow unauthorized access, malicious code injection, or system compromise
- **Auto-update functionality** without proper integrity verification that could deliver malicious updates
- **Serialized data** that can be viewed and modified by attackers without proper validation

**Attack Scenarios:**
- Supply chain attacks through compromised dependencies
- Malicious code injection through insecure CI/CD processes
- Data tampering through insecure serialization
- Compromised software updates delivered to users

## How to Prevent

**Software Supply Chain Security:**
1. **Use digital signatures** to verify software and data source authenticity and integrity
2. **Consume trusted repositories** for libraries and dependencies with established security practices
3. **Utilize software supply chain security tools** like OWASP Dependency Check or OWASP CycloneDX

**Development Process Controls:**
4. **Implement review processes** for code and configuration changes to prevent unauthorized modifications
5. **Ensure CI/CD pipeline has proper segregation** with appropriate access controls and environment isolation
6. **Avoid sending unsigned serialized data** to untrusted clients without integrity checks or digital signatures

**Verification and Monitoring:**
- **Implement integrity monitoring** for critical software components and data
- **Use checksums and cryptographic hashes** to verify component integrity
- **Establish secure software update mechanisms** with proper verification before deployment
- **Monitor for unauthorized changes** to critical application components and data

The guidance emphasizes **proactive verification and careful management** of software and data sources to prevent potential compromises throughout the software development and deployment lifecycle.