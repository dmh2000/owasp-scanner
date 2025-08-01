---
vulnerability_name: Vulnerable and Outdated Components
filename: A06-2021-Vulnerable-and-Outdated-Components.md
date_generated: July 31, 2025
owasp_category: A06:2021
---

# A06:2021 – Vulnerable and Outdated Components

## Overview

The category was ranked #2 in community surveys and is notable for having "no Common Vulnerability and Exposures (CVEs) mapped to the included CWEs", resulting in a default exploit/impact weight of 5.0. This reflects the widespread and serious nature of component-related vulnerabilities.

## Description

An organization is likely vulnerable to this risk if they:
- **"Do not know the versions of all components you use"** including both client-side and server-side components
- **Have software that is "vulnerable, unsupported, or out of date"** including the OS, web/application server, database management system (DBMS), applications, APIs, runtime environments, and libraries
- **"Do not scan for vulnerabilities regularly"** or subscribe to security bulletins related to components in use
- **"Do not fix or upgrade... dependencies in a risk-based, timely fashion"** as part of regular maintenance
- **Fail to "test the compatibility of updated... libraries"** which can lead to configuration and compatibility issues

This vulnerability class encompasses risks from using third-party libraries, frameworks, and other software components that contain known security flaws or are no longer maintained.

## How to Prevent

**Component Management:**
- **Remove unused dependencies** and unnecessary features, components, files, and documentation
- **"Continuously inventory the versions of... components and their dependencies"** using tools like versions, OWASP Dependency Check, retire.js, etc.
- **Use tools to monitor vulnerability databases** and security advisories for components in use

**Secure Sourcing:**
- **"Only obtain components from official sources over secure links"** to ensure authenticity and integrity
- **"Monitor for libraries and components that are unmaintained"** or do not create security patches for older versions

**Ongoing Maintenance:**
- **Establish "an ongoing plan for monitoring, triaging, and applying updates"** or configuration changes for the lifetime of the application or portfolio
- **Test updated components** in a staging environment before deploying to production
- **Implement a risk-based approach** to prioritizing component updates based on threat assessment

The core message is **proactively managing software components** to minimize security risks from outdated or vulnerable elements. This requires treating component security as an ongoing operational concern rather than a one-time assessment.