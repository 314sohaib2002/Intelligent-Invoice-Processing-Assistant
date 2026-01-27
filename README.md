# Intelligent-Invoice-Processing-Assistant
The goal of this project is to build an intelligent assistant to help professionals process invoices efficiently. Your task is to create a multi-step system that can extract and analyze data from invoices in PDF format and use the extracted data to query additional details from an external database.


Core Functionalities:

Extract Information from PDF
Identify and retrieve specific information (e.g., Invoice Number, Account Number, Customer Name, etc.) from a set of PDF invoices.
Query Additional Details from Excel
Use the extracted data (e.g., Invoice Number, Account Number) to query the provided Excel file and retrieve additional information such as payment status, due dates, or shipping details. Utilize an intelligent approach to formulate queries and retrieve the required data.
Generate Final Output:
Combine the extracted, and queried information into a well-structured output that provides complete details for each invoice.
Task Description:

You are tasked with building a Python-based intelligent assistant that integrates multiple steps to accomplish the following tasks:

PDF Parsing:
Extract relevant details from a set of PDF files. Identify key entities such as Invoice Number, Customer Name, and Total Amount.
Querying the Excel File:
Use the extracted Invoice Number or Account Number to query the provided Excel file and retrieve additional information such as:
Payment Status
Shipping Method
Salesperson Details
Employ a language model or intelligent agent to assist in formulating queries and retrieving data from the Excel file.
Generate Final Output:
Combine the extracted, and queried information into a well-structured output that provides complete details for each invoice.
Guidelines:

You will be provided with:

10 Invoice PDFs containing details like Invoice Number, Customer Name, Total Amount, etc.
An Excel File with comprehensive details for all invoices, including payment status, product info, shipping methods, and more.
A List of Questions requiring data extraction, querying, and analysis.
Here is the list of questions

"How many people purchased the same product(s) as the customer in this Invoice?"
 "What is the total revenue generated from the region this customer belongs to?"
 "What is the average discount provided for the products purchased by the customer in this Invoice?"
 "Find the salesperson with the highest revenue in the region of the customer in this Invoice."
 "What is the most commonly purchased product in the same region as the customer in this Invoice?"
 "Calculate the total tax collected from all invoices in the same region as the customer in this Invoice."
 "What is the average spending per customer in the region this customer belongs to?"
 "How many invoices are overdue in the same region as the customer in this Invoice?"
 "What is the total shipping cost for the products purchased by this customer in the Invoice?"
 "What is the percentage of invoices marked as 'Paid' in the region this customer belongs to?"
 "Which payment method is most commonly used in the same region as the customer in this Invoice?"
 "What is the average quantity purchased for the products listed in this Invoice?"
 "Find the customer with the highest spending in the same region as the customer in this Invoice."
 "What is the sum of all pending payments for the same region as the customer in this Invoice?"
 "What is the earliest due date for invoices in the region this customer belongs to?"
 "Find the invoice with the highest total amount in the same region as the customer in this Invoice."
 "What is the average tax percentage for the products purchased by the customer in this Invoice?"
 "How many customers have purchased the same quantity of the product(s) as listed in this Invoice?"
 "What is the total shipping cost for invoices marked as 'Overdue' in the region this customer belongs to?"
 "Calculate the total amount spent on products purchased by this customer in the Invoice across all invoices."
 

Task to be done:

For each PDF answer each question.
Automate the process of extracting data from PDFs.
Query the Excel file using extracted data to answer the questions.
Use Python code to automate this process.
Example

 

Input

PDF File Example:





Excel File:

A file containing detailed information for all invoices.

 

Question:

Query: How many people purchased the same product(s) as the customer in this invoice?
 

Output Required:

Prompt Used:

Create a clear and detailed prompt for the AI to follow the calculation steps and make consistent decisions.

Output for Each PDF Document and Question:

For each PDF of invoice answer all the questions and create a excel file containing and the outputs in this format

 

Invoice Pdf

Question

Output

Invoive_1.pdf

How many people purchased the same product(s) as the customer in this Invoice?

Output_1.1

Invoive_2.pdf

How many people purchased the same product(s) as the customer in this Invoice?

Output_1.2

 

Invoive_3.pdf

How many people purchased the same product(s) as the customer in this Invoice?

Output_1.3

 

.

.

.

.

.

.

Invoive_1.pdf

What is the total revenue generated from the region this customer belongs to?

Output_2.1

Invoive_2.pdf

What is the total revenue generated from the region this customer belongs to?

Output_2.2

 

Invoive_3.pdf

What is the total revenue generated from the region this customer belongs to?

Output_2.3

 

.

.

.

.

.

.

.

.

.




Python code used:

Well commented and formatted python code used for automating the process.


Evalution
The submissions will be evaluated based on the approach used, code, etc.


Participation
Team Event

Timeline
November 7, 2025
January 31, 2026

Eligibility
All are welcome

Rules
Use Python programming language and required libraries to process PDF and Excel files.
Extract data accurately from PDFs and query Excel files intelligently to address user queries.
Ensure all code is generic, without hard coding specific data, to handle multiple invoices dynamically.
Document the workflow and script thoroughly.
Output must be structured, clear, and easy to interpret.
Please use Python installed in your Genpact provided Laptop/Desktop to solve the challenge.
In case Python is not installed in your system, please raise a HelpMate ticket to get them installed as per Genpact's compliance guidelines.
Opensource software’s like Python and Jupyter Notebook can be leveraged to take part and create solutions.
Please use your Genpact provided Laptop/Desktop to upload the solution.
The Data is classified as Genpact Internal and should not be circulated outside Genpact.
Solutions would be hosted in the application as part of crowd sourcing.