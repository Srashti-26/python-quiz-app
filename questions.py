# questions.py
# Topic-wise question bank for the Python Quiz Web Application

QUESTIONS = {
    "Python Basics": [
        {"question": "Which symbol is used to write a comment in Python?", "options": ["//", "#", "/*", "--"], "answer": "#"},
        {"question": "Which keyword is used to define a function in Python?", "options": ["function", "def", "func", "define"], "answer": "def"},
        {"question": "Python is a case-sensitive language.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which function is used to take input from the user?", "options": ["print()", "input()", "scan()", "read()"], "answer": "input()"},
        {"question": "Which function is used to display output in Python?", "options": ["show()", "print()", "display()", "output()"], "answer": "print()"},
        {"question": "Which of the following is a valid Python file extension?", "options": [".pt", ".python", ".py", ".p"], "answer": ".py"},
        {"question": "Which keyword is used to exit a loop immediately?", "options": ["continue", "pass", "break", "stop"], "answer": "break"},
        {"question": "Which keyword skips the current iteration of a loop?", "options": ["skip", "continue", "pass", "break"], "answer": "continue"},
        {"question": "What is the output type of 10 / 2 in Python?", "options": ["int", "float", "str", "bool"], "answer": "float"},
        {"question": "Which keyword is used to import a module?", "options": ["include", "using", "import", "module"], "answer": "import"}
    ],

    "Data Types": [
        {"question": "Which data type stores multiple values in square brackets?", "options": ["Tuple", "List", "Set", "Dictionary"], "answer": "List"},
        {"question": "Which data type stores key-value pairs?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Dictionary"},
        {"question": "Which data type is immutable?", "options": ["List", "Dictionary", "Tuple", "Set"], "answer": "Tuple"},
        {"question": "Which brackets are used for a dictionary?", "options": ["()", "[]", "{}", "<>"], "answer": "{}"},
        {"question": "Which of the following allows duplicate values?", "options": ["Set", "List", "Dictionary keys", "None of these"], "answer": "List"},
        {"question": "Which data type stores only unique values?", "options": ["List", "Tuple", "Set", "String"], "answer": "Set"},
        {"question": "Which function is commonly used to find the length of a list?", "options": ["size()", "count()", "len()", "length()"], "answer": "len()"},
        {"question": "Which of these is a Boolean value?", "options": ["'True'", "1", "True", "Yes"], "answer": "True"},
        {"question": "Strings in Python are immutable.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which keyword represents no value in Python?", "options": ["null", "empty", "None", "void"], "answer": "None"}
    ],

    "Functions": [
        {"question": "Which keyword is used to create a function?", "options": ["func", "function", "def", "create"], "answer": "def"},
        {"question": "What keyword is used to send a value back from a function?", "options": ["print", "return", "break", "pass"], "answer": "return"},
        {"question": "A function can be called multiple times.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which of the following is a built-in Python function?", "options": ["print()", "myFunction()", "calculate()", "custom()"], "answer": "print()"},
        {"question": "A function without a return statement returns None by default.", "options": ["True", "False"], "answer": "True"},
        {"question": "What are the values passed to a function called?", "options": ["Parameters", "Arguments", "Classes", "Modules"], "answer": "Arguments"},
        {"question": "Which statement is used to create an empty function body?", "options": ["skip", "pass", "continue", "empty"], "answer": "pass"},
        {"question": "A lambda function is an anonymous function.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which symbol is used for variable-length arguments?", "options": ["*", "&", "#", "@"], "answer": "*"},
        {"question": "Which symbol is used for variable-length keyword arguments?", "options": ["**", "##", "&&", "@@"], "answer": "**"}
    ],

    "OOP": [
        {"question": "Which keyword is used to create a class in Python?", "options": ["object", "class", "new", "create"], "answer": "class"},
        {"question": "Which method is called automatically when an object is created?", "options": ["__start__", "__create__", "__init__", "__main__"], "answer": "__init__"},
        {"question": "What does OOP stand for?", "options": ["Object Oriented Programming", "Original Object Program", "Object Operation Process", "Only Object Programming"], "answer": "Object Oriented Programming"},
        {"question": "Which function is commonly used to call the parent class constructor?", "options": ["parent()", "super()", "inherit()", "base()"], "answer": "super()"},
        {"question": "Inheritance allows a class to acquire properties from another class.", "options": ["True", "False"], "answer": "True"},
        {"question": "An object is an instance of a class.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which OOP concept hides internal implementation details?", "options": ["Inheritance", "Encapsulation", "Looping", "Recursion"], "answer": "Encapsulation"},
        {"question": "Which OOP concept allows the same method name to behave differently?", "options": ["Polymorphism", "Inheritance", "Iteration", "Compilation"], "answer": "Polymorphism"},
        {"question": "Which OOP concept allows a child class to reuse a parent class?", "options": ["Inheritance", "Encapsulation", "Abstraction", "Indexing"], "answer": "Inheritance"},
        {"question": "The self parameter refers to the current object.", "options": ["True", "False"], "answer": "True"}
    ],

    "File Handling": [
        {"question": "Which function is used to open a file in Python?", "options": ["file()", "open()", "read()", "load()"], "answer": "open()"},
        {"question": "Which mode is used to write data to a file?", "options": ["r", "w", "x", "a"], "answer": "w"},
        {"question": "Which mode is used to append data without deleting existing content?", "options": ["r", "w", "a", "x"], "answer": "a"},
        {"question": "Which keyword automatically closes a file after use?", "options": ["with", "close", "end", "file"], "answer": "with"},
        {"question": "File handling is used to store data permanently.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which mode is used to read a file?", "options": ["r", "w", "a", "x"], "answer": "r"},
        {"question": "Which method reads the entire content of a file?", "options": ["read()", "write()", "append()", "open()"], "answer": "read()"},
        {"question": "Which method reads a file line by line into a list?", "options": ["readlines()", "getline()", "lines()", "readlist()"], "answer": "readlines()"},
        {"question": "Which exception may occur when opening a missing file for reading?", "options": ["ValueError", "FileNotFoundError", "KeyError", "IndexError"], "answer": "FileNotFoundError"},
        {"question": "The 'with' statement helps manage file resources safely.", "options": ["True", "False"], "answer": "True"}
    ],

    "Exception Handling": [
        {"question": "Which keyword is used to start exception handling?", "options": ["try", "check", "catch", "handle"], "answer": "try"},
        {"question": "Which block is used to handle an exception?", "options": ["except", "finally", "error", "handle"], "answer": "except"},
        {"question": "Which block always executes whether an exception occurs or not?", "options": ["try", "except", "finally", "raise"], "answer": "finally"},
        {"question": "Which keyword is used to manually generate an exception?", "options": ["raise", "throw", "error", "except"], "answer": "raise"},
        {"question": "A try block can be used without an except or finally block.", "options": ["True", "False"], "answer": "False"}
    ],

    "Loops and Conditions": [
        {"question": "Which statement is used for decision making in Python?", "options": ["if", "loop", "switch", "case"], "answer": "if"},
        {"question": "Which loop is commonly used when the number of iterations is known?", "options": ["while", "for", "do-while", "repeat"], "answer": "for"},
        {"question": "Which loop continues as long as its condition is True?", "options": ["for", "while", "switch", "match"], "answer": "while"},
        {"question": "Which keyword provides an alternative condition after if?", "options": ["else", "except", "finally", "return"], "answer": "else"},
        {"question": "Which keyword checks another condition after if?", "options": ["elif", "elseif", "else if", "then"], "answer": "elif"},
        {"question": "The range(5) function generates values from 0 to 4.", "options": ["True", "False"], "answer": "True"},
        {"question": "Which statement stops only the current iteration and moves to the next one?", "options": ["break", "continue", "pass", "return"], "answer": "continue"},
        {"question": "A nested loop is a loop inside another loop.", "options": ["True", "False"], "answer": "True"}
    ]
}
