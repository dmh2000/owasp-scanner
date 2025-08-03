# Building an OWASP Top 10 Vulnerability Library and Security Scanner Using Claude Code

This repository contains a project for building an OWASP Top 10 vulnerability library and a security scanner using Claude Code. The goal is to create a comprehensive library of OWASP Top 10 vulnerability documentation and a tool for scanning code for potential security vulnerabilities.

There are two steps to this project:

1. Create the OWASP Top Ten library. Only do this once or when OWASP updated their top ten list.
2. Use an LLM to review code for any of the OWASP top ten vulnerabilities.

## Creating the OWASP Top 10 Vulnerability Library

The OWASP Top 10 vulnerability library in directory owasp-top-ten contains markdown files for each of the OWASP Top 10 vulnerabilities. These files contain the following information:

- vulnerability_name: The name of the vulnerability
- filename: The name of the file
- date_generated: The date the file was generated
- owasp_category: The OWASP category number
- Overview: A brief overview of the vulnerability
- Description: A detailed description of the vulnerability
- How to Prevent: Guidance on how to prevent the vulnerability

This is accomplished in 3 steps:

1. Review the rough prompt I started with.
2. Use an LLM to enhance the prompt.
3. Execute the prompt

### Use Anthropic Claude to Enhance Prompt

- First a [rough prompt](prompts/prompt.md) was created by hand.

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

'>@prompts/prompt.md 'improve this prompt'

See file [prompts/owasp-top-ten-Claude.md](prompts/owasp-top-ten-Claude.md) for the prompt that Claude generated.

### Build the OWASP Top 10 Library

Tell Claude to execute the enhanced [prompts/owasp-top-ten-Claude.md](prompts/owasp-top-ten-Claude.md)

'> @prompts/wasp-to-ten.md execute the instructions in this prompt.'

Claude proceeds to use the built-in WebFetch tool to scrape the web pages and generate the files. First it reads the main OWASP Top Ten page, then it gets the links to the 10 individual pages and scrapes them to generate the 10 files.

See directory [owasp-top-ten](owasp-top-ten) for the generated files.

Since the OWASP list is updated periodically, you can regenerate the files by running the prompt again. It should work with any reasonably good LLM, doesn't have to Anthropic Claude.

At this point there is a local reference library of the OWASP top ten that can be used for reviewing code. One could ask why scrape the pages ahead of time instead of just having the agent and LLM download them when it is actually needed. Pre-fetching just the text greatly reduces the context that a full web page would add. Of course if the scraping and extracting left anything out it could be a problem.

## Use The OWASP Top 10 Library To Scan Code Vulnerabilities

In order to use the library, you just need to have an LLM that can read the files and understand the prompt asking it to review one or more code files. I use Claude and I tried it with gemini-2.5-pro and it also worked well.

Its time now to see if this works.

### The Review Prompt

I had Claude generate a system prompt to review code for vulnerabilities. Again I started with a rough prompt and had Claude enhance it.

```markdown
The purpose of this prompt is to create a library of OWASP Top 10 vulnerability documentation to be used for reviewing existing code to check for vulnerabilities.

Create a comprehensive prompt to accomplish the following. Do not generate any code, just create a step by step prompt for use by Claude. write the prompt to directory and file "prompts/owasp-top-ten-claude.md"

1. Create a top level directory named "owasp-top-ten". write all future files in this directory
2. scrape the web page https://owasp.org/www-project-top-ten/ and capture the list of the links to the explanations of the top 10 OWASP vulnerabilities. write the list to a markdown file named "owasp-top-ten.md"
3. For each of the 10 vulnerabilities, do the following:

- scrape the web page of the details of the vulnerability from the list
- capture the text of the overview, descriptions, and how to prevent sections
- for each vulnerability, write the text to a markdown file consisting of the item number and the name of the vulnerability (example "A01-2021-Broken-Access-Control"). Replace spaces with dashes in the file name.
- for each file written, add a metadata header with the vulnerability name, filename and date.
```

Then I asked Claude to enhance the prompt: [prompts/security-vulnerability-scanner.md](prompts/security-vulnerability-scanner.md)

### Generate A Simple Web Page

I gave this prompt to Claude to generate a web application:

[prompts/create-web-app.md](prompts/create-web-app.md)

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

'>@prompts/create-web-app.md execute the instructions in this prompt.'

Claude generated [examples/simple-html/index.html](examples/simple-html/index.html).

#### Scan The HTML Code

'@prompts/security-vulnerability-scanner.md @examples/simple-html/index.html review the code in index.html
write the results to examples/simple-html/results.md'

See [simple-html/results.md](examples/simple-html/results.md).

It found a bunch of possible vulnerabilities in the simple web page. I had it add the input field to the prompt so I would at least get an injection vulnerability. It found a lot more than that.

As any LLM query will do, it may generate a different review each time you run this.

### Review A Python Program

Although OWASP focuses mostly on web applications and servers, it is possible to have vulnerabilities in other types of code. OWASP recently added the A08-2021-Software-and-Data-Integrity-Failures category which is applicable to any software. Here is a prompt to generate a python program with vulnerabilities in this category.

```markdown
- Generate a python program that has vulnerabilities as described in file
  owasp-top-ten/A08-2021-Software-and-Data-Integrity-Failures.md.
- Write the file to examples/integrity-failure/main.py .
- Use your imagination to includes as many of these vulnerabilities as possible.
```

This time I didn't have Claude enhance the prompt. I just executed it.

'>@prompts/review-python.md execute the instructions in this prompt.'

It created examples/integrity-failure/main.py.

#### Scan The Python Code

'@prompts/security-vulnerability-scanner.md @examples/integrity-failure/main.py review the code in main.py. '

Again it had a lot to say about the code.

## Conclusion

I make it a habit to review code using an LLM. Normally I just ask it to review it with a general description of what I want. In this case, providing additional definition of specific vulnerabilities to look for helped it focus on the problems. I think this or something like it could be a useful tool for security reviews.
