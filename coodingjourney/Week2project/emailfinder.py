# Script to find 90 % of email adress used across the world
import re
from pathlib import Path

file_path = input("Enter File Path : ").strip()
p = Path(file_path)

if not p.exists():
    print(f"\nSorry! {p.name} doesn't exist!")

else:
    file_read_sucess = False
    email_count = 1
    file_values = set()
    email_pattern = re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}")

    try:
        with open(p , "r") as f:
            file_data = f.read()
            file_read_sucess = True

    except PermissionError:
        print(f"{p.name} --> ERROR : ACCESS DENIED!")

    except Exception as e:
        print(f"{p.name} --> ERROR : {e}")

    else:
        email_match = email_pattern.findall(file_data)

        for match in email_match:
            file_values.add(match.lower())

    if file_read_sucess:
        if not file_values:
            print(f"\nNo Emails in {p.name}")

        else:
            print(f"\nEmails Found in {p.name} :")
            print("="*40)
            for email in sorted(file_values):
                print(f"{email_count}.{email}")
                email_count += 1

            print("="*40)
            print(f"Total(s) Email : {email_count-1}")
            print("="*40)

        if file_values:
            save = input("Do you want to save email in other file (Yes/No): ").strip().lower()

            if save == "yes":
                name = p.stem
                output_path = Path(p.parent / f"{name}_emails.txt")

                try:
                    with open(output_path , "w" , encoding="utf-8" ) as out:
                        out.write(f"Emails in {p.name} : \n")
                        out.write(f"="*40 + "\n")

                        for i , emails in enumerate(sorted(file_values) , start = 1):
                            out.write(f"{i}. {emails}\n")

                        out.write("="*40)
                        out.write(f"\nTOTAL EMAILS ----> {len(file_values)}\n")
                        out.write("="*40)
                        print(f"Email file moved to {output_path.name}")
                except PermissionError:
                    print(f"{p.name} --> ERROR : ACCESS DENIED!")

                except Exception as e:
                    print(f"{p.name} --> ERROR : {e}")

                    

#  END OF CODE 