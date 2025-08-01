---
vulnerability_name: Security Misconfiguration
filename: A05-2021-Security-Misconfiguration.md
date_generated: July 31, 2025
owasp_category: A05:2021
---

# A05:2021 – Security Misconfiguration

## Overview

Security misconfiguration is a widespread vulnerability, with 90% of applications tested for some form of misconfiguration and an average incidence rate of 4.51%. It moved up from #6 in the previous OWASP Top 10 edition, reflecting its increasing prevalence and impact.

## Description

An application is vulnerable to security misconfiguration if it has:
- **Improperly configured permissions** or missing security hardening across the application stack
- **Unnecessary features enabled** such as ports, services, pages, accounts, or privileges
- **Default accounts with unchanged passwords** or weak default configurations
- **Error messages that reveal sensitive technical details** to users and potential attackers
- **Outdated security settings** in application servers, frameworks, libraries, and databases
- **Insecure server configurations** that don't follow security best practices
- **Missing or improperly configured security headers** in HTTP responses

Security misconfiguration can occur at any level of an application stack, including network services, platform, web server, application server, database, frameworks, custom code, and pre-installed virtual machines, containers, or storage.

## How to Prevent

**Establish Systematic Configuration Management:**
- **Implementing a repeatable, automated hardening process** that can be deployed rapidly across environments
- **Creating minimal platforms** without unnecessary features, components, documentation, and samples
- **Regularly reviewing and updating configurations** as part of the patch management process
- **Implementing segmented application architecture** that provides effective separation between components

**Technical Controls:**
- **Sending secure client directives** through proper security headers configuration
- **Establishing an automated process** to verify the effectiveness of configurations and settings in all environments

**Ongoing Management:**
- **Regular configuration audits** to identify and remediate misconfigurations
- **Keeping systems updated** with latest security patches and configurations
- **Monitoring configuration drift** to ensure systems remain properly configured over time

Key prevention focuses on creating **consistent, secure, and minimal system configurations** across all environments, from development through production, with automated verification and maintenance processes.