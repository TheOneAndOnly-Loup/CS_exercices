class one():
    def display():
        print("1")

    class two():
        def display():
            print("1, 2")

one.display()
one.two.display()