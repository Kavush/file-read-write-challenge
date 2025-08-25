def file_read_write():
    try:
        # Ask the user for a filename
        filename = input("Enter the name of the file to read: ")

        # Try opening the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        # Create a new file to store modified content
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"✅ File successfully read and modified version saved as {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")


# Run the function
file_read_write()
