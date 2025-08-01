# OWASP Top 10 Vulnerability Documentation Generation

This prompt will guide you through creating a comprehensive library of OWASP Top 10 vulnerability documentation for use in code review and security assessment activities.

## Overview

You will create structured documentation for each of the OWASP Top 10 vulnerabilities by scraping content from the official OWASP website. This documentation will serve as a reference library for identifying and preventing security vulnerabilities during code reviews.

## Step-by-Step Instructions

### Step 1: Create Project Structure
1. Create a top level directory named `owasp-top-ten`
2. All subsequent files should be written to this directory

### Step 2: Generate Master Vulnerability List
1. Use the WebFetch tool to scrape the main OWASP Top 10 page: https://owasp.org/www-project-top-ten/
2. Extract the list of all 10 vulnerabilities and their corresponding detail page links
3. Create a markdown file named `owasp-top-ten.md` containing:
   - A title header
   - The complete list of vulnerabilities with their numbers (A01, A02, etc.)
   - Links to each vulnerability's detail page
   - Date of generation

### Step 3: Generate Individual Vulnerability Documentation
For each of the 10 vulnerabilities identified in Step 2:

1. **Scrape Vulnerability Details**:
   - Use WebFetch to access the individual vulnerability page from the links collected in Step 2
   - Extract the following sections:
     - Overview/Introduction
     - Description/Details
     - How to Prevent/Prevention techniques

2. **Create Individual Files**:
   - Generate a markdown file for each vulnerability
   - Use naming format: `[Item-Number]-[Vulnerability-Name].md`
   - Replace spaces with dashes in filenames
   - Example: `A01-2021-Broken-Access-Control.md`

3. **File Structure for Each Vulnerability**:
   ```markdown
   ---
   vulnerability_name: [Full vulnerability name]
   filename: [Generated filename]
   date_generated: [Current date]
   owasp_category: [Category number, e.g., A01-2021]
   ---
   
   # [Vulnerability Name]
   
   ## Overview
   [Extracted overview content]
   
   ## Description
   [Extracted description content]
   
   ## How to Prevent
   [Extracted prevention guidance]
   ```

### Step 4: Quality Assurance
1. Verify all 10 vulnerability files have been created
2. Ensure each file contains the required metadata header
3. Confirm that all sections (Overview, Description, Prevention) are populated
4. Check that file naming conventions are consistent

## Expected Output
- 1 master list file: `owasp-top-ten.md`
- 10 individual vulnerability files with standardized naming
- All files containing structured metadata and content sections
- Content focused on defensive security practices and vulnerability identification

## Usage Notes
- This documentation is intended for security professionals conducting code reviews
- Focus on extracting actionable prevention guidance
- Maintain the educational and defensive nature of OWASP materials
- All generated content should support vulnerability identification and mitigation efforts