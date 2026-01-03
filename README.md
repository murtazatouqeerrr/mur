# .MUR Programming Language

A simple, Hindi-inspired programming language interpreter built in Python. Write code with Hindi keywords and execute `.mur` files.

## Installation

No external dependencies required. Just Python 3.6+

```bash
# Clone or download the project
cd pro
```

## Quick Start

Create a file `hello.mur`:
```
likho bhai greeting = "Namaste";
dikhao bhai greeting;
```

Run it:
```bash
python mur.py hello.mur
```

Output:
```
Namaste
```

## Language Features

### 1. Variables

**String Variables (likho bhai)**
```
likho bhai name = "Kiro";
likho bhai message = "Hello" + " " + "World";
dikhao bhai name;
dikhao bhai message;
```

**Integer Variables (digit bhai)**
```
digit bhai age = 25;
digit bhai sum = 10 + 20;
dikhao bhai age;
dikhao bhai sum;
```

### 2. Data Types

**Arrays**
```
likho bhai arr = [1, 2, 3, 4, 5];
dikhao bhai arr;           // [1, 2, 3, 4, 5]
dikhao bhai arr[0];        // 1
dikhao bhai arr[2];        // 3
```

**Objects (Dictionaries)**
```
likho bhai person = {name: "Kiro", age: 25, city: "Delhi"};
dikhao bhai person;        // {'name': 'Kiro', 'age': 25, 'city': 'Delhi'}
dikhao bhai person.name;   // Kiro
dikhao bhai person.age;    // 25
```

### 3. Operators

**Arithmetic**
```
digit bhai a = 10 + 5;     // 15
digit bhai b = 10 - 3;     // 7
digit bhai c = 4 * 5;      // 20
digit bhai d = 20 / 4;     // 5
digit bhai e = 10 % 3;     // 1
```

**Comparison**
```
agar (10 > 5) { dikhao bhai "true"; }
agar (10 == 10) { dikhao bhai "equal"; }
agar (10 != 5) { dikhao bhai "not equal"; }
agar (10 <= 10) { dikhao bhai "less or equal"; }
```

**Logical**
```
agar (true && true) { dikhao bhai "both true"; }
agar (true || false) { dikhao bhai "at least one true"; }
agar (!false) { dikhao bhai "not false"; }
```

### 4. Control Flow

**If/Else (agar/warna)**
```
digit bhai x = 10;
agar (x > 5) {
    dikhao bhai "x is greater than 5";
} warna {
    dikhao bhai "x is not greater than 5";
}
```

**While Loop (jab tak)**
```
digit bhai i = 0;
jab tak (i < 5) {
    dikhao bhai i;
    i = i + 1;
}
```

**For Loop (ke liye)**
```
ke liye (digit bhai j = 0; j < 5; j = j + 1) {
    dikhao bhai j;
}
```

**Break and Continue**
```
ke liye (digit bhai k = 0; k < 10; k = k + 1) {
    agar (k == 2) {
        continue;  // Skip this iteration
    }
    agar (k == 5) {
        break;     // Exit loop
    }
    dikhao bhai k;
}
```

**Switch/Case**
```
digit bhai day = 2;
switch (day) {
    case 1:
        dikhao bhai "Monday";
        break;
    case 2:
        dikhao bhai "Tuesday";
        break;
    default:
        dikhao bhai "Other day";
}
```

### 5. Functions

**Function Declaration (kaam or function)**
```
kaam add(a, b) {
    wapas a + b;
}

dikhao bhai add(5, 3);  // 8
```

**Recursive Functions**
```
kaam factorial(n) {
    agar (n <= 1) {
        wapas 1;
    }
    wapas n * factorial(n - 1);
}

dikhao bhai factorial(5);  // 120
```

### 6. Built-in Functions

**Math Functions**
```
dikhao bhai sqrt(16);      // 4.0
dikhao bhai pow(2, 3);     // 8.0
dikhao bhai abs(-10);      // 10
```

**Array/String Functions**
```
likho bhai arr = [1, 2, 3, 4, 5];
dikhao bhai lambi(arr);    // 5 (length)

likho bhai text = "Hello";
dikhao bhai lambi(text);   // 5 (length)
```

**Aggregate Functions**
```
dikhao bhai jodo(1, 2, 3, 4, 5);    // 15 (sum)
dikhao bhai guna(2, 3, 4);          // 24 (multiply)
```

### 7. Input/Output

**Print (dikhao bhai)**
```
dikhao bhai "Hello World";
dikhao bhai 42;
dikhao bhai [1, 2, 3];
```

**Input (sunao bhai)**
```
sunao bhai name;
dikhao bhai name;
```

### 8. Error Handling

**Try/Catch**
```
try {
    digit bhai result = 10 / 0;
} catch (err) {
    dikhao bhai "Error caught";
}
```

### 9. Comments

```
// This is a comment
likho bhai x = 5;  // Inline comment
```

## Hindi Keywords Reference

| Hindi | English | Usage |
|-------|---------|-------|
| `likho bhai` | var (string) | `likho bhai name = "value";` |
| `digit bhai` | var (int) | `digit bhai age = 25;` |
| `dikhao bhai` | print | `dikhao bhai variable;` |
| `sunao bhai` | input | `sunao bhai variable;` |
| `agar` | if | `agar (condition) { }` |
| `warna` | else | `warna { }` |
| `jab tak` | while | `jab tak (condition) { }` |
| `ke liye` | for | `ke liye (init; cond; update) { }` |
| `kaam` | function | `kaam name(params) { }` |
| `wapas` | return | `wapas value;` |
| `break` | break | `break;` |
| `continue` | continue | `continue;` |

## File Structure

```
pro/
├── lexer.py          # Tokenizer
├── parser.py         # Parser (builds AST)
├── interpreter.py    # Interpreter (executes AST)
├── mur.py           # CLI runner
├── README.md        # This file
├── test.mur         # Basic test file
└── test_advanced.mur # Advanced features test
```

## Examples

### Example 1: Simple Calculator
```
digit bhai a = 10;
digit bhai b = 20;
digit bhai sum = a + b;
digit bhai product = a * b;

dikhao bhai "Sum: " + sum;
dikhao bhai "Product: " + product;
```

### Example 2: Fibonacci Sequence
```
kaam fibonacci(n) {
    agar (n <= 1) {
        wapas n;
    }
    wapas fibonacci(n - 1) + fibonacci(n - 2);
}

ke liye (digit bhai i = 0; i < 10; i = i + 1) {
    dikhao bhai fibonacci(i);
}
```

### Example 3: Array Processing
```
likho bhai numbers = [1, 2, 3, 4, 5];
digit bhai sum = 0;

ke liye (digit bhai i = 0; i < lambi(numbers); i = i + 1) {
    sum = sum + numbers[i];
}

dikhao bhai "Sum: " + sum;
```

### Example 4: Object Manipulation
```
likho bhai student = {
    name: "Kiro",
    age: 20,
    marks: [85, 90, 88]
};

dikhao bhai student.name;
dikhao bhai student.marks[0];
```

## Running Tests

```bash
# Basic test
python mur.py test.mur

# Advanced features test
python mur.py test_advanced.mur
```

## Limitations

- No module/import system
- No class/OOP support
- Limited string methods
- No regex support
- No file I/O operations

## Future Enhancements

- [ ] Classes and objects
- [ ] Module system
- [ ] More string methods
- [ ] File operations
- [ ] Better error messages
- [ ] Debugger support
- [ ] Performance optimization

## License

Open source - feel free to use and modify

## Author

Built with ❤️ for learning programming language design

---

**Happy Coding! 🚀**
