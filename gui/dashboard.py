
import tkinter as tk
from tkinter import ttk, messagebox
from core.process_manager import get_process_list, get_process_details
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

    # Header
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
        search_frame.pack(fill="x", padx=20, pady=(15, 0))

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

        # Double click to view details
        self.table.bind(
            "<Double-1>",
            self.show_process_details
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
            self.search_process()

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

    # Search Processes
    def search_process(self, event=None):

        query = self.search_entry.get().strip().lower()

        filtered_processes = [
            process for process in self.all_processes
            if query in str(process.get("name", "")).lower()
            or query in str(process.get("pid", ""))
        ]

        self.display_processes(filtered_processes)

    # Clear Search
    def clear_search(self):

        self.search_entry.delete(0, tk.END)
        self.display_processes(self.all_processes)

    # Show Process Details
    def show_process_details(self, event=None):

        selected_item = self.table.selection()

        if not selected_item:
            messagebox.showwarning(
                "Selection Required",
                "Please select a process first."
            )
            return

        values = self.table.item(
            selected_item[0],
            "values"
        )

        pid = int(values[0])

        details = get_process_details(pid)

        if details is None:
            messagebox.showerror(
                "Process Error",
                "Process is no longer available or access is denied."
            )
            return

        details_window = tk.Toplevel(self.root)
        details_window.title("Process Details")
        details_window.geometry("500x450")
        details_window.configure(bg="#f4f6f9")

        tk.Label(
            details_window,
            text="Process Details",
            font=("Arial", 18, "bold"),
            bg="#1e293b",
            fg="white",
            pady=15
        ).pack(fill="x")

        parent_name = details.get("parent") or "N/A"

        information = [
            ("Process ID (PID)", details.get("pid")),
            ("Process Name", details.get("name")),
            ("Status", details.get("status")),
            ("Parent PID", details.get("ppid")),
            ("Parent Process", parent_name)
        ]

        for label, value in information:

            row = tk.Frame(
                details_window,
                bg="white",
                padx=15,
                pady=10
            )
            row.pack(fill="x", padx=15, pady=4)

            tk.Label(
                row,
                text=label,
                font=("Arial", 10, "bold"),
                bg="white"
            ).pack(side="left")

            tk.Label(
                row,
                text=str(value),
                font=("Arial", 10),
                bg="white"
            ).pack(side="right")

        # Child Processes
        tk.Label(
            details_window,
            text="Child Processes",
            font=("Arial", 12, "bold"),
            bg="#f4f6f9"
        ).pack(pady=10)

        children = details.get("children", [])

        if children:
            for child in children:
                tk.Label(
                    details_window,
                    text=f"PID: {child['pid']} | Name: {child['name']}",
                    bg="#f4f6f9",
                    font=("Arial", 10)
                ).pack()
        else:
            tk.Label(
                details_window,
                text="No child processes found.",
                bg="#f4f6f9"
            ).pack()

