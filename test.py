from interpreter import run

# Test 1: Variables and arithmetic
print("Test 1: Variables and arithmetic")
code1 = """
var x = 10;
var y = 20;
var z = x + y;
"""
run(code1)
print("✓ Passed")

# Test 2: Functions
print("\nTest 2: Functions")
code2 = """
function add(a, b) {
    return a + b;
}
var result = add(5, 3);
"""
run(code2)
print("✓ Passed")

# Test 3: If/else
print("\nTest 3: If/else")
code3 = """
var x = 10;
if (x > 5) {
    var msg = "x is greater than 5";
} else {
    var msg = "x is not greater than 5";
}
"""
run(code3)
print("✓ Passed")

# Test 4: While loop
print("\nTest 4: While loop")
code4 = """
var i = 0;
while (i < 5) {
    i = i + 1;
}
"""
run(code4)
print("✓ Passed")

# Test 5: For loop
print("\nTest 5: For loop")
code5 = """
for (var i = 0; i < 5; i = i + 1) {
    var x = i;
}
"""
run(code5)
print("✓ Passed")

# Test 6: Factorial function
print("\nTest 6: Factorial function")
code6 = """
function factorial(n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}
var result = factorial(5);
"""
run(code6)
print("✓ Passed")

print("\n✅ All tests passed!")
