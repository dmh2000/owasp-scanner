# Enhancing Automated Security Auditing with Context-Aware Large Language Models: A Case Study on the OWASP Top 10

## Abstract

The proliferation of large language models (LLMs) presents a new paradigm for automated software security analysis. However, the efficacy of general-purpose LLMs in specialized domains such as cybersecurity can be limited by a lack of specific contextual knowledge. This paper presents a novel, two-phase methodology for enhancing the vulnerability detection capabilities of LLMs by first programmatically constructing a domain-specific knowledge base. We detail a process wherein an LLM is prompted to create a structured, local library of the OWASP Top 10 vulnerabilities by scraping and parsing official documentation. Subsequently, a second, specialized LLM agent is guided by this curated knowledge base to perform security audits on code. We evaluate this methodology through two case studies: a single-page web application and a Python script, both intentionally designed with multiple vulnerabilities. The results demonstrate that providing an LLM with a focused, high-fidelity context library significantly improves its ability to identify, categorize, and provide remediation advice for a wide range of security flaws, suggesting a promising direction for more effective, AI-driven security auditing tools.

---

## 1. Introduction

The practice of manual code review for security vulnerabilities is an essential but often resource-intensive component of the software development lifecycle. With the increasing complexity and scale of modern software projects, automated tools have become indispensable for identifying potential security flaws. The recent advent of powerful Large Language Models (LLMs) offers a new frontier in automated code analysis, promising a more nuanced understanding of code logic compared to traditional static analysis tools.

However, the performance of general-purpose LLMs can be inconsistent when applied to highly specialized tasks. An LLM may possess a vast corpus of general programming knowledge but lack the deep, structured understanding of specific vulnerability patterns, such as those enumerated in the OWASP Top 10, a widely recognized standard for critical web application security risks.

This research explores a methodology to mitigate this limitation by augmenting an LLM with a targeted, domain-specific knowledge base prior to performing a security audit. Our central hypothesis is that an LLM's effectiveness as a security scanner is significantly enhanced when it is explicitly provided with a structured, high-quality corpus of information relevant to the specific vulnerabilities it is tasked to find. This paper details the construction of such a system and evaluates its performance on intentionally vulnerable code artifacts.

---

## 2. Methodology

The core of our approach is a two-phase process. The first phase involves the automated construction of a knowledge base, and the second phase utilizes this base to conduct a vulnerability analysis. This separation allows for the creation of a reusable, high-fidelity reference library that can be periodically updated and used to inform any capable LLM.

### 2.1. Phase 1: Knowledge-Base Construction

The objective of this phase was to create a local, structured, and machine-readable library of the OWASP Top 10 vulnerabilities. To achieve this, a Large Language Model was employed as an autonomous agent to perform web scraping and data structuring tasks. The agent was guided by a detailed set of instructions, hereafter referred to as the "generation prompt" (`prompts/owasp-top-ten-claude.md`).

The generation prompt instructed the LLM to:
1.  Programmatically access the official OWASP Top 10 project website.
2.  Parse the main page to identify and extract the hyperlinks corresponding to each of the ten vulnerability categories.
3.  For each hyperlink, access the respective sub-page and extract the textual content from the "Overview," "Description," and "How to Prevent" sections.
4.  Synthesize the extracted information into individual Markdown files, one for each vulnerability (e.g., `A01-2021-Broken-Access-Control.md`).
5.  Prepend each file with a structured metadata header containing the vulnerability name, filename, generation date, and OWASP category identifier.

This automated process resulted in a directory (`owasp-top-ten/`) containing ten well-structured documents. This approach ensures that the knowledge base is derived directly from the authoritative source and is formatted for efficient parsing in the subsequent analysis phase.

### 2.2. Phase 2: Vulnerability Analysis Framework

With the knowledge base established, the second phase involved defining an LLM-based "security scanner" agent. The behavior of this agent was defined by a separate system prompt (`prompts/security-vulnerability-scanner.md`), which established its persona as a senior security analyst.

The scanner prompt directs the agent to:
1.  Accept a target code file for analysis.
2.  Systematically review the target file against each of the ten vulnerabilities defined in the local `owasp-top-ten/` knowledge base.
3.  For each identified vulnerability, produce a structured report detailing its description, location within the file (including line numbers), an assessment of its severity, and specific recommendations for remediation.
4.  Conclude with a summary of all findings.

By explicitly directing the agent to use the pre-compiled library as its primary reference, we anchor its analysis in a controlled and relevant context, rather than relying solely on its generalized pre-trained knowledge.

---

## 3. Experimental Setup

To evaluate the efficacy of our context-aware scanning methodology, we generated two distinct code artifacts, each designed to contain multiple vulnerabilities spanning the OWASP Top 10 categories. The LLM itself was prompted to create these artifacts.

### 3.1. Case Study 1: Web Application

A prompt (`prompts/create-web-app.md`) was used to generate a single-file HTML application containing HTML, CSS, and JavaScript. The prompt explicitly requested the inclusion of at least five distinct OWASP vulnerabilities. The resulting file, `examples/simple-html/index.html`, implements a user registration form and a mock admin panel, with all logic handled client-side, creating a rich target for analysis.

### 3.2. Case Study 2: Python Application

A second prompt (`prompts/review-python.md`) was used to generate a Python script (`examples/integrity-failure/main.py`) specifically containing vulnerabilities related to the A08:2021-Software and Data Integrity Failures category. The script simulates various application functions, such as user profile loading, dependency installation, and configuration management, with intentionally insecure practices.

The security scanner agent was then executed on both `index.html` and `main.py`, and the generated analysis reports (`results.md`) were collected for evaluation.

---

## 4. Results and Discussion

The context-aware LLM security scanner demonstrated a high degree of success in identifying the intentionally introduced vulnerabilities in both case studies.

In the analysis of the HTML web application (`examples/simple-html/results.md`), the scanner correctly identified 15 distinct vulnerabilities across 8 of the 10 OWASP categories. These included critical flaws such as Cross-Site Scripting (XSS) from improper handling of `innerHTML` (A03: Injection), client-side enforcement of access controls (A01: Broken Access Control), and the use of insecure base64 encoding for passwords (A02: Cryptographic Failures). The scanner was able to pinpoint specific lines of code and provide actionable remediation advice for each finding.

In the analysis of the Python script (`examples/integrity-failure/results.md`), the scanner identified 17 vulnerabilities. It correctly flagged the use of `pickle` for deserialization as a major security risk (A08: Software and Data Integrity Failures), identified hardcoded secrets (A02: Cryptographic Failures), and noted the potential for command injection via the `subprocess` module (A03: Injection).

These results strongly suggest that the initial knowledge-base construction phase was effective. By consulting the local library, the LLM was able to move beyond generic advice and perform a structured audit, systematically checking for specific anti-patterns detailed in the OWASP documentation. The detailed and contextually relevant nature of the output, such as referencing specific OWASP categories and providing tailored prevention advice, stands in contrast to the more generalized feedback often received from non-context-aware LLM code reviews.

---

## 5. Conclusion and Future Work

This research demonstrates a viable and effective methodology for enhancing the security auditing capabilities of Large Language Models by providing them with a curated, domain-specific knowledge base. The two-phase approach of first building a reference library and then using it to guide a specialized scanner agent proved highly successful in identifying a broad range of vulnerabilities in our case studies. The results underscore the importance of context in achieving high-fidelity output from LLMs in specialized domains.

Future work could expand upon this foundation in several ways. The knowledge base could be broadened to include other security standards, such as the CWE Top 25 or the CIS Benchmarks. The scanner agent could be enhanced to perform automated patching of identified vulnerabilities, moving from a diagnostic to a prescriptive tool. Finally, a more rigorous quantitative analysis, comparing the performance of this context-aware approach against both general-purpose LLMs and traditional static analysis security testing (SAST) tools, would be a valuable next step in validating its effectiveness.
