---
vulnerability_name: Identification and Authentication Failures
filename: A07-2021-Identification-and-Authentication-Failures.md
date_generated: July 31, 2025
owasp_category: A07:2021
---

# A07:2021 – Identification and Authentication Failures

## Overview

Previously known as "Broken Authentication", this category now includes weaknesses related to identification failures, covering 22 Common Weakness Enumerations (CWEs). This expanded scope reflects the broader range of identity-related security issues beyond traditional authentication mechanisms.

## Description

Authentication vulnerabilities occur when an application has weaknesses such as:
- **Allowing automated attacks** like credential stuffing, brute force, or dictionary attacks
- **Permitting weak or default passwords** that are easily guessable or compromised
- **"Using plain text, encrypted, or weakly hashed passwords"** for credential storage
- **Lacking multi-factor authentication** to provide additional security layers
- **Improperly managing session identifiers** including exposure in URLs, not rotating after login, or improper invalidation

**Common Attack Scenarios:**
- Credential stuffing attacks using lists of known passwords
- Brute force attacks against user accounts
- Session hijacking through predictable session identifiers
- Bypass of authentication mechanisms through flawed implementation

## How to Prevent

**Strong Authentication Controls:**
- **Implement multi-factor authentication** to prevent automated credential stuffing and brute force attacks
- **Avoid default credentials** especially for administrative users and systems
- **"Implement weak password checks"** against lists of known bad passwords (e.g., top 10,000 worst passwords)
- **Align password policies with NIST guidelines** focusing on length and complexity requirements

**Session Management:**
- **Use secure, server-side session management** with the following characteristics:
  - **Random, high-entropy session IDs** that cannot be predicted or guessed
  - **Proper session invalidation** after logout, idle timeout, and absolute timeout
  - **Secure storage of session identifiers** not exposed in URLs or logs

**Attack Prevention:**
- **Limit and log failed login attempts** with appropriate rate limiting and monitoring
- **Implement account lockout policies** balanced with usability considerations
- **Use secure communication channels** for all authentication-related operations
- **Monitor for suspicious authentication patterns** and implement alerting

The goal is to create **robust authentication mechanisms** that protect against various credential-based attacks while maintaining usability for legitimate users.