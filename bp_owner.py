from models import Owners, session


def view_owner(current_user):
    current_user.display()  


def update_owner(current_user):
    current_user.display()
    print("Fill in desired changes, to keep current values leave blank")
    name = input("Name: ")
    email = ''
    while True:
        email = input("Email: ") 
        taken_user = session.query(Owners).where(Owners.email==email).first()
        if taken_user:
            print("This email is taken.")
            continue
        break
    password = input("Password: ")
    phone = input("Phone: ")
    if name:
        current_user.name = name
    if email:
        current_user.email = email
    if password:
        current_user.password = password
    if phone:
        current_user.phone = phone
    session.commit() 
    print("---------Update Info-----------")
    current_user.display()
    return current_user


def delete_owner(current_user):
    choice = input("To confim you want to delete you account type 'delete': ")
    if choice == 'delete':
        session.delete(current_user)
        session.commit()
    else:
        print("Opted out, back to menu.")