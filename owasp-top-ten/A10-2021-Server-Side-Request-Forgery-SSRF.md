---
vulnerability_name: Server-Side Request Forgery (SSRF)
filename: A10-2021-Server-Side-Request-Forgery-SSRF.md
date_generated: July 31, 2025
owasp_category: A10:2021
---

# A10:2021 – Server-Side Request Forgery (SSRF)

## Overview

The SSRF category was added based on community survey data, showing "a relatively low incidence rate with above average testing coverage and above-average Exploit and Impact potential ratings." This reflects the serious consequences when SSRF vulnerabilities are exploited, despite their relative rarity.

## Description

SSRF occurs "whenever a web application is fetching a remote resource without validating the user-supplied URL." This vulnerability allows attackers to:
- **Force an application to send crafted requests** to unexpected destinations, potentially internal systems
- **Bypass network protections** like firewalls, VPNs, and network access control lists
- **Exploit increasing web application features** that involve URL fetching, such as webhooks, file imports, or API integrations

**Common Attack Scenarios:**
- Accessing internal services and resources not intended for external access
- Port scanning internal networks through the vulnerable application
- Reading sensitive files from internal systems
- Bypassing authentication to internal services
- Potential remote code execution on internal systems

## How to Prevent

**Network Layer Defenses:**
- **Segment remote resource access functionality** in separate networks to reduce the attack surface
- **Enforce "deny by default" firewall policies** or network access control rules
- **Log all network flows** on firewalls to monitor and detect suspicious activities

**Application Layer Controls:**
- **Sanitize and validate all client-supplied input** including URLs, headers, and parameters
- **Enforce URL schema, port, and destination** with a positive allow list of approved resources
- **Disable HTTP redirections** or strictly validate redirect destinations
- **Avoid sending raw responses** to clients without proper filtering and validation

**Additional Security Measures:**
- **Avoid deploying security services** on front systems (demilitarized zones) where they could be accessed through SSRF
- **Use network encryption** (VPNs, etc.) on front systems in high-protection environments
- **Implement URL parsing consistency** across the application to prevent bypass techniques
- **Monitor and alert** on unusual outbound network requests from the application

**Key Prevention Principle:** 
**"Do not mitigate SSRF via the use of a deny list or regular expression"** as these approaches are easily bypassed. Instead, use positive validation and network-level controls for robust protection.