class Email:
    def __init__(self,email_address, subject_line, email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False

    def mark_as_read(self):
        self.has_been_read = True

inbox = []


def populate_inbox():

    email1 = Email(
        "hyperiondev@gmail.com",
        "welcom to HyperionDev",
        "Thank you for joining our bootcamp."

    )

    email2 = Email(
        "proffessor@gmail.com",
        "great work on the bootcamp!",
        "you are making excellent progress."
    )

    email3 = Email(
        "result@gmail.com",
        "your excellent marks!",
        "congratulations on your good results."
    )

    inbox.append(email1)
    inbox.append(email2)
    inbox.append(email3)


def list_emails():

    print("\nInbox:")

    for index, email in enumerate(inbox):
        print(index, email.subject_line)

def read_email(index):
    try:

        email = inbox[index]

        print("\n--- Email ---")        
        print("From:", email.email_address)
        print("Subject:", email.subject_line)
        print("Content:", email.email_content)
        
        email.mark_as_read()

        print(f"\nEmail from {email.email_address} marked as read.\n")

    except IndexError:
        print("Invalid email index.")

    populate_inbox()



while True:

    print("=== Email Menu ===")
    print("1. read an email")
    print("2. view unread emails")
    print("3. quit application")

    choice = input("Enter your choice: ")

    if choice == "1":
        list_emails()

        try:
            index = int(input("\nEnter email index: "))
            read_email(index)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":

         print("\nUnread Emails:")

         unread_found = False

         for email in inbox:
             if email.has_been_read == False:
                 print("-", email.subject_line)
                 unread_found = True

         if unread_found == False:
             print("no unread emails.")

    elif choice == "3":
        print("goodbye!")
        break

    else:
        print("Invalid choice. please try again.")             