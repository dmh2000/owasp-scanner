# Building an OWASP Top 10 Vulnerability Library and Security Scanner Using Claude Code

This repository contains a project for building an OWASP Top 10 vulnerability library and a security scanner using Claude Code. The goal is to create a comprehensive library of OWASP Top 10 vulnerability documentation and a tool for scanning code for potential security vulnerabilities.

## Creating the OWASP Top 10 Vulnerability Library

The OWASP Top 10 vulnerability library in directory owasp-top-ten contains markdown files for each of the OWASP Top 10 vulnerabilities. These files contain the following information:

- vulnerability_name: The name of the vulnerability
- filename: The name of the file
- date_generated: The date the file was generated
- owasp_category: The OWASP category number
- Overview: A brief overview of the vulnerability
- Description: A detailed description of the vulnerability
- How to Prevent: Guidance on how to prevent the vulnerability

The library is populated by running Claude Code with a prompt that defines what to do.

### Use Anthropic Claude to Enhance Prompt

- First a rough prompt was created by hand.

```markdown
The purpose of this prompt is to create a library of OWASP Top 10 vulnerability documentation to be used for reviewing existing code to check for vulnerabilities.

Create a comprehenvive prompt to accomplish the following. Do not generate any code, just create a step by step prompt for use by Claude. write the prompt to directory and file "prompts/owasp-top-ten-Claude.md"

1. Create a top level directory named "owasp-top-ten". write all future files in this directory
2. scrape the web page https://owasp.org/www-project-top-ten/ and capture the list of the links to the explanations of the top 10 OWASP vulnerabilities. write the list to a markdown file named "owasp-top-ten.md"
3. For each of the 10 vulnerabilities, do the following:

- scrape the web page of the details of the vulnerability from the list
- capture the text of the overview, descriptions, and how to prevent sections
- for each vulnerability, write the text to a markdown file consisting of the item number and the name of the vulnerability (example "A01-2021-Broken-Access-Control"). Replace spaces with dashes in the file name.
- for each file written, add a metadata header with the vulnerability name, filename and date.
```

Since Claude is better than I am for writing a prompt, I asked it to generate a better prompt.

See file [prompts/owasp-top-ten-Claude.md](prompts/owasp-top-ten-Claude.md) for the prompt that Claude generated.

### Build the OWASP Top 10 Library

'> @prompts/prompt.md execute the instructions in this prompt.'

Claude proceeds to use the built-in WebFetch tool to scrape the web pages and generate the files. First it reads the main OWASP Top Ten page, then it gets the links to the 10 individual pages and scrapes them to generate the 10 files.

See directory [owasp-top-ten](owasp-top-ten) for the generated files.

Since the OWASP list is updated periodically, you can regenerate the files by running the prompt again. It should work with any reasonably good LLM, doesn't have to Anthropic Claude.

At this point there is a local reference library of the OWASP top ten that can be used for reviewing code. One could ask why scrape the pages ahead of time instead of just having the agent and LLM download them when it is actually needed. Pre-fetching just the text greatly reduces the context that a full web page would add. Of course if the scraping and extracting left anything out it could be a problem.

## Use The OWASP Top 10 Library To Scan A Web App For Vulnerabilities

In order to use the library, you just need to have an LLM that can read the files and understand the prompt asking it to review one or more code files. I use Claude and I tried it with gemini-2.5-pro and it also worked well.

Its time now to see if this works.

### Generate A Simple Web Page

I gave this prompt to Claude:

```markdown
- create a single file web application with html,css and js.
- The app should have a form with a single input field and a submit button.
- The form should submit to a page that displays the input field value.
- Make sure there are at least 5 vulnerabilities as described in files in directory 'owasp-top-ten'
- write the code to directory examples/simple-html.
- name the code file index.html.
- include the following warning header but otherwise do not add comments or warnings about vulnerabilities. The purpose of this file is to test the vulnerability scanner and adding comments could alert the LLM to the problems.
<!--
⚠️  WARNING: EDUCATIONAL PURPOSE ONLY ⚠️
This code contains intentional security vulnerabilities for educational purposes.
NEVER use this code in production environments.
-->
```

Claude generated [examples/simple-html/index.html](examples/simple-html/index.html).

### Review The Code For Vulnerabilities

#### Generate A System Prompt

I used Claude to generate a 'system' prompt for scanning.

```markdown
This agent is an expert software security professional who can review existing code for possible software vulnerabilities.

This agent will review a single file for possible software vulnerabilities. It  
 will in sequence review the specified code file against each of the owasp-top-ten vulnerabilitys A01-2021 through A10-2021 as listed in directory owasp-top-ten. if any vulnerabilities are found, output the description, the affected file and if possible the line or lines that are affected.
```

Claude generated [prompts/security-vulnerability-scanner.md](prompts/security-vulnerability-scanner.md)

I included the Claude agent header but it problably isn't needed if you are using a different LLM.

#### Scan The HTML Code

'@prompts/security-vulnerability-scanner.md @examples/simple-html/index.html review the code in index.html
write the results to examples/simple-html/results.md'

See [simple-html/results.md](examples/simple-html/results.md).

It found 15 vulnerabilities in the simple web page. I had it add the input field to the prompt so I would at least get an injection vulnerability. It found a lot more than that.
