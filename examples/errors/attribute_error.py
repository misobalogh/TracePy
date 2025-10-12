class Example:
    def __init__(self):
        self.value = 42

def main():
    obj = Example()
    obj.missing_method()

if __name__ == "__main__":
    main()
