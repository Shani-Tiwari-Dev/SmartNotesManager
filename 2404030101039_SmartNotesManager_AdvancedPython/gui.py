import tkinter as tk
from tkinter import messagebox, simpledialog
from storage import load_notes, save_notes
from note import Note
from encryption import encrypt, decrypt

class SmartNotesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Notes Manager")
        self.root.geometry("700x500")
        self.notes = load_notes()
        self.build_ui()

    def build_ui(self):
        # Left Panel - Note List
        self.listbox = tk.Listbox(self.root, width=30, font=("Arial", 12))
        self.listbox.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        self.listbox.bind("<<ListboxSelect>>", self.display_note)
        self.refresh_list()

        # Right Panel
        right = tk.Frame(self.root)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(right, text="Title:").grid(row=0, column=0, sticky="w")
        self.title_entry = tk.Entry(right, width=40)
        self.title_entry.grid(row=0, column=1, pady=5)

        tk.Label(right, text="Tags:").grid(row=1, column=0, sticky="w")
        self.tags_entry = tk.Entry(right, width=40)
        self.tags_entry.grid(row=1, column=1, pady=5)

        tk.Label(right, text="Content:").grid(row=2, column=0, sticky="nw")
        self.content_text = tk.Text(right, width=40, height=15)
        self.content_text.grid(row=2, column=1, pady=5)

        # Buttons
        btn_frame = tk.Frame(right)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)

        tk.Button(btn_frame, text="Add Note", bg="green", fg="white",
                  command=self.add_note).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Save Edit", bg="blue", fg="white",
                  command=self.save_edit).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete", bg="red", fg="white",
                  command=self.delete_note).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Encrypt", bg="purple", fg="white",
                  command=self.toggle_encrypt).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Search", command=self.search_note).pack(side=tk.LEFT, padx=5)

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for note in self.notes:
            label = f"🔒 {note.title}" if note.encrypted else note.title
            self.listbox.insert(tk.END, label)

    def display_note(self, event):
        idx = self.listbox.curselection()
        if not idx:
            return
        note = self.notes[idx[0]]
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, note.title)
        self.tags_entry.delete(0, tk.END)
        self.tags_entry.insert(0, ", ".join(note.tags))
        self.content_text.delete("1.0", tk.END)
        content = decrypt(note.content) if note.encrypted else note.content
        self.content_text.insert("1.0", content)

    def add_note(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        tags = [t.strip() for t in self.tags_entry.get().split(",")]
        if not title:
            messagebox.showwarning("Warning", "Title cannot be empty!")
            return
        self.notes.append(Note(title, content, tags))
        save_notes(self.notes)
        self.refresh_list()
        messagebox.showinfo("Success", "Note added!")

    def save_edit(self):
        idx = self.listbox.curselection()
        if not idx:
            messagebox.showwarning("Warning", "Select a note to edit!")
            return
        note = self.notes[idx[0]]
        note.title = self.title_entry.get().strip()
        note.tags = [t.strip() for t in self.tags_entry.get().split(",")]
        note.content = self.content_text.get("1.0", tk.END).strip()
        save_notes(self.notes)
        self.refresh_list()
        messagebox.showinfo("Success", "Note updated!")

    def delete_note(self):
        idx = self.listbox.curselection()
        if not idx:
            messagebox.showwarning("Warning", "Select a note to delete!")
            return
        self.notes.pop(idx[0])
        save_notes(self.notes)
        self.refresh_list()

    def toggle_encrypt(self):
        idx = self.listbox.curselection()
        if not idx:
            return
        note = self.notes[idx[0]]
        if note.encrypted:
            note.content = decrypt(note.content)
            note.encrypted = False
        else:
            note.content = encrypt(note.content)
            note.encrypted = True
        save_notes(self.notes)
        self.refresh_list()

    def search_note(self):
        keyword = simpledialog.askstring("Search", "Enter title or tag:")
        if not keyword:
            return
        results = [n for n in self.notes
                   if keyword.lower() in n.title.lower()
                   or keyword.lower() in [t.lower() for t in n.tags]]
        if results:
            messagebox.showinfo("Results", "\n".join([n.title for n in results]))
        else:
            messagebox.showinfo("Results", "No notes found.")