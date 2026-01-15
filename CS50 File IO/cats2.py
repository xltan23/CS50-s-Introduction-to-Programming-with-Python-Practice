def main():
    # Read cats.txt
    with open("cats.txt","r") as file:
        # Read the entirety of the file
        # contents = file.read()
        # print(contents)

        # Each line stored in a list item
        contents = file.readlines()
        # Print selected lines 0 to 6
        chapterI = contents[0:6]
        
    # Write the lines read to chapter_cats.txt
    with open("chapter_cats.txt","w") as file:
        file.writelines(chapterI)

main()