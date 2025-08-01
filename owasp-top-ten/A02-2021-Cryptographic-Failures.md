---
vulnerability_name: Cryptographic Failures
filename: A02-2021-Cryptographic-Failures.md
date_generated: July 31, 2025
owasp_category: A02:2021
---

# A02:2021 – Cryptographic Failures

## Overview

Shifting up one position to #2, previously known as Sensitive Data Exposure, the focus is on failures related to cryptography (or lack thereof). The key weaknesses include issues with password storage, weak crypto algorithms, and insufficient entropy.

## Description

The vulnerability centers on inadequate protection of sensitive data, including:
- **Transmitting data in clear text**: This concerns protocols such as HTTP, SMTP, FTP, and also using upgrades like STARTTLS
- **Using outdated or weak cryptographic algorithms**: Including old or weak hashing functions for passwords
- **Improper key management**: Poor generation, storage, rotation, and protection of cryptographic keys
- **Lack of encryption enforcement**: Not enforcing encryption on the browser side or not properly validating server certificates
- **Insufficient validation of server certificates**: Not properly checking certificate validity during encrypted connections
- **Insecure cryptographic practices**: Using deprecated functions or implementing crypto incorrectly

## How to Prevent

Key prevention strategies include:
- **Classify and minimize sensitive data storage**: Don't store sensitive data unnecessarily and discard it as soon as possible
- **Encrypt all sensitive data at rest and in transit**: Ensure encryption covers all sensitive information
- **Use up-to-date, strong standard algorithms**: Implement modern, proven cryptographic algorithms and protocols
- **Implement proper key management**: Use secure key generation, rotation, and storage practices
- **Use secure protocols**: Implement TLS with secure configurations and Perfect Forward Secrecy (PFS) ciphers
- **Store passwords with strong, adaptive hashing functions**: Use functions like Argon2, scrypt, bcrypt, or PBKDF2
- **Use authenticated encryption**: Implement encryption modes that provide both confidentiality and authenticity
- **Avoid deprecated cryptographic functions**: Don't use MD5, SHA1, or other outdated algorithms
- **Independently verify security configurations**: Test and validate cryptographic implementations regularly

The core message is to implement robust, modern cryptographic practices that protect sensitive information throughout its lifecycle.