import tkinter as tk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("计算器")
        self.resizable(False, False)
        self._build_ui()

    def _build_ui(self):
        self.display_var = tk.StringVar(value="0")
        display = tk.Entry(self, textvariable=self.display_var, font=("Arial", 24), justify="right", bd=5, relief="sunken")
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
            ("C", 5, 0), ("⌫", 5, 1),
        ]

        for (text, row, col) in buttons:
            btn = tk.Button(self, text=text, font=("Arial", 18), command=lambda t=text: self._on_button(t))
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.grid_columnconfigure(j, weight=1)

    def _on_button(self, key: str):
        current = self.display_var.get()
        if key == "=":
            try:
                # Evaluate the expression safely
                result = str(eval(current, {"__builtins__": None}, {}))
                self.display_var.set(result)
            except Exception:
                self.display_var.set("错误")
        elif key == "C":
            self.display_var.set("0")
        elif key == "⌫":
            if len(current) > 1:
                self.display_var.set(current[:-1])
            else:
                self.display_var.set("0")
        elif key in {"+", "-", "*", "/", "."}:
            if current == "0":
                self.display_var.set(key)
            else:
                self.display_var.set(current + key)
        else:
            # digits
            if current == "0":
                self.display_var.set(key)
            else:
                self.display_var.set(current + key)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
