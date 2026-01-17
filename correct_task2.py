#My proposed solution to task 2

def count_valid_emails(emails):
    count = 0
    
    for email in emails:
       
        if not isinstance(email, str) or "@" not in email or "." not in email:  # 1. Ensure it's a string and has the basic '@' and '.'
            continue
            
        parts = email.split("@")  # 2. Split into local part and domain part
        
        if len(parts) != 2:  # Check if there is exactly one '@' (results in exactly 2 parts)
            continue
            
        local_part, domain_part = parts
        
        # 3. Validation Logic:
        # - Local and domain parts cannot be empty
        # - Domain must contain a dot
        # - Domain cannot start or end with a dot
        if (local_part and 
            domain_part and 
            "." in domain_part and 
            not domain_part.startswith(".") and 
            not domain_part.endswith(".")):
            count += 1
            
    return count