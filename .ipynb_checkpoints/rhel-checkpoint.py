def main():
    with open("FOS.txt","r") as file:
        # Read the entirety of the file
        # contents = file.read()
        # print(contents)

        # Each line stored in a list item
        contents = file.readlines()
        chapterI = contents[0:3]
        
    with open("chapterI.txt","w") as file:
        file.writelines(chapterI)

main()