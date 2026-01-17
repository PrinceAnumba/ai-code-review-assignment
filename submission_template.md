# AI Code Review Assignment (Python)

## Candidate
- Name: Prince Nzubechukwu Anumba
- Approximate time spent: 120 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- Logic Error (Denominator Mismatch): The function divides the sum of filtered orders by the count of all orders. This mathematically deflates the average.
- ZeroDivisionError: If the input list orders is empty, len(orders) is 0, causing the program to crash.

### Edge cases & risks
- Missing Keys: If an order dictionary is missing the "status" or "amount" key, the function will raise a KeyError.


### Code quality / design issues
- Lack of Type Hinting: The function does not specify the expected input/output types.


## 2) Proposed Fixes / Improvements
### Summary of changes
- Added a check for empty input to prevent division by zero.
- Updated the logic so that the count (denominator) only includes the orders that were actually summed.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
1. An empty list [] just to make sure the code does not break when an empty list is passed as param
2. A list where 100% of orders are cancelled for further error handling.
3. A list with mixed statuses to verify the math $(\text{Sum of Active} \div \text{Count of Active})$.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- It claims the code "correctly excludes cancelled orders." While it excludes them from the sum, it fails to exclude them from the divisor, making the statement factually incorrect regarding the result.

### Rewritten explanation
- This function calculates the average value of non-cancelled orders. It filters out orders with a "cancelled" status, sums the remaining amounts, and divides by the count of valid orders. It includes a safety check to return 0 if no valid orders exist.

## 4) Final Judgment
- Decision: Reject
- Justification: The code produces mathematically incorrect results and contains a high-risk crash (ZeroDivisionError).
- Confidence & unknowns: High confidence.
 
---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Insufficient Validation: Simply checking if "@" is in the string is not enough. It incorrectly marks "@", "user@", and "@domain" as valid emails.
- Type Vulnerability: The code assumes every item in emails is a string. If the list contains a number or None, the program will crash with a TypeError because you cannot check if a string is "in" a non-string type.

### Edge cases & risks
- Multiple "@" Symbols: A string like "hello@@@" would be counted as a valid email.
- Missing Domain Extension: It counts "user@domain" as valid even though it lacks a top-level domain (like .com or .org).

### Code quality / design issues
- Low Precision: The function prioritizes brevity over accuracy, making it unreliable for data processing or user registration tasks.

## 2) Proposed Fixes / Improvements
### Summary of changes
- String Splitting: Replaced the in check with .split("@") to ensure exactly one local part and one domain part exist.
- Domain Validation: Added a check for a period (.) specifically within the domain portion.
- Type Guarding: Added isinstance(email, str) to handle mixed-data lists safely.
- Empty Check: Verified that neither the username nor the domain is an empty string.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

1. The "Just an @": Testing with ["@"] should return 0.
2. The "No-Dot Domain": Testing with ["user@domain"] should return 0.
3. Mixed Lists: Testing with ["a@b.com", 123, None] should return 1 without crashing.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Inaccurate Claim: It claims to count "valid" emails, but its definition of valid is mathematically incorrect (it counts almost anything with an @).

- False Security: It claims to "safely ignore invalid entries," but it actually fails to catch 90% of malformed email strings.

### Rewritten explanation
- This function identifies strings that follow a standard user@domain.tld format. It ensures each entry is a string, contains exactly one @ symbol, and possesses a domain with a correctly placed period.

## 4) Final Judgment
- Decision: Reject
- Justification: The original code is far too permissive. In a production environment, this would allow corrupt or junk data into the database. It also lacks basic type-checking, making it prone to crashing if the input data is not perfectly cleaned beforehand.
- Confidence & unknowns: High confidence. While "perfect" email validation is famously difficult, the original code fails even the most basic architectural requirements.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Logic Error (Denominator): It uses len(values) as the divisor but skips None in the sum. The average will be incorrectly low if any None values exist.
- Crash on Non-Numeric Strings: float(v) will raise a ValueError if a string like "N/A" is passed, despite the AI claiming it "safely handles mixed types."

### Edge cases & risks
- Empty list/Only None values: Leads to ZeroDivisionError.

### Code quality / design issues
- Lack of Input Validation: The function assumes values is an iterable. If None or an integer is passed as the values argument, the function will crash immediately on the len() or for loop.
- 

## 2) Proposed Fixes / Improvements
### Summary of changes
- Used a list comprehension to filter for valid, float-convertible numbers first.
- Calculated the average based on the length of the filtered list.
- Added try-except block to handle unconvertible types safely.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

1. The "All None" Case: Passing a list like [None, None]. This is critical to ensure the fix handles the transition from a non-empty list to an empty "valid" set without a ZeroDivisionError.
2. Mixed Type Robustness: Testing with a list like [10, "20.5", "invalid", None, 30]. This verifies that the function correctly converts numeric strings, ignores None, and gracefully skips non-numeric strings without crashing.
3. The Denominator Logic: Verifying that [10, None, 10] results in 10.0 ($20 \div 2$) rather than 6.66 ($20 \div 3$).

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- The claim that it "ensures an accurate average" is false due to the denominator bug. The claim that it "safely handles mixed types" is false because it does not catch ValueError.

### Rewritten explanation
- This function calculates the mean of numeric measurements. It filters out None values and non-numeric entries, then divides the total sum by the count of valid entries found.

## 4) Final Judgment
- Decision: Reject
- Justification: The function fails both in mathematical accuracy and in its promised "safety" features for mixed-type handling.
- Confidence & unknowns: High. The logic errors regarding the denominator and the lack of exception handling for float() conversion are objective flaws in Python.
