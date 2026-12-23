import re

def check_scammer(user_input):
    risk_score = 0
    reasons = []
    text_lower = user_input.lower()

    # 1. Check for scam trigger words
    scam_words = [
        "urgent", "winner", "prize", "lottery", "bank", "account", 
        "verify", "suspended", "otp", "kyc", "click here", "claim", 
        "blocked", "refund", "upi", "paytm", "gpay", "reward", "free"
    ]
    for word in scam_words:
        if word in text_lower:
            risk_score += 2
            reasons.append(f"Suspicious word found: '{word}'")

    # 2. Check for suspicious links
    urls = re.findall(r'https?://[^\s]+', user_input)
    if urls:
        risk_score += 2
        reasons.append("Contains a web link")
        for url in urls:
            if any(short in url for short in ["bit.ly", "tinyurl", "t.co", "goo.gl", "rb.gy"]):
                risk_score += 3
                reasons.append("Uses a shortened link to hide the real website")
            if url.startswith("http://"):
                risk_score += 2
                reasons.append("Uses an unsecure link (http)")

    # 3. Check for fake/dummy phone number patterns (like 9999999999 or 1234567890)
    digits = re.sub(r'\D', '', user_input) # Extracts only numbers
    if len(digits) >= 10:
        if len(set(digits[-10:])) <= 2: # Checks if all digits are almost identical
            risk_score += 4
            reasons.append("Number repeats the same digit (fake pattern)")
        if "12345" in digits or "00000" in digits:
            risk_score += 3
            reasons.append("Sequential or dummy numbers detected")

    # 4. Check for urgent punctuation
    if user_input.count("!") >= 2:
        risk_score += 1
        reasons.append("Uses excessive exclamation marks")

    # --- Print Results ---
    print("\n" + "=" * 40)
    if risk_score >= 4:
        print("🚨 VERDICT: HIGH RISK (Likely a Scammer!)")
    elif risk_score >= 2:
        print("⚠️ VERDICT: SUSPICIOUS (Be careful!)")
    else:
        print("✅ VERDICT: LOOKS SAFE")
    
    print(f"Risk Score: {risk_score}")
    
    if reasons:
        print("\nWhy it was flagged:")
        for r in reasons:
            print(f" - {r}")
    print("=" * 40 + "\n")

# --- Main Program Loop ---
print("🕵️ Scammer Scanner Ready! (Type 'exit' to quit)\n")

while True:
    # Asks the user for input
    data = input("Paste a message, link, or phone number to scan: ")
    
    if data.lower() == 'exit':
        print("Goodbye!")
        break
        
    if data.strip() == "":
        print("Please enter something first.\n")
        continue
        
    check_scammer(data)
