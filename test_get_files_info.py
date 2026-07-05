from functions.get_files_info import get_files_info


def print_result(directory):
    result = get_files_info("calculator", directory)
    if result.startswith("Error:"):
        print(result)
    else:
        print(f'Success: "{directory}" is within the working directory')
        print(result)
    print()


def main():
    print("Result for current directory:")
    print_result(".")

    print("Result for 'pkg' directory:")
    print_result("pkg")

    print("Result for '/bin' directory:")
    print_result("/bin")

    print("Result for '../' directory:")
    print_result("../")

    print("Result for 'main.py':")
    print_result("main.py")


if __name__ == "__main__":
    main()
