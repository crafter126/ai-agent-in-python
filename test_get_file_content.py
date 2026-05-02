from functions.get_file_content import get_file_content


def test():
    # result = get_file_content("calculator", "lorem.txt")
    # print("Displaying contents of 'lorem.txt':")
    # print(result)
    # print("")

    result = get_file_content("calculator", "main.py")
    print("Displaying contents of 'main.py':")
    print(result)
    print("")

    result = get_file_content("calculator", "pkg/calculator.py")
    print("Displaying contents of 'pkg/calculator.py':")
    print(result)
    print("")

    result = get_file_content("calculator", "/bin/cat")
    print("Displaying contents of '/bin/cat':")
    print(result)
    print("")

    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Displaying contents of 'pkg/does_not_exist.py':")
    print(result)


if __name__ == "__main__":
    test()
