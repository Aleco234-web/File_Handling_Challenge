def modify_content(content):
    """
    Modify the file content.
    Here we just convert text to uppercase, but you can change this logic.
    """
    return content.upper()


def main():
    try:
        # Ask user for the input filename
        filename = input("Enter the filename to read: ")

        # Open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content
        modified = modify_content(content)

        # Write to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified)

        print(f"✅ File processed successfully! New file created: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
