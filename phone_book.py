class Node:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.left = None
        self.right = None

class PhoneBook:
    def __init__(self):
        self.root = None

    def insert(self, name, phone):
        if not self.root:
            self.root = Node(name, phone)
        else:
            self._insert_recursive(self.root, name, phone)

    def _insert_recursive(self, current, name, phone):
        if name.lower() < current.name.lower():
            if current.left is None:
                current.left = Node(name, phone)
            else:
                self._insert_recursive(current.left, name, phone)
        elif name.lower() > current.name.lower():
            if current.right is None:
                current.right = Node(name, phone)
            else:
                self._insert_recursive(current.right, name, phone)
        else:
            print(f"Error: Contact '{name}' already exists.")

    def search(self, name):
        return self._search_recursive(self.root, name)

    def _search_recursive(self, current, name):
        if current is None:
            return None
        if current.name.lower() == name.lower():
            return current
        
        if name.lower() < current.name.lower():
            return self._search_recursive(current.left, name)
        return self._search_recursive(current.right, name)

    def display_all(self):
        if not self.root:
            print("Phone book is empty.")
        else:
            print("\n--- Contact List (Alphabetical Order) ---")
            self._inorder_traversal(self.root)
            print("-----------------------------------------")

    def _inorder_traversal(self, current):
        if current:
            self._inorder_traversal(current.left)
            print(f"Name: {current.name} | Phone: {current.phone}")
            self._inorder_traversal(current.right)

    def delete(self, name):
        self.root = self._delete_recursive(self.root, name)

    def _delete_recursive(self, current, name):
        if current is None:
            print("Error: Contact not found.")
            return None

        if name.lower() < current.name.lower():
            current.left = self._delete_recursive(current.left, name)
        elif name.lower() > current.name.lower():
            current.right = self._delete_recursive(current.right, name)
        else:
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left

            successor = self._min_value_node(current.right)
            current.name = successor.name
            current.phone = successor.phone
            current.right = self._delete_recursive(current.right, successor.name)
        
        return current

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

def main():
    pb = PhoneBook()
    
    while True:
        print("\n--- Phone Book Management System (BST) ---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Display All (Alphabetical)")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            pb.insert(name, phone)
        
        elif choice == '2':
            name = input("Enter name to search: ")
            result = pb.search(name)
            if result:
                print(f"Found! {result.name}: {result.phone}")
            else:
                print("Contact not found.")
                
        elif choice == '3':
            name = input("Enter name to delete: ")
            pb.delete(name)
            
        elif choice == '4':
            pb.display_all()
            
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()