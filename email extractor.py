# ==========================================
# TASK AUTOMATION WITH PYTHON SCRIPTS
# Project: Email Extractor Automation
# ==========================================

# Import required modules
import re
import os

# ------------------------------------------
# Function to extract email addresses
# ------------------------------------------
def extract_emails(input_file, output_file):

    # Check whether the input file exists
    if not os.path.exists(input_file):
        print("\nError: Input file not found!")
        return

    try:
        # Open and read the input file
        with open(input_file, "r") as file:
            data = file.read()

        # Regular expression pattern for email addresses
        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

        # Find all email addresses
        emails = re.findall(email_pattern, data)

        # Remove duplicate email addresses
        unique_emails = list(set(emails))

        # Check if emails were found
        if len(unique_emails) == 0:
            print("\nNo email addresses found in the file.")
            return

        # Save extracted emails into output file
        with open(output_file, "w") as file:
            for email in unique_emails:
                file.write(email + "\n")

        # Display success message
        print("\n===================================")
        print(" EMAIL EXTRACTION COMPLETED ")
        print("===================================")
        print("Total Emails Found :", len(unique_emails))
        print("Saved To            :", output_file)
        print("===================================")

    except Exception as e:
        print("\nAn error occurred!")
        print("Error:", e)


# ------------------------------------------
# Main Program
# ------------------------------------------

print("===================================")
print(" EMAIL EXTRACTOR AUTOMATION TOOL ")
print("===================================")

# Get input file name from user
input_file = input("Enter input text file name: ")

# Get output file name from user
output_file = input("Enter output file name: ")

# Call function
extract_emails(input_file, output_file)