#!/usr/bin/env python3
"""
Scientific Calculator - Frontend GUI
A graphical interface for the scientific calculator using Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#1e1e1e')

        # Variables
        self.current = ""
        self.result_var = tk.StringVar(value="0")
        self.history = []

        # Create UI
        self.create_widgets()

        # Bind keyboard events
        self.bind_keyboard()

        # Show initial keyboard instructions
        self.root.after(100, self.show_initial_instructions)

    def create_widgets(self):
        """Create all the calculator widgets."""
        # Display frame
        display_frame = tk.Frame(self.root, bg='#1e1e1e')
        display_frame.pack(pady=10, padx=10, fill='x')

        # History display
        self.history_label = tk.Label(
            display_frame,
            text="History: Empty",
            bg='#1e1e1e',
            fg='#444',
            font=('Arial', 10),
            anchor='e'
        )
        self.history_label.pack(fill='x')

        # Main display
        display = tk.Entry(
            display_frame,
            textvariable=self.result_var,
            font=('Arial', 24, 'bold'),
            bg='#1a1a1a',
            fg="#131413",
            bd=0,
            justify='right',
            state='readonly'
        )
        display.pack(fill='x', ipady=15, padx=5)

        # Button frames
        button_frame = tk.Frame(self.root, bg='#1e1e1e')
        button_frame.pack(pady=5, padx=10, fill='both', expand=True)

        # Create button grid
        self.create_buttons(button_frame)

    def create_buttons(self, frame):
        """Create calculator buttons."""
        # Button style configuration
        btn_width = 6
        btn_height = 2
        font = ('Arial', 12, 'bold')

        # Button configuration: (text, row, col, columnspan, bg_color, fg_color, command)
        buttons = [
            # Row 0: Memory and Clear
            ('MC', 0, 0, 1, '#404040', 'white', lambda: self.memory_clear()),
            ('MR', 0, 1, 1, '#404040', 'white', lambda: self.memory_recall()),
            ('M+', 0, 2, 1, '#404040', 'white', lambda: self.memory_add()),
            ('M-', 0, 3, 1, '#404040', 'white', lambda: self.memory_subtract()),
            ('C', 0, 4, 1, '#d73027', 'white', lambda: self.clear()),
            ('⌫', 0, 5, 1, '#404040', 'white', lambda: self.backspace()),
            ('Help', 0, 6, 1, '#ff9500', 'white', lambda: self.show_keyboard_help()),

            # Row 1: Scientific functions
            ('sin', 1, 0, 1, '#333333', 'white', lambda: self.scientific_function('sin')),
            ('cos', 1, 1, 1, '#333333', 'white', lambda: self.scientific_function('cos')),
            ('tan', 1, 2, 1, '#333333', 'white', lambda: self.scientific_function('tan')),
            ('log', 1, 3, 1, '#333333', 'white', lambda: self.scientific_function('log')),
            ('ln', 1, 4, 1, '#333333', 'white', lambda: self.scientific_function('ln')),
            ('√', 1, 5, 1, '#333333', 'white', lambda: self.scientific_function('sqrt')),

            # Row 2: More scientific functions
            ('x²', 2, 0, 1, '#333333', 'white', lambda: self.scientific_function('square')),
            ('xʸ', 2, 1, 1, '#333333', 'white', lambda: self.scientific_function('power')),
            ('!', 2, 2, 1, '#333333', 'white', lambda: self.scientific_function('factorial')),
            ('|x|', 2, 3, 1, '#333333', 'white', lambda: self.scientific_function('abs')),
            ('1/x', 2, 4, 1, '#333333', 'white', lambda: self.scientific_function('reciprocal')),
            ('π', 2, 5, 1, '#333333', 'white', lambda: self.insert_number(math.pi)),

            # Row 3: Numbers and operators
            ('7', 3, 0, 1, '#2d2d2d', 'white', lambda: self.insert_number('7')),
            ('8', 3, 1, 1, '#2d2d2d', 'white', lambda: self.insert_number('8')),
            ('9', 3, 2, 1, '#2d2d2d', 'white', lambda: self.insert_number('9')),
            ('÷', 3, 3, 1, '#4a90e2', 'white', lambda: self.set_operator('/')),
            ('(', 3, 4, 1, '#404040', 'white', lambda: self.insert_number('(')),
            (')', 3, 5, 1, '#404040', 'white', lambda: self.insert_number(')')),

            # Row 4: Numbers and operators
            ('4', 4, 0, 1, '#2d2d2d', 'white', lambda: self.insert_number('4')),
            ('5', 4, 1, 1, '#2d2d2d', 'white', lambda: self.insert_number('5')),
            ('6', 4, 2, 1, '#2d2d2d', 'white', lambda: self.insert_number('6')),
            ('×', 4, 3, 1, '#4a90e2', 'white', lambda: self.set_operator('*')),
            ('sin⁻¹', 4, 4, 1, '#333333', 'white', lambda: self.scientific_function('asin')),
            ('cos⁻¹', 4, 5, 1, '#333333', 'white', lambda: self.scientific_function('acos')),

            # Row 5: Numbers and operators
            ('1', 5, 0, 1, '#2d2d2d', 'white', lambda: self.insert_number('1')),
            ('2', 5, 1, 1, '#2d2d2d', 'white', lambda: self.insert_number('2')),
            ('3', 5, 2, 1, '#2d2d2d', 'white', lambda: self.insert_number('3')),
            ('-', 5, 3, 1, '#4a90e2', 'white', lambda: self.set_operator('-')),
            ('tan⁻¹', 5, 4, 1, '#333333', 'white', lambda: self.scientific_function('atan')),
            ('e', 5, 5, 1, '#333333', 'white', lambda: self.insert_number(math.e)),

            # Row 6: Numbers and equals
            ('±', 6, 0, 1, '#404040', 'white', lambda: self.toggle_sign()),
            ('0', 6, 1, 1, '#2d2d2d', 'white', lambda: self.insert_number('0')),
            ('.', 6, 2, 1, '#2d2d2d', 'white', lambda: self.insert_number('.')),
            ('+', 6, 3, 1, '#4a90e2', 'white', lambda: self.set_operator('+')),
            ('=', 6, 4, 2, '#27ae60', 'white', lambda: self.calculate()),
        ]

        # Create buttons
        for text, row, col, colspan, bg, fg, command in buttons:
            btn = tk.Button(
                frame,
                text=text,
                font=font,
                width=btn_width,
                height=btn_height,
                bg=bg,
                fg=fg,
                bd=0,
                relief='flat',
                command=command
            )
            btn.grid(row=row, column=col, columnspan=colspan, padx=2, pady=2, sticky='nsew')

            # Add hover effects
            btn.bind('<Enter>', lambda e, b=btn: b.configure(bg='#555555'))
            btn.bind('<Leave>', lambda e, b=btn, orig_bg=bg: b.configure(bg=orig_bg))

        # Configure grid weights
        for i in range(7):  # 7 rows
            frame.grid_rowconfigure(i, weight=1)
        for i in range(7):  # 7 columns (updated to include Help button)
            frame.grid_columnconfigure(i, weight=1)

    # Calculator methods
    def insert_number(self, value):
        """Insert a number or symbol into the display."""
        if self.result_var.get() == "0" or self.current == "":
            self.current = str(value)
        else:
            self.current += str(value)
        self.result_var.set(self.current)

    def set_operator(self, operator):
        """Set the operator for calculation."""
        if self.current and self.current[-1] not in '+-*/':
            self.current += operator
            self.result_var.set(self.current)

    def clear(self):
        """Clear the current input."""
        self.current = ""
        self.result_var.set("0")

    def backspace(self):
        """Remove the last character."""
        if self.current:
            self.current = self.current[:-1]
            if not self.current:
                self.result_var.set("0")
            else:
                self.result_var.set(self.current)

    def show_keyboard_help(self):
        """Show keyboard shortcuts help."""
        help_text = """
