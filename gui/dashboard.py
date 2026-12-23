import tkinter as tk
from tkinter import ttk

from core.process_manager import get_process_list
class Dashboard:

    def __init__(self, root):
        self.root = root

        self.root.title("Process Management System")
        self.root.geometry("1000x600")
        self.root.minsize(800, 450)
        self.root.configure(bg="#f4f6f9")

        self.create_header()
        self.create_process_table()
        self.load_processes()

    # Dashboard Header
    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1e293b",
            height=100
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="Process Management System",
            font=("Arial", 20, "bold"),
            bg="#1e293b",
            fg="white"
        )
        title.pack(pady=(12, 5))

        self.refresh_button = tk.Button(
            header,
            text="Refresh Processes",
            command=self.load_processes,
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            padx=15,
            pady=6,
            cursor="hand2",
            relief="flat"
        )
        self.refresh_button.pack()

    # Process Table
    def create_process_table(self):

        columns = ("PID", "Name", "Status", "PPID")

        table_frame = tk.Frame(
            self.root,
            bg="#f4f6f9"
        )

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
            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=200,
                anchor="center"
            )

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

        # Process count label
        self.status_label = tk.Label(
            self.root,
            text="Loading processes...",
            font=("Arial", 10),
            bg="#f4f6f9",
            fg="#475569"
        )

        self.status_label.pack(
            anchor="w",
            padx=25,
            pady=(0, 10)
        )

    # Load and Refresh Processes
    def load_processes(self):

        try:
            # Clear old records
            for item in self.table.get_children():
                self.table.delete(item)

            # Get updated process list
            processes = get_process_list()

            # Insert processes into table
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

            # Update process count
            count = len(processes)

            self.status_label.config(
                text=f"Total Processes Loaded: {count}"
            )

            self.root.title(
                f"Process Management System - {count} Processes"
            )

        except Exception as error:

            self.status_label.config(
                text="Unable to load processes."
            )

            print("Refresh Error:", error)
