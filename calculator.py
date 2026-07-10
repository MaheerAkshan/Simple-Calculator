import tkinter as tk
from tkinter import ttk, messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.current_input = ""
        self.history = []
        
        # Create main calculator frame
        self.create_calculator_frame()
        
        # Initially hide the output frame
        self.output_frame_visible = False
        
    def create_calculator_frame(self):
        """Create the main calculator interface"""
        self.calculator_frame = tk.Frame(self.root)
        self.calculator_frame.pack(fill=tk.BOTH, expand=True)
        
        # Display
        self.display_var = tk.StringVar()
        self.display = tk.Entry(
            self.calculator_frame,
            textvariable=self.display_var,
            font=('Arial', 24),
            bd=10,
            insertwidth=2,
            width=14,
            borderwidth=4,
            justify='right'
        )
        self.display.grid(row=0, column=0, columnspan=4, pady=10)
        
        # Button layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
            ('C', 5, 0), ('⌫', 5, 1), ('History', 5, 2), ('Output', 5, 3)
        ]
        
        # Create buttons
        for (text, row, col) in buttons:
            if text == '=':
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=20,
                    pady=20,
                    command=self.calculate,
                    bg='light blue'
                )
            elif text == 'C':
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=20,
                    pady=20,
                    command=self.clear,
                    bg='orange'
                )
            elif text == '⌫':
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=20,
                    pady=20,
                    command=self.backspace,
                    bg='orange'
                )
            elif text == 'History':
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=15,
                    pady=20,
                    command=self.show_history,
                    bg='light green'
                )
            elif text == 'Output':
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=15,
                    pady=20,
                    command=self.toggle_output_frame,
                    bg='light green'
                )
            else:
                btn = tk.Button(
                    self.calculator_frame,
                    text=text,
                    padx=20,
                    pady=20,
                    command=lambda t=text: self.add_to_display(t)
                )
            btn.grid(row=row, column=col, sticky="nsew")
        
        # Configure grid weights
        for i in range(6):
            self.calculator_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.calculator_frame.grid_columnconfigure(i, weight=1)
    
    def create_output_frame(self):
        """Create the output landing page frame"""
        self.output_frame = tk.Frame(self.root)
        
        # Title
        title_label = tk.Label(
            self.output_frame,
            text="Calculator Output",
            font=('Arial', 20, 'bold'),
            pady=20
        )
        title_label.pack()
        
        # Recent calculations
        recent_label = tk.Label(
            self.output_frame,
            text="Recent Calculations:",
            font=('Arial', 14),
            anchor='w'
        )
        recent_label.pack(fill=tk.X, padx=20, pady=(10, 0))
        
        self.recent_calcs_text = tk.Text(
            self.output_frame,
            height=10,
            width=40,
            font=('Arial', 12),
            wrap=tk.WORD
        )
        self.recent_calcs_text.pack(padx=20, pady=10)
        self.recent_calcs_text.config(state=tk.DISABLED)
        
        # Back button
        back_button = tk.Button(
            self.output_frame,
            text="Back to Calculator",
            command=self.toggle_output_frame,
            font=('Arial', 12),
            bg='light gray',
            padx=10,
            pady=5
        )
        back_button.pack(pady=20)
        
        # Update the recent calculations display
        self.update_recent_calculations()
    
    def toggle_output_frame(self):
        """Toggle between calculator and output frames"""
        if self.output_frame_visible:
            self.output_frame.pack_forget()
            self.calculator_frame.pack(fill=tk.BOTH, expand=True)
            self.output_frame_visible = False
        else:
            if not hasattr(self, 'output_frame'):
                self.create_output_frame()
            self.calculator_frame.pack_forget()
            self.output_frame.pack(fill=tk.BOTH, expand=True)
            self.update_recent_calculations()
            self.output_frame_visible = True
    
    def add_to_display(self, value):
        """Add a value to the display"""
        self.current_input += str(value)
        self.display_var.set(self.current_input)
    
    def clear(self):
        """Clear the display"""
        self.current_input = ""
        self.display_var.set("")
    
    def backspace(self):
        """Remove the last character from the display"""
        self.current_input = self.current_input[:-1]
        self.display_var.set(self.current_input)
    
    def calculate(self):
        """Evaluate the expression in the display"""
        try:
            result = eval(self.current_input)
            calculation = f"{self.current_input} = {result}"
            self.history.append(calculation)
            if len(self.history) > 10:  # Keep only last 10 calculations
                self.history.pop(0)
            self.display_var.set(result)
            self.current_input = str(result)
        except Exception as e:
            messagebox.showerror("Error", "Invalid Calculation")
            self.clear()
    
    def show_history(self):
        """Show calculation history in a messagebox"""
        if not self.history:
            messagebox.showinfo("History", "No calculations yet!")
        else:
            history_text = "\n".join(self.history[::-1])  # Show most recent first
            messagebox.showinfo("Calculation History", history_text)
    
    def update_recent_calculations(self):
        """Update the recent calculations display in the output frame"""
        if hasattr(self, 'recent_calcs_text'):
            self.recent_calcs_text.config(state=tk.NORMAL)
            self.recent_calcs_text.delete(1.0, tk.END)
            if self.history:
                for calc in reversed(self.history):
                    self.recent_calcs_text.insert(tk.END, calc + "\n\n")
            else:
                self.recent_calcs_text.insert(tk.END, "No calculations yet!")
            self.recent_calcs_text.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()