# Defining Functions in PyScript (AI Generated)

## Basic Function Definition
Just like in standard Python:
```python
def my_function():
    print("Hello from PyScript!")
```

## Functions as Callbacks (e.g., for requestAnimationFrame)
When passing a function to JavaScript (such as for animation), your function must accept the arguments that JS provides.

**Example: Animation Loop**
```python
def animate(time):
    # 'time' is provided by requestAnimationFrame
    ...
```

- `requestAnimationFrame` always calls your function with a timestamp argument.
- If you don't need the argument, you can ignore it, but it must be present:

```python
def animate(_):
    ...
```

## Functions for Button Clicks (py-click)
If you use `py-click` in HTML, your function should take no arguments:
```python
def on_button_click():
    print("Button clicked!")
```

## Summary Table
| Use Case                        | Function Signature         |
|----------------------------------|---------------------------|
| Normal Python function           | def foo():                |
| requestAnimationFrame callback   | def animate(time):        |
| py-click button handler          | def on_click():           |

---
**Tip:** Always check the documentation for the expected arguments when passing Python functions to JavaScript APIs in PyScript.