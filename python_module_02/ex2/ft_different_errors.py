def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        print(10 / 0)
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        print("abc" + 5)  # type: ignore[operator]
    return


def test_error_types() -> None:
    for operation in (0, 1, 2, 3, 4):
        print(f"Testing operation {operation}...")
        try:
            garden_operations(operation)
            print("Operation completed successfully")
        except ValueError as error:
            print(f"Caught ValueError: {error}")
        except ZeroDivisionError as error:
            print(f"Caught ZeroDivisionError: {error}")
        except FileNotFoundError as error:
            print(f"Caught FileNotFoundError: {error}")
        except TypeError as error:
            print(f"Caught TypeError: {error}")

    print()
    print("Catching several error types with a single except...")
    for operation in (0, 1, 2, 3):
        try:
            garden_operations(operation)
        except (ValueError, ZeroDivisionError, FileNotFoundError,
                TypeError) as error:
            print(f"Caught an error: {error}")

    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
