import os
import re
import shutil
import requests
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
import webbrowser
import sys

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

APP_NAME = "Task Wizard Pro"

class TaskWizardPro:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("900x680")
        self.root.minsize(900, 680)
        self.root.configure(bg="#1f2937")

        self.source_folder = tk.StringVar()
        self.email_file = tk.StringVar()
        self.url_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Ready.")
        self.email_results = []
        self.web_title = ""

        self.build_style()
        self.build_ui()

    def build_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background="#1f2937", borderwidth=0)
        style.configure("TNotebook.Tab", background="#374151", foreground="white", padding=(16, 8))
        style.map("TNotebook.Tab", background=[("selected", "#2563eb")], foreground=[("selected", "white")])
        style.configure("TFrame", background="#1f2937")
        style.configure("TLabel", background="#1f2937", foreground="white", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground="#f9fafb", background="#1f2937")
        style.configure("Sub.TLabel", font=("Segoe UI", 10), foreground="#d1d5db", background="#1f2937")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=8)

    def build_ui(self):
        header = tk.Frame(self.root, bg="#111827", height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text="Task Wizard Pro", font=("Segoe UI", 22, "bold"), bg="#111827", fg="#ffffff").pack(anchor="w", padx=20, pady=(12, 0))
        tk.Label(header, text="A friendly automation suite for files, emails, and webpage titles", font=("Segoe UI", 10), bg="#111827", fg="#cbd5e1").pack(anchor="w", padx=20, pady=(4, 0))

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=14, pady=14)

        self.move_tab = ttk.Frame(self.notebook)
        self.email_tab = ttk.Frame(self.notebook)
        self.web_tab = ttk.Frame(self.notebook)
        self.about_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.move_tab, text="Move JPGs")
        self.notebook.add(self.email_tab, text="Extract Emails")
        self.notebook.add(self.web_tab, text="Scrape Title")
        self.notebook.add(self.about_tab, text="About")

        self.build_move_tab()
        self.build_email_tab()
        self.build_web_tab()
        self.build_about_tab()

        footer = tk.Frame(self.root, bg="#111827")
        footer.pack(fill="x", side="bottom")
        tk.Label(footer, textvariable=self.status_var, bg="#111827", fg="#93c5fd", font=("Segoe UI", 10)).pack(side="left", padx=12, pady=8)
        tk.Button(footer, text="Clear Output", command=self.clear_all_outputs, bg="#374151", fg="white", relief="flat", padx=12, pady=5).pack(side="right", padx=10, pady=8)

    def make_output_box(self, parent):
        frame = tk.Frame(parent, bg="#1f2937")
        frame.pack(fill="both", expand=True, padx=16, pady=(10, 16))
        tk.Label(frame, text="Output", font=("Segoe UI", 11, "bold"), bg="#1f2937", fg="#e5e7eb").pack(anchor="w", pady=(0, 6))
        text = tk.Text(frame, height=14, wrap="word", bg="#0f172a", fg="#e5e7eb", insertbackground="white", relief="flat", font=("Consolas", 10))
        text.pack(fill="both", expand=True)
        return text

    def clear_all_outputs(self):
        for box in [self.move_output, self.email_output, self.web_output]:
            box.delete("1.0", "end")
        self.status_var.set("Output cleared.")

    def append_output(self, box, message):
        box.insert("end", message + "\n")
        box.see("end")

    def build_move_tab(self):
        container = ttk.Frame(self.move_tab)
        container.pack(fill="both", expand=True, padx=16, pady=16)

        ttk.Label(container, text="Move all .jpg files to a new folder", style="Header.TLabel").pack(anchor="w")
        ttk.Label(container, text="Select a source folder. The app will create an Images folder and move all JPG files into it.", style="Sub.TLabel").pack(anchor="w", pady=(4, 14))

        row = tk.Frame(container, bg="#1f2937")
        row.pack(fill="x", pady=8)
        tk.Label(row, text="Source Folder:", bg="#1f2937", fg="white").pack(side="left")
        tk.Entry(row, textvariable=self.source_folder, width=60, bg="#111827", fg="white", insertbackground="white", relief="flat").pack(side="left", padx=10)
        tk.Button(row, text="Browse", command=self.browse_source_folder, bg="#2563eb", fg="white", relief="flat").pack(side="left")

        btn_row = tk.Frame(container, bg="#1f2937")
        btn_row.pack(fill="x", pady=10)
        tk.Button(btn_row, text="Move JPG Files", command=self.move_jpg_files, bg="#10b981", fg="white", relief="flat", padx=14).pack(side="left")
        tk.Button(btn_row, text="Open Images Folder", command=self.open_images_folder, bg="#374151", fg="white", relief="flat", padx=14).pack(side="left", padx=10)

        self.move_output = self.make_output_box(container)

    def build_email_tab(self):
        container = ttk.Frame(self.email_tab)
        container.pack(fill="both", expand=True, padx=16, pady=16)

        ttk.Label(container, text="Extract email addresses from a text file", style="Header.TLabel").pack(anchor="w")
        ttk.Label(container, text="Choose a .txt file, extract all email addresses, remove duplicates, and save them to a new file.", style="Sub.TLabel").pack(anchor="w", pady=(4, 14))

        row = tk.Frame(container, bg="#1f2937")
        row.pack(fill="x", pady=8)
        tk.Label(row, text="Text File:", bg="#1f2937", fg="white").pack(side="left")
        tk.Entry(row, textvariable=self.email_file, width=60, bg="#111827", fg="white", insertbackground="white", relief="flat").pack(side="left", padx=10)
        tk.Button(row, text="Browse", command=self.browse_email_file, bg="#2563eb", fg="white", relief="flat").pack(side="left")

        btn_row = tk.Frame(container, bg="#1f2937")
        btn_row.pack(fill="x", pady=10)
        tk.Button(btn_row, text="Extract Emails", command=self.extract_emails, bg="#10b981", fg="white", relief="flat", padx=14).pack(side="left")
        tk.Button(btn_row, text="Save Results Again", command=self.save_emails_result, bg="#374151", fg="white", relief="flat", padx=14).pack(side="left", padx=10)

        self.email_output = self.make_output_box(container)

    def build_web_tab(self):
        container = ttk.Frame(self.web_tab)
        container.pack(fill="both", expand=True, padx=16, pady=16)

        ttk.Label(container, text="Scrape a webpage title", style="Header.TLabel").pack(anchor="w")
        ttk.Label(container, text="Enter a website URL. The app fetches the title and saves it to a file.", style="Sub.TLabel").pack(anchor="w", pady=(4, 14))

        row = tk.Frame(container, bg="#1f2937")
        row.pack(fill="x", pady=8)
        tk.Label(row, text="Website URL:", bg="#1f2937", fg="white").pack(side="left")
        tk.Entry(row, textvariable=self.url_var, width=60, bg="#111827", fg="white", insertbackground="white", relief="flat").pack(side="left", padx=10)

        btn_row = tk.Frame(container, bg="#1f2937")
        btn_row.pack(fill="x", pady=10)
        tk.Button(btn_row, text="Fetch Title", command=self.fetch_title, bg="#10b981", fg="white", relief="flat", padx=14).pack(side="left")
        tk.Button(btn_row, text="Save Title to File", command=self.save_title, bg="#374151", fg="white", relief="flat", padx=14).pack(side="left", padx=10)

        self.web_output = self.make_output_box(container)

    def build_about_tab(self):
        container = ttk.Frame(self.about_tab)
        container.pack(fill="both", expand=True, padx=18, pady=18)

        ttk.Label(container, text="About Task Wizard Pro", style="Header.TLabel").pack(anchor="w")
        about_text = (
            "Task Wizard Pro is a beginner-friendly automation app built with Tkinter.\n\n"
            "It combines three practical tasks into one desktop tool:\n"
            "• Move JPG files into a new Images folder\n"
            "• Extract email addresses from text files\n"
            "• Scrape and save webpage titles\n\n"
            "This project demonstrates file handling, os, shutil, re, requests, and GUI development."
        )
        box = tk.Label(container, text=about_text, justify="left", bg="#111827", fg="#e5e7eb", padx=18, pady=18, font=("Segoe UI", 11), wraplength=760)
        box.pack(fill="both", expand=True, pady=10)

    def browse_source_folder(self):
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_folder.set(folder)
            self.status_var.set("Source folder selected.")
            self.append_output(self.move_output, f"Selected folder: {folder}")

    def browse_email_file(self):
        file_path = filedialog.askopenfilename(title="Select Text File", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if file_path:
            self.email_file.set(file_path)
            self.status_var.set("Text file selected.")
            self.append_output(self.email_output, f"Selected text file: {file_path}")

    def move_jpg_files(self):
        folder = self.source_folder.get().strip()
        if not folder or not os.path.isdir(folder):
            messagebox.showerror("Error", "Please select a valid source folder.")
            return

        images_folder = os.path.join(folder, "Images")
        os.makedirs(images_folder, exist_ok=True)

        moved = 0
        for filename in os.listdir(folder):
            src = os.path.join(folder, filename)
            if os.path.isfile(src) and filename.lower().endswith(".jpg"):
                dst = os.path.join(images_folder, filename)
                shutil.move(src, dst)
                moved += 1

        self.move_output.delete("1.0", "end")
        if moved:
            msg = f"Moved {moved} JPG file(s) to: {images_folder}"
            self.append_output(self.move_output, msg)
            self.status_var.set(msg)
            messagebox.showinfo("Success", msg)
        else:
            msg = "No JPG files found in the selected folder."
            self.append_output(self.move_output, msg)
            self.status_var.set(msg)
            messagebox.showinfo("Info", msg)

    def extract_emails(self):
        path = self.email_file.get().strip()
        if not path or not os.path.isfile(path):
            messagebox.showerror("Error", "Please select a valid .txt file.")
            return

        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
        found = sorted(set(re.findall(pattern, content)))

        self.email_results = found
        self.email_output.delete("1.0", "end")

        if found:
            output_file = self.default_email_output(path)
            with open(output_file, "w", encoding="utf-8") as f:
                f.write("\n".join(found))

            self.append_output(self.email_output, f"Found {len(found)} unique email(s).")
            self.append_output(self.email_output, f"Saved to: {output_file}")
            for email in found:
                self.append_output(self.email_output, email)
            self.status_var.set(f"Extracted {len(found)} email(s).")
            messagebox.showinfo("Success", f"Extracted {len(found)} email(s). Saved to {output_file}")
        else:
            self.append_output(self.email_output, "No email addresses found.")
            self.status_var.set("No emails found.")
            messagebox.showinfo("Info", "No email addresses found.")

    def default_email_output(self, input_path):
        base = os.path.splitext(os.path.basename(input_path))[0]
        folder = os.path.dirname(input_path)
        return os.path.join(folder, f"{base}_emails.txt")

    def save_emails_result(self):
        if not self.email_results:
            messagebox.showwarning("Warning", "No extracted emails to save yet.")
            return

        path = filedialog.asksaveasfilename(
            title="Save Emails",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(self.email_results))
            self.append_output(self.email_output, f"Saved emails to: {path}")
            self.status_var.set("Email results saved.")
            messagebox.showinfo("Success", "Email list saved successfully.")

    def fetch_title(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a webpage URL.")
            return

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        try:
            response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
            response.raise_for_status()
            html = response.text

            if BeautifulSoup:
                soup = BeautifulSoup(html, "html.parser")
                title_tag = soup.title
                title = title_tag.get_text(strip=True) if title_tag else "No title found"
            else:
                match = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
                title = re.sub(r"\s+", " ", match.group(1)).strip() if match else "No title found"

            self.web_title = title
            self.web_output.delete("1.0", "end")
            self.append_output(self.web_output, f"URL: {url}")
            self.append_output(self.web_output, f"Title: {title}")
            self.status_var.set("Webpage title fetched.")
            messagebox.showinfo("Success", f"Title fetched:\n{title}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not fetch title.\n\n{e}")
            self.status_var.set("Failed to fetch title.")

    def save_title(self):
        if not self.web_title:
            messagebox.showwarning("Warning", "No webpage title available. Fetch it first.")
            return

        path = filedialog.asksaveasfilename(
            title="Save Title",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(f"Saved on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"URL: {self.url_var.get().strip()}\n")
                f.write(f"Title: {self.web_title}\n")
            self.append_output(self.web_output, f"Saved title to: {path}")
            self.status_var.set("Title saved.")
            messagebox.showinfo("Success", "Webpage title saved successfully.")

    def open_images_folder(self):
        folder = self.source_folder.get().strip()
        if not folder:
            messagebox.showwarning("Warning", "Please select a source folder first.")
            return
        images_folder = os.path.join(folder, "Images")
        if not os.path.isdir(images_folder):
            messagebox.showinfo("Info", "Images folder does not exist yet.")
            return
        try:
            if sys.platform.startswith("win"):
                os.startfile(images_folder)
            elif sys.platform == "darwin":
                os.system(f'open "{images_folder}"')
            else:
                os.system(f'xdg-open "{images_folder}"')
        except Exception as e:
            messagebox.showerror("Error", f"Could not open folder.\n\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskWizardPro(root)
    root.mainloop()