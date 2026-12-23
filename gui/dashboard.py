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

        self.all_processes = []

        self.create_header()
        self.create_search_bar()
        self.create_process_table()
        self.load_processes()

    def create_header(self):
        header = tk.Frame(
            self.root,
            bg="#1e293b",
            height=90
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
        title.pack(pady=10)

        self.refresh_button = tk.Button(
            header,
            text="Refresh Processes",
            command=self.load_processes,
            font=("Arial", 10, "bold"),
            bg="#2563eb",
            fg="white",
            padx=15,
            pady=6,
            cursor="hand2"
        )
        self.refresh_button.pack()

    # Search Bar
    def create_search_bar(self):

        search_frame = tk.Frame(
            self.root,
            bg="#f4f6f9"
        )
        search_frame.pack(
            fill="x",
            padx=20,
            pady=(15, 0)
        )

        tk.Label(
            search_frame,
            text="Search Process:",
            font=("Arial", 11, "bold"),
            bg="#f4f6f9"
        ).pack(side="left", padx=(0, 10))

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 11),
            width=30
        )
        self.search_entry.pack(side="left")

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_process
        )

        tk.Button(
            search_frame,
            text="Clear",
            command=self.clear_search,
            bg="#64748b",
            fg="white",
            padx=12,
            cursor="hand2"
        ).pack(side="left", padx=10)

    # Process Table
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

    # Load Processes
    def load_processes(self):

        try:
            self.all_processes = get_process_list()

            self.display_processes(self.all_processes)

        except Exception as error:
            self.status_label.config(
                text="Unable to load processes."
            )
            print("Refresh Error:", error)

    # Display Processes
    def display_processes(self, processes):

        for item in self.table.get_children():
            self.table.delete(item)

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

        self.status_label.config(
            text=f"Processes Displayed: {len(processes)}"
        )

        self.root.title(
            f"Process Management System - {len(processes)} Processes"
        )

    # Search by PID or Name
    def search_process(self, event=None):

        query = self.search_entry.get().strip().lower()

        if not query:
            self.display_processes(self.all_processes)
            return

        filtered_processes = []

        for process in self.all_processes:

            name = str(process.get("name", "")).lower()
            pid = str(process.get("pid", ""))

            if query in name or query in pid:
                filtered_processes.append(process)

        self.display_processes(filtered_processes)

    # Clear Search
    def clear_search(self):

        self.search_entry.delete(0, tk.END)
        self.display_processes(self.all_processes)
