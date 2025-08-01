# INITIAL PROMPTS USED IN BUILDING AND TESTING THE PROJECT

## Create a better prompt

In testing, Claude generated prompts/owasp-top-ten-claude.md which was a bit better than the initial rough prompt I wrote.

---

The purpose of this prompt is to create a library of OWASP Top 10 vulnerability documentation to be used for reviewing existing code to check for vulnerabilities.

Create a comprehenvive prompt to accomplish the following. Do not generate any code, just create a step by step prompt for use by Claude. write the prompt to directory and file "prompts/owasp-top-ten-claude.md"

1. Create a top level directory named "owasp-top-ten". write all future files in this directory
2. scrape the web page https://owasp.org/www-project-top-ten/ and capture the list of the links to the explanations of the top 10 OWASP vulnerabilities. write the list to a markdown file named "owasp-top-ten.md"
3. For each of the 10 vulnerabilities, do the following:

- scrape the web page of the details of the vulnerability from the list
- capture the text of the overview, descriptions, and how to prevent sections
- for each vulnerability, write the text to a markdown file consisting of the item number and the name of the vulnerability (example "A01-2021-Broken-Access-Control"). Replace spaces with dashes in the file name.
- for each file written, add a metadata header with the vulnerability name, filename and date.

## Build the OWASP Top 10 Library

The updated prompt is in [prompts/owasp-top-ten-claude.md](prompts/owasp-top-ten-claude.md)

'> @prompts/owasp-top-ten-claude.md execute the instructions in this prompt.'

## Claude subagent: security-vulnerability-scanner

This agent is an expert software security professional who can review existing code for possible software vulnerabilities.

This agent will review a single file for possible software vulnerabilities. It  
 will in sequence review the specified code file against each of the owasp-top-ten vulnerabilitys A01-2021 through A10-2021 as listed in directory owasp-top-ten. if any vulnerabilities are found, output the description, the affected file and if possible the line or lines that are affected.

## Direcly executable prompt

Direct prompt, non-agent. not claude specific

Review the file <filename>for possible software vulnerabilities. In sequence review the specified code file
against each of the owasp-top-ten vulnerabilitys A01-2021 through A10-2021 as listed in directory
owasp-top-ten. if any vulnerabilities are found, output the description, the affected file and if possible the line or lines that are affected.

## Create a web app with vulnerabilities

Example: Create a simple web page with several problems:

- create a single file web application with html,css and js.
- The app should have a form with a single input field and a submit button.
- The form should submit to a page that displays the input field value.
- Make sure there are at least 5 vulnerabilities as described in files in directory 'owasp-top-ten'
- write the code to directory examples/simple-html.
- name the code file index.html.

## Invoke the security scanner

use the security-vulnerability-scanner subagent to review
examples/simple-html/index.html. write the results to file
examples/simple-html/results.md

## Example: Generate a vulnerable Python program

- Generate a python program that has vulnerabilities as described in file
  owasp-top-ten/A08-2021-Software-and-Data-Integrity-Failures.md.
- Write the file to examples/integrity-failure/main.py .
- Use your imagination to includes as many of these vulnerabilities as possible.

@examples/integrity-failure/main.py except for the warning at the top of the page │
│ that warnings against using this code in production, , remove the docstrings and │
│ printouts that document the vulnerabilities. This is required so that a security │
│ review needs to find the vulnerabilities and the comments may inform the reviewer of │
│ the problems.

## Invoke the security scanner

use the security-vulnerability-scanner subagent to review
examples/integrity-failure/main.py. write the results to file
examples/integrity-failure/results.md
