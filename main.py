contacts = {
    "Alice": "061-111-111",
    "Bob": "062-222-222",
    "John": "063-333-333"
}


while True:
    try:
        entry = int(input("""\n1. Find contact\n2. Add contact\n3. Delete contact\n4. Show all contacts\n5. Exit\n\n"""))  # 1 Dio. Da li je unos broj?
        
    except ValueError:
        print("\nPlease search contacts by numbers only.")

                                                                                                                                   # Da li je prosao provjeru da je broj?
    else:
        if entry <= 0 or entry > 5:
            print("\nPlease pick an option ranging from 1-5.")

        else:                                                                                                                           
            if entry == 1:                                                                                                          # # Ako prodje provjeru da nije manji ili jednak nuli ili
                                                                                                                                    # Da nije veci od 5...
                entry1 = input('\nWhich contact would you like to find? ').title().strip()
                
                if entry1 in contacts.keys():
                    print(f"\nContact: {entry1} \nNumber: {contacts[entry1]}")

                else:
                    print("Contact not found.")
                    continue

                       
            if entry == 2:                                                                                                          # 2 Dio. Korisnik dodaje ime i broj novog kontakta.
                entry2 = input('\nEnter the name of your new contact: ')

                if entry2:
                    print("Contact name saved succesfully.")
                
                while True:
                    
                       number = input('\nEnter the new contacts number: ')
                       check = number.replace(' ', "").replace('-', "")

                       if not check.isdigit():
                           print("Number cannot contain characters!")
                           continue
                       
                       else:
                           
                            if len(check) != 9:
                                print('The length of the number must be exactly 9 digits!')

                            else:
                                print(f"New contact: {entry2} {check}")
                                contacts[entry2] = check
                                print(contacts)
                                break





            if entry == 3:
                entry3 = input(f"{contacts}\nWhich contact would you like to delete?\n").title().strip()
                
                if entry3 in contacts.keys():
                    del contacts[entry3]
                    print(f"\nSuccesfully deleted {entry3} from contact list.\n{contacts}")
                else:
                    print("Contact not found.")
                                                                                                                                # 3 Dio. Izbrisi kontakt.
                
                

            
            if entry == 4:
                for contact, number in contacts.items():
                    print(f"{contact}\n{number}\n")                                                                                                      # Prikazi sve kontakte.
                    
                
                
                
                
                print(f"\nFull contact list:\n\n{contacts}\n\n")


            elif entry == 5:
                print('Goodbye!')
                break
            



