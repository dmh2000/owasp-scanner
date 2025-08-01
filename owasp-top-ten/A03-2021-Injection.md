---
vulnerability_name: Injection
filename: A03-2021-Injection.md
date_generated: July 31, 2025
owasp_category: A03:2021
---

# A03:2021 – Injection

## Overview

Injection vulnerabilities remain a significant security risk, with 94% of the applications tested for some form of injection and a maximum incidence rate of 19%. Despite dropping from the #1 position, injection attacks continue to be a critical threat to application security.

## Description

An application is vulnerable to injection when:
- **User-supplied data is not validated, filtered, or sanitized** by the application
- **Dynamic queries or non-parameterized calls** without context-aware escaping are used directly in the interpreter
- **Hostile data is used** in database searches or directly concatenated into queries

Common injection types include:
- **SQL injection**: Malicious SQL code inserted into application queries
- **NoSQL injection**: Similar attacks targeting NoSQL databases
- **OS command injection**: Executing arbitrary operating system commands
- **Object Relational Mapping (ORM) injection**: Exploiting ORM frameworks
- **LDAP injection**: Manipulating LDAP directory service queries
- **Expression Language (EL) injection**: Exploiting expression language interpreters

## How to Prevent

Prevention strategies include:

**Primary Defense:**
1. **Use a safe API** that avoids direct interpreter interaction or provides a parameterized interface
2. **Implement positive server-side input validation** with appropriate validation patterns
3. **Escape special characters** using the specific escape syntax for that interpreter

**Key recommendations:**
- **Use parameterized interfaces**: Implement prepared statements and parameterized queries
- **Migrate to Object Relational Mapping Tools** (ORMs) that provide built-in protection
- **Conduct source code reviews**: Regularly review code for injection vulnerabilities
- **Integrate automated security testing tools** in development pipelines for continuous testing

The document emphasizes keeping **"data separate from commands and queries"** as the primary prevention approach. This fundamental principle ensures that user input cannot be interpreted as executable code by the underlying systems.