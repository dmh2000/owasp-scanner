---
vulnerability_name: Insecure Design
filename: A04-2021-Insecure-Design.md
date_generated: July 31, 2025
owasp_category: A04:2021
---

# A04:2021 – Insecure Design

## Overview

A new category for 2021 focuses on risks related to design and architectural flaws, with a call for more use of threat modeling, secure design patterns, and reference architectures. This category emphasizes the importance of building security into the foundational design of applications.

## Description

Insecure design represents **"missing or ineffective control design"** and differs from implementation defects. Key points include:
- **A secure design can still have implementation vulnerabilities** that need to be addressed separately
- **An insecure design cannot be fixed by perfect implementation** - the flaws are architectural
- **Lack of business risk profiling** contributes to insecure design decisions

**Key Aspects of Secure Design:**
1. **Collect comprehensive business and technical requirements** that include security considerations
2. **Constantly evaluate threats** throughout the development lifecycle
3. **Integrate threat modeling** into development processes from the beginning
4. **Analyze assumptions and conditions** for expected and unexpected application flows
5. **Document potential security considerations** for all critical application components

The fundamental difference is that insecure design is about missing security controls in the design phase, while implementation vulnerabilities are coding errors in otherwise sound designs.

## How to Prevent

**Establish Secure Development Practices:**
- **Establish a secure development lifecycle** with AppSec professionals involved throughout
- **Create a library of secure design patterns** and reference architectures for development teams
- **Use threat modeling** for critical authentication, access control, business logic, and key flows
- **Integrate security controls into user stories** and acceptance criteria

**Implementation Strategies:**
- **Implement plausibility checks** across all application tiers (frontend, backend, database)
- **Write tests validating** critical flow resistance to threat models
- **Segregate application and network layers** based on exposure and protection needs
- **Limit resource consumption by user/service** to prevent resource exhaustion attacks

The guidance emphasizes that **secure design is a methodology**, not just a tool or add-on to software development. It requires ongoing evaluation and integration of security considerations into every phase of application design and development.