def file_read_write():
    try:
        # open the original file in . read
        #  mode
        with open("input.txt", "r")  as  existfile:
            content = existfile.read()

            # modified content e.g take the content to uppercase
            modifiedcontent = content.upper()

            # write to a new file
        with open("output.txt","w") as newfile:
            newfile.write(modifiedcontent) 
            print("file has been read and modified sucessfully!check 'newfile.txt'.")

    except FileNotFoundError:
                print("Error:The file'existfile.txt' was not found")
    except Exception as e:
                print("an error occured:{e}")

file_read_write()
# 

def errorhandlinglab():
    filename = input("Enter the filename: ")

    try:
          with open(filename,"r") as file:
                content = file.read()
                print(content)


    except FileNotFoundError:
          print("Error: The file does not exist.")
    except PermissionError:
          print("Error: You don't have the permission to read this file.")
    except Exception as e:
          print(f"Unexpected error: {e}")
errorhandlinglab()

          