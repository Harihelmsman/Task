import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, END


class LoadFileGUI:
    def __init__(self):
        self.root = ttk.Window(themename="litera")   # Clean light theme, very close to the beige panel in the image
        self.root.title("File Loader Tool")
        self.root.geometry("700x520")
        self.root.resizable(False, False)

        # Main container (matches the rounded beige panel look)
        main = ttk.Frame(self.root, padding=25)
        main.pack(fill=BOTH, expand=True)

        # ====================== SOURCE ======================
        ttk.Label(main, text="Source:", font=("Helvetica", 10)).grid(
            row=0, column=0, sticky=W, pady=8
        )
        self.source_entry = ttk.Entry(main, width=55)
        self.source_entry.grid(row=0, column=1, columnspan=2, pady=8, sticky=EW, padx=(12, 0))

        # ====================== DEST ======================
        ttk.Label(main, text="Dest:", font=("Helvetica", 10)).grid(
            row=1, column=0, sticky=W, pady=8
        )
        self.dest_entry = ttk.Entry(main, width=55)
        self.dest_entry.grid(row=1, column=1, columnspan=2, pady=8, sticky=EW, padx=(12, 0))

        # ====================== LOADFILE ======================
        ttk.Label(main, text="Loadfile", font=("Helvetica", 10)).grid(
            row=2, column=0, sticky=W, pady=(15, 8)
        )
        add_btn = ttk.Button(
            main, text="Add new", bootstyle=WARNING, width=12, command=self.add_new_file
        )
        add_btn.grid(row=2, column=1, sticky=W, padx=12, pady=(15, 8))

        self.load_entry = ttk.Entry(main, width=35)
        self.load_entry.grid(row=2, column=2, pady=(15, 8), sticky=E)

        # ====================== EMPLOYEE LIST (white panel) ======================
        list_frame = ttk.LabelFrame(main, text="", padding=12, bootstyle="light")
        list_frame.grid(row=3, column=0, columnspan=3, pady=15, sticky=EW)

        self.check_vars = []
        self.value_entries = []
        employees = ["emp_1", "emp_2", "emp_3", "emp_4"]

        for i, emp in enumerate(employees):
            # emp label
            ttk.Label(list_frame, text=emp, font=("Helvetica", 10)).grid(
                row=i, column=0, sticky=W, padx=(5, 10), pady=6
            )

            # Checkbox (exactly as in the image – emp_1 & emp_2 pre-checked)
            var = ttk.IntVar(value=1 if i < 2 else 0)
            self.check_vars.append(var)
            cb = ttk.Checkbutton(list_frame, variable=var)   # standard square checkbox
            cb.grid(row=i, column=1, padx=15, pady=6)

            # Value entry
            entry = ttk.Entry(list_frame, width=18, bootstyle="light")
            entry.grid(row=i, column=2, padx=5, pady=6)
            self.value_entries.append(entry)

        # ====================== EQUAL / CUSTOM RADIO ======================
        mode_frame = ttk.Frame(main)
        mode_frame.grid(row=4, column=0, columnspan=3, sticky=W, pady=8)

        self.mode = ttk.StringVar(value="equal")

        ttk.Radiobutton(
            mode_frame, text="equal", variable=self.mode, value="equal", bootstyle="primary"
        ).pack(side=LEFT, padx=(5, 30))
        ttk.Radiobutton(
            mode_frame, text="custom", variable=self.mode, value="custom", bootstyle="primary"
        ).pack(side=LEFT)

        # ====================== BUTTONS ======================
        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=5, column=0, columnspan=3, pady=20)

        ttk.Button(
            btn_frame, text="Clear All", bootstyle="warning-outline", command=self.clear_all
        ).pack(side=LEFT, padx=(0, 12))
        ttk.Button(
            btn_frame, text="Create", bootstyle="warning", width=12, command=self.create_action
        ).pack(side=LEFT)

        # ====================== PROGRESS ======================
        ttk.Label(main, text="Progress", font=("Helvetica", 10)).grid(
            row=6, column=0, sticky=W, pady=(5, 8)
        )
        self.progressbar = ttk.Progressbar(
            main, mode="determinate", bootstyle="info", length=520
        )
        self.progressbar.grid(row=7, column=0, columnspan=3, sticky=EW, pady=5)

        # Make the layout expand nicely
        main.columnconfigure(1, weight=1)
        main.columnconfigure(2, weight=1)

    def add_new_file(self):
        """Open file dialog when "Add new" is clicked (functional)."""
        file = filedialog.askopenfilename(
            title="Select Load File",
            filetypes=[("All files", "*.*"), ("CSV files", "*.csv"), ("Text files", "*.txt")]
        )
        if file:
            self.load_entry.delete(0, END)
            self.load_entry.insert(0, file.split("/")[-1])

    def clear_all(self):
        """Clear everything (matches Clear All button)."""
        for e in (self.source_entry, self.dest_entry, self.load_entry):
            e.delete(0, END)
        for var in self.check_vars:
            var.set(0)
        for e in self.value_entries:
            e.delete(0, END)
        self.progressbar["value"] = 0

    def create_action(self):
        """Simulate the Create action with nice progress bar (matches image intent)."""
        self.progressbar["value"] = 0
        self.root.update_idletasks()

        # You can replace this with real logic
        print(f"Create clicked → Mode: {self.mode.get()}")
        print("Selected employees:", [i+1 for i, v in enumerate(self.check_vars) if v.get() == 1])

        for i in range(0, 101, 5):
            self.progressbar["value"] = i
            self.root.update_idletasks()
            self.root.after(30)


if __name__ == "__main__":
    app = LoadFileGUI()
    app.root.mainloop()
