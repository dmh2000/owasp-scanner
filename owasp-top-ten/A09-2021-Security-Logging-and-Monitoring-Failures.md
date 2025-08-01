---
vulnerability_name: Security Logging and Monitoring Failures
filename: A09-2021-Security-Logging-and-Monitoring-Failures.md
date_generated: July 31, 2025
owasp_category: A09:2021
---

# A09:2021 – Security Logging and Monitoring Failures

## Overview

Security logging and monitoring emerged from community survey feedback, highlighting the critical importance of detecting and responding to security breaches. While challenging to test for directly, this category is crucial for "accountability, visibility, incident alerting, and forensics."

## Description

This vulnerability occurs when organizations fail to properly log, detect, and respond to security events. Key indicators include:
- **Missing logs for critical events** like logins, failed logins, and high-value transactions
- **Inadequate or unclear warning/error messages** that don't provide sufficient context for security analysis
- **Lack of monitoring for suspicious activities** or unusual patterns that could indicate attacks
- **Logs stored only locally** without centralized collection or backup capabilities
- **No effective alerting or response processes** when security events are detected
- **Inability to detect or respond to active attacks** in real-time or near real-time

**Consequences:**
- Delayed breach detection allowing attackers extended access
- Insufficient forensic evidence for incident analysis
- Inability to demonstrate compliance with regulatory requirements
- Lack of visibility into attack patterns and trends

## How to Prevent

**Essential Logging Controls:**
- **Log all login, access control, and validation failures** with sufficient context to identify security events
- **Generate logs in easily consumable formats** that can be processed by log management solutions
- **Encode log data** to prevent log injection attacks and ensure data integrity
- **Create audit trails with integrity controls** for high-value transactions and sensitive operations

**Monitoring and Response:**
- **Establish effective monitoring and alerting** thresholds that can detect suspicious activities without overwhelming analysts
- **Develop an incident response and recovery plan** with clear procedures and responsible parties
- **Implement real-time monitoring** for critical security events and attack patterns
- **Centralize log collection** to enable comprehensive security analysis

**Technical Implementation:**
- **Use appropriate log levels** to capture security-relevant events without excessive noise
- **Implement log retention policies** balancing storage costs with forensic requirements
- **Protect log integrity** through proper access controls and tamper detection
- **Ensure logs are available** during and after security incidents

The guidance recommends using both **commercial and open-source tools** like OWASP ModSecurity Core Rule Set and ELK stack for enhanced logging and monitoring capabilities that support comprehensive security visibility.