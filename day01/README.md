# Day 01 – Mathematical Foundations for Machine Learning

## Learning Objectives

- Understand basic algebraic equations.
- Learn how mathematical functions work.
- Understand input and output variables.
- Practise mathematical functions using Python.
- Visualize mathematical functions using Matplotlib.
- Understand why mathematics is important in Machine Learning.

## Exercise 01 – Variables and Equations

Solve the following equations:

1. x + 8 = 20
2. x - 7 = 13
3. 3x = 27
4. 2x + 5 = 17
5. 5x - 10 = 30

**Goal:** Improve basic algebra skills and understand mathematical relationships.

## Exercise 02 – Understanding Functions

### Function 1

f(x) = 3x + 2

Calculate the outputs for:

- x = 0
- x = 1
- x = 2
- x = 5
- x = 10

### Function 2

g(x) = x² + 3

Calculate the outputs for:

- x = 1
- x = 2
- x = 3
- x = 4
- x = 5

**Goal:** Understand how changing an input affects the output of a function.

## Exercise 03 – Python Programming

Create a Python file named `exercise_day01.py`.

Tasks:

1. Create two variables named `x` and `y`.
2. Calculate addition, subtraction and multiplication.
3. Create a function to calculate 3x + 2.
4. Create another function to calculate x² + 3.
5. Print the results for input values from 1 to 10.

### Example Code

```python
def linear_function(x):
    return 3 * x + 2

def square_function(x):
    return x ** 2 + 3

for x in range(1, 11):
    print("Input:", x)
    print("Linear:", linear_function(x))
    print("Square:", square_function(x))
```

## Exercise 04 – Visualizing Functions

Use Python and Matplotlib to visualize:

y = 2x + 1

Requirements:

- Generate input values using NumPy.
- Calculate output values.
- Draw a line graph using Matplotlib.
- Add a title.
- Label the X-axis and Y-axis.

## Exercise 05 – Machine Learning Theory

Answer the following questions:

1. What is an input variable?
2. What is an output variable?
3. What happens when we change the input?
4. Why are mathematical functions useful in Machine Learning?
5. Is every mathematical function a Machine Learning model? Explain your answer.

## Key Takeaways

- Mathematical functions map inputs to outputs.
- Variables represent values that can change.
- Equations describe mathematical relationships.
- Python can be used to perform mathematical calculations.
- Matplotlib helps visualize mathematical relationships.
- Mathematics provides an important foundation for understanding Machine Learning algorithms.

## Tools & Technologies

- Python
- NumPy
- Matplotlib
- VS Code

## Practice Status

- [ ] Complete algebra exercises.
- [ ] Complete function calculations.
- [ ] Implement Python functions.
- [ ] Create a function visualization.
- [ ] Answer theoretical questions.

---

**Next Step:** Continue building mathematical foundations before moving into Machine Learning algorithms.