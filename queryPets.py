import sqlite3

def get_person_and_pets(person_id):
    try:
        with sqlite3.connect('pets.db') as con:
            cur = con.cursor()

            cur.execute("SELECT first_name, last_name, age FROM person WHERE id = ?", (person_id,))
            person = cur.fetchone()
            
            if person:
                first, last, age = person
                print(f"{first} {last}, {age} years old.")

                cur.execute("""
                    SELECT p.name, p.breed, p.age, p.dead
                    FROM pet AS p
                    JOIN person_pet AS pp ON p.id = pp.pet_id
                    WHERE pp.person_id = ?
                """, (person_id,))
                
                pets = cur.fetchall()
                
                if not pets:
                    print(f"{first} {last} has no pets.")
                    return

                for pet in pets:
                    name, breed, age, dead = pet
                    status = "was" if dead else "is"
                    print(f"{first} {last} {status} the owner of {name}, a {breed}, which {status} {age} years old.")
            
            else:
                print("Error: That person ID was not found in the database.")

    except sqlite3.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    while True:
        try:
            user_input = input("Enter a person's ID number to look them up (or -1 to exit): ")
            person_id = int(user_input)
            
            if person_id == -1:
                print("Exiting program.")
                break
                
            get_person_and_pets(person_id)
            print("-" * 20) 
            
        except ValueError:
            print("Invalid input: Please enter a number.")

if __name__ == "__main__":
    main()