
import tkinter as tk
from tkinter import ttk

from core.process_manager import get_process_list

class Dashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("Process Management System")
        self.root.geometry("1000x600")
        self.root.configure(bg="#f4f6f9")

        self.create_header()
        self.create_process_table()
        self.load_processes()

    def create_header(self):
        header = tk.Frame(
            self.root,
            bg="#1e293b",
            height=70
        )
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="Process Management System",
            font=("Arial", 20, "bold"),
            bg="#1e293b",
            fg="white"
        )
        title.pack(pady=18)

    def create_process_table(self):
        columns = ("PID", "Name", "Status", "PPID")

        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=200)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

    def load_processes(self):
        processes = get_process_list()

        for process in processes:
            self.table.insert(
                "",
                "end",
                values=(
                    process.get("pid"),
                    process.get("name"),
                    process.get("status"),
                    process.get("ppid", "N/A")
                )
            )
