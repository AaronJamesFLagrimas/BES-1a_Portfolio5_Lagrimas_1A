# ============================================
#   SPY CODE NAME GENERATOR
#   Strings Demonstration
# ============================================

print("=" * 55)
print("        CLASSIFIED - SPY CODE NAME GENERATOR")
print("=" * 55)
print()
print("  Welcome, Agent. Your identity will now")
print("  be processed by the system.")
print()

# --- STRING inputs ---
full_name   = input("Enter your full name       : ")
codename    = input("Enter a cool codename      : ")
agency      = input("Enter your agency name     : ")
specialty   = input("Enter your specialty       : ")

# --- String Methods ---

# upper() and lower()
name_upper       = full_name.upper()
codename_lower   = codename.lower()
agency_upper     = agency.upper()

# len() - count characters
name_length      = len(full_name)
codename_length  = len(codename)

# strip() - remove extra spaces
full_name        = full_name.strip()
codename         = codename.strip()

# replace() - replace a word
classified_name  = full_name.replace(full_name, "CLASSIFIED")
agency_redacted  = agency.replace(agency, "[REDACTED]")

# split() - split name into parts
name_parts       = full_name.split()
first_name       = name_parts[0]
last_name        = name_parts[-1]

# slicing - get initials and first 3 letters
first_initial    = full_name[0]
codename_short   = codename[:3].upper()
last_3           = full_name[-3:].upper()

# concatenation - combine strings
agent_title      = "Agent " + codename.capitalize()
file_code        = first_initial + last_name[:3].upper() + "-" + codename_short

# count() - count vowels
vowels           = "aeiouAEIOU"
vowel_count      = 0
for letter in full_name:
    if letter in vowels:
        vowel_count = vowel_count + 1

# in - check if letter exists in name
has_a            = "a" in full_name.lower()
has_a_result     = "Yes" if has_a else "No"

# capitalize() and title()
specialty_title  = specialty.title()
agency_title     = agency.title()

# --- Display Results ---
print()
print("=" * 55)
print("           AGENT DOSSIER — TOP SECRET")
print("=" * 55)
print(f"  Real Name       : {classified_name}")
print(f"  First Name      : {first_name}")
print(f"  Last Name       : {last_name}")
print(f"  Agency          : {agency_redacted}")
print(f"  Specialty       : {specialty_title}")
print("-" * 55)
print("  STRING ANALYSIS")
print("-" * 55)
print(f"  Name (UPPER)    : {name_upper}")
print(f"  Codename (lower): {codename_lower}")
print(f"  Agency (UPPER)  : {agency_upper}")
print(f"  Name Length     : {name_length} characters")
print(f"  Codename Length : {codename_length} characters")
print(f"  First Initial   : {first_initial}")
print(f"  Codename Short  : {codename_short}")
print(f"  Last 3 Letters  : {last_3}")
print(f"  Vowels in Name  : {vowel_count}")
print(f"  Contains 'a'    : {has_a_result}")
print("-" * 55)
print("  GENERATED CREDENTIALS")
print("-" * 55)
print(f"  Agent Title     : {agent_title}")
print(f"  File Code       : {file_code}")
print("=" * 55)
print()

# --- Summary sentence ---
print("MISSION BRIEFING:")
print(f"  Agent {codename.capitalize()} from {agency_title} specializes in {specialty_title}.")
print(f"  File Code: {file_code}.")
print(f"  Real identity is {classified_name}.")
print(f"  Name has {name_length} characters and {vowel_count} vowels.")
print()
print("=" * 55)