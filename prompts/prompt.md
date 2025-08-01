The purpose of this prompt is to create a library of OWASP Top 10 vulnerability documentation to be used for reviewing existing code to check for vulnerabilities.

Create a comprehenvive prompt to accomplish the following. Do not generate any code, just create a step by step prompt for use by Claude. write the prompt to directory and file "prompts/owasp-top-ten-claude.md"

1. Create a top level directory named "owasp-top-ten". write all future files in this directory
2. scrape the web page https://owasp.org/www-project-top-ten/ and capture the list of the links to the explanations of the top 10 OWASP vulnerabilities. write the list to a markdown file named "owasp-top-ten.md"
3. For each of the 10 vulnerabilities, do the following:

- scrape the web page of the details of the vulnerability from the list
- capture the text of the overview, descriptions, and how to prevent sections
- for each vulnerability, write the text to a markdown file consisting of the item number and the name of the vulnerability (example "A01-2021-Broken-Access-Control"). Replace spaces with dashes in the file name.
- for each file written, add a metadata header with the vulnerability name, filename and date.
