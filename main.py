"""Main module for the application."""
import json

from utils import (
    add_staff_member,
    admin_login,
    get_all_staff,
    get_single_staff_member,
    suspend_staff_member,
    filter_staff_by_role,
    update_staff_member,
    delete_staff_member
)


def main():
    """Main function to run the application."""
    # login the user
    # try:
    #     email = input("Enter your email: ")
    #     password = input("Enter your password: ")
    #     user = admin_login(email, password)
    #     print(f"Login successful!, welcome back sir!.{user['name']} {user['role']}")
    #     print("\n\n\n\n\n")
    # except ValueError as e:
    #     print(f"Login failed: {e}")

    # # allow admin to get all staff members
    # action = input("Do you want to view all staff members? (yes/no): ")
    # if action.lower() == "yes":
    #     staff_members = get_all_staff()
    #     print(json.dumps(staff_members, indent=2))
    # else:
    #     print("Exiting the application.")

    # # add staffs to the db
    # action = input("Do you want to add a new staff member? (yes/no): ")
    # if action.lower() == "yes":
    #     name = input("Enter staff member's name: ")
    #     role = input("Enter staff member's role: ")
    #     email = input("Enter staff member's email: ")
    #     try:
    #         resp = add_staff_member(name, role, email)
    #         print(resp)

    #         print("\n\n")
    #         staff_members = get_all_staff()
    #         print(json.dumps(staff_members, indent=2))

    #     except ValueError as e:
    #         print(f"Failed to add staff member: {e}")
    # else:
    #     print("No new staff member added.")

    # # get a single staff member by id
    # action = input("Do you want to view a single staff member? (yes/no): ")
    # if action.lower() == "yes":
    #     staff_id = input("Enter staff member's ID: ")
    #     try:
    #         staff_member = get_single_staff_member(staff_id)
    #         print(json.dumps(staff_member, indent=2))
    #     except ValueError as e:
    #         print(f"Failed to retrieve staff member: {e}")
    # else:
    #     print("Exiting the application.")

    # suspend a staff member by id
    # action = input("Do you want to suspend a staff member? (yes/no): ")
    # if action.lower() == "yes":
    #     staff_id = input("Enter staff member's ID: ")
    #     try:
    #         suspended_staff = suspend_staff_member(staff_id)
    #         print(f"Staff member with ID {staff_id} has been suspended. \n\n")
    #         print(json.dumps(suspended_staff, indent=2))
    #     except ValueError as e:
    #         print(f"Failed to suspend staff member: {e}")
    #     except PermissionError as e:
    #         print(e)
    # else:
    #     print("Exiting the application.")

    # filter staff members by role
   

    

        # """delete a staff member by id"""
    action = input("do you want to delete a staff member? (yes/no): ")
    if action.lower() == "yes":
        staff_id = input("enter staff member's ID: ")
        try:
            deleted_staff = delete_staff_member(staff_id)
            print(f"staff member with ID {staff_id} has been deleted. \n\n")
            print(json.dumps(deleted_staff, indent=2))
        except ValueError as t:
            print(f"failed to delete staff member {staff_id}: {t}")
print("staff_db")            
if __name__ == "__main__":
    main()