Keyboard Shortcuts:

Numbers: 0-9
Operators: + - * /
Decimal: .
Equals: Enter or =
Clear: Delete or Escape
Backspace: Backspace

Scientific Functions:
sin: S key
cos: C key
tan: T key
log: L key
ln: N key
sqrt: R key
power: P key
factorial: F key

Memory:
Memory Clear: Shift+M
Memory Recall: Ctrl+M

Note: Calculator must be focused to use keyboard shortcuts.
        """
        messagebox.showinfo("Keyboard Help", help_text)

    def toggle_sign(self):
        """Toggle the sign of the current number."""
        try:
            if self.current and self.current != "0":
                if self.current.startswith('-'):
                    self.current = self.current[1:]
                else:
                    self.current = '-' + self.current
                self.result_var.set(self.current)
        except:
            pass

    def scientific_function(self, func_name):
        """Handle scientific functions."""
        try:
            if not self.current or self.current == "0":
                messagebox.showerror("Error", "Please enter a number first!")
                return

            # Remove any trailing operators for calculation
            temp_current = self.current
            if temp_current[-1] in '+-*/':
                temp_current = temp_current[:-1]

            try:
                num = float(temp_current)

                if func_name == 'sin':
                    result = math.sin(math.radians(num))
                elif func_name == 'cos':
                    result = math.cos(math.radians(num))
                elif func_name == 'tan':
                    result = math.tan(math.radians(num))
                elif func_name == 'asin':
                    result = math.degrees(math.asin(num))
                elif func_name == 'acos':
                    result = math.degrees(math.acos(num))
                elif func_name == 'atan':
                    result = math.degrees(math.atan(num))
                elif func_name == 'sqrt':
                    if num < 0:
                        messagebox.showerror("Error", "Cannot calculate square root of negative number!")
                        return
                    result = math.sqrt(num)
                elif func_name == 'square':
                    result = num ** 2
                elif func_name == 'power':
                    # For power, we need two numbers
                    self.current += "**"
                    self.result_var.set(self.current)
                    return
                elif func_name == 'log':
                    if num <= 0:
                        messagebox.showerror("Error", "Cannot calculate log of non-positive number!")
                        return
                    result = math.log10(num)
                elif func_name == 'ln':
                    if num <= 0:
                        messagebox.showerror("Error", "Cannot calculate natural log of non-positive number!")
                        return
                    result = math.log(num)
                elif func_name == 'factorial':
                    if num < 0 or not num.is_integer():
                        messagebox.showerror("Error", "Factorial is only defined for non-negative integers!")
                        return
                    result = math.factorial(int(num))
                elif func_name == 'abs':
                    result = abs(num)
                elif func_name == 'reciprocal':
                    if num == 0:
                        messagebox.showerror("Error", "Cannot calculate reciprocal of zero!")
                        return
                    result = 1 / num

                # Store in history
                self.history.append(f"{func_name}({temp_current}) = {result}")
                self.update_history()

                # Display result
                self.current = str(result)
                self.result_var.set(self.current)

            except ValueError:
                messagebox.showerror("Error", "Invalid input for this function!")
            except Exception as e:
                messagebox.showerror("Error", f"Calculation error: {str(e)}")

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    def calculate(self):
        """Calculate the result of the expression."""
        try:
            if not self.current:
                return

            # Replace display symbols with Python operators
            expression = self.current.replace('×', '*').replace('÷', '/').replace('^', '**')

            # Evaluate the expression
            result = eval(expression)

            # Store in history
            self.history.append(f"{self.current} = {result}")
            self.update_history()

            # Display result
            self.current = str(result)
            self.result_var.set(self.current)

        except ZeroDivisionError:
            messagebox.showerror("Error", "Division by zero is not allowed!")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {str(e)}")
            self.clear()

    def update_history(self):
        """Update the history display."""
        if self.history:
            self.history_label.config(text=f"History: {self.history[-1]}")
        else:
            self.history_label.config(text="History: Empty")

    # Memory functions
    def memory_clear(self):
        """Clear memory."""
        self.memory = 0
        messagebox.showinfo("Memory", "Memory cleared!")

    def memory_recall(self):
        """Recall from memory."""
        self.current = str(self.memory)
        self.result_var.set(self.current)

    def memory_add(self):
        """Add current value to memory."""
        try:
            self.memory += float(self.current if self.current else 0)
            messagebox.showinfo("Memory", f"Added to memory. Memory: {self.memory}")
        except:
            messagebox.showerror("Error", "Invalid value to add to memory!")

    def memory_subtract(self):
        """Subtract current value from memory."""
        try:
            self.memory -= float(self.current if self.current else 0)
            messagebox.showinfo("Memory", f"Subtracted from memory. Memory: {self.memory}")
        except:
            messagebox.showerror("Error", "Invalid value to subtract from memory!")

    def bind_keyboard(self):
        """Bind keyboard events to calculator functions."""
        # Number keys and basic operators
        self.root.bind('<Key>', self.on_key_press)
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Delete>', lambda e: self.clear())
        self.root.bind('<Escape>', lambda e: self.clear())

    def on_key_press(self, event):
        """Handle key press events."""
        key = event.char
        keysym = event.keysym

        # Numbers 0-9
        if key in '0123456789':
            self.insert_number(key)

        # Decimal point
        elif key == '.':
            self.insert_number('.')

        # Operators
        elif key == '+':
            self.set_operator('+')
        elif key == '-':
            self.set_operator('-')
        elif key == '*':
            self.set_operator('*')
        elif key == '/':
            self.set_operator('/')

        # Equals (Return key already handled above)
        elif keysym == 'equal' or keysym == 'Return':
            self.calculate()

        # Clear and backspace
        elif keysym == 'BackSpace':
            self.backspace()
        elif keysym == 'Delete' or keysym == 'Escape':
            self.clear()

        # Scientific functions (keyboard shortcuts)
        elif keysym == 's':  # sin
            self.scientific_function('sin')
        elif keysym == 'c':  # cos
            self.scientific_function('cos')
        elif keysym == 't':  # tan
            self.scientific_function('tan')
        elif keysym == 'l':  # log
            self.scientific_function('log')
        elif keysym == 'n':  # ln
            self.scientific_function('ln')
        elif keysym == 'r':  # sqrt
            self.scientific_function('sqrt')
        elif keysym == 'p':  # power
            self.scientific_function('power')
        elif keysym == 'f':  # factorial
            self.scientific_function('factorial')

        # Memory functions
        elif keysym == 'm' and event.state & 0x4:  # Ctrl+M for memory recall
            self.memory_recall()
        elif keysym == 'm' and event.state & 0x1:  # Shift+M for memory clear
            self.memory_clear()

        # Prevent default key behavior
        return "break"

    def show_initial_instructions(self):
        """Show initial keyboard instructions."""
        instructions = """
Welcome to the Scientific Calculator!

💡 Keyboard Shortcuts Available:
   • Numbers: 0-9
   • Operators: + - * /
   • Decimal: .
   • Equals: Enter
   • Clear: Delete/Esc | Backspace: Backspace
   • Functions: S(sin), C(cos), T(tan), L(log), N(ln)
   • Memory: Shift+M(clear), Ctrl+M(recall)
   • Help: Click 'Help' button or press F1

Tip: Click anywhere on the calculator to focus it for keyboard input.
        """
        messagebox.showinfo("Keyboard Shortcuts", instructions)

def main():
    """Main function to run the calculator."""
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()