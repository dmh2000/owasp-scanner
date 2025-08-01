---
vulnerability_name: Broken Access Control
filename: A01-2021-Broken-Access-Control.md
date_generated: July 31, 2025
owasp_category: A01:2021
---

# A01:2021 – Broken Access Control

## Overview

94% of applications were tested for some form of broken access control with the average incidence rate of 3.81%, making it a significant security vulnerability. It moved up to the top position in the OWASP Top 10 list, highlighting its critical importance in application security.

## Description

Broken access control occurs when users can act outside their intended permissions, potentially leading to:
- Unauthorized information disclosure
- Data modification or destruction
- Performing business functions beyond user limits

Common vulnerabilities include:
- Violating least privilege principles by granting access when none should be granted
- Bypassing access control checks by modifying URLs, internal application states, or HTML pages
- Allowing unauthorized account access through privilege elevation
- Metadata manipulation such as tampering with JSON Web Tokens (JWT) or cookies
- CORS misconfigurations allowing unauthorized API access

## How to Prevent

Key prevention strategies include:
- **Deny by default**: Deny access by default for non-public resources except for public resources
- **Implement consistent access control mechanisms** throughout the application and minimize Cross-Origin Resource Sharing (CORS) usage
- **Enforce record ownership** rather than accepting user-provided ownership information
- **Implement domain-specific business limits** on business functions
- **Disable web server directory listing** and ensure file metadata and backup files are not present in web roots
- **Log access control failures** and alert administrators when appropriate
- **Rate limit API access** to minimize the harm from automated attack tooling
- **Invalidate session identifiers** after logout on the server
- **Develop functional access control tests** as part of unit and integration testing

The goal is to ensure access control is "only effective in trusted server-side code" where attackers cannot modify access checks.