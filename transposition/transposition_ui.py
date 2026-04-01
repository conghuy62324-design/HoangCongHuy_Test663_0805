import tkinter as tk
from tkinter import messagebox, ttk

from transposition_cipher import TranspositionCipher


class TranspositionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Transposition Cipher")
        self.root.geometry("760x620")
        self.root.minsize(680, 560)
        self.root.configure(bg="#f3f4f6")

        self.cipher = TranspositionCipher()
        self.status_var = tk.StringVar(value="San sang ma hoa hoac giai ma.")

        self.setup_ui()

    def setup_ui(self):
        main = tk.Frame(self.root, bg="#f3f4f6", padx=20, pady=20)
        main.pack(fill="both", expand=True)
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(3, weight=1)
        main.grid_rowconfigure(5, weight=1)

        tk.Label(
            main,
            text="Transposition Cipher",
            font=("Arial", 20, "bold"),
            bg="#f3f4f6",
            fg="#111827",
        ).grid(row=0, column=0, sticky="w")

        tk.Label(
            main,
            text="Nhap van ban va key de thuc hien ma hoa hoac giai ma.",
            font=("Arial", 10),
            bg="#f3f4f6",
            fg="#4b5563",
        ).grid(row=1, column=0, sticky="w", pady=(4, 16))

        control_frame = tk.Frame(main, bg="white", bd=1, relief="solid", padx=16, pady=14)
        control_frame.grid(row=2, column=0, sticky="ew")
        control_frame.grid_columnconfigure(1, weight=1)

        tk.Label(
            control_frame,
            text="Key",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#111827",
        ).grid(row=0, column=0, sticky="w")

        self.ent_key = ttk.Entry(control_frame, width=14)
        self.ent_key.grid(row=1, column=0, sticky="w", pady=(6, 0))

        button_frame = tk.Frame(control_frame, bg="white")
        button_frame.grid(row=0, column=1, rowspan=2, sticky="e")

        tk.Button(
            button_frame,
            text="Ma hoa",
            command=self.handle_encrypt,
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            width=14,
            pady=8,
        ).pack(side="left", padx=(0, 10))

        tk.Button(
            button_frame,
            text="Giai ma",
            command=self.handle_decrypt,
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="flat",
            width=14,
            pady=8,
        ).pack(side="left")

        input_frame = self.build_text_panel(main, row=3, title="Van ban dau vao", bg="white")
        self.txt_input = input_frame["text"]

        output_frame = self.build_text_panel(main, row=5, title="Ket qua", bg="white")
        self.txt_output = output_frame["text"]

        middle_actions = tk.Frame(main, bg="#f3f4f6")
        middle_actions.grid(row=4, column=0, sticky="ew", pady=12)

        tk.Button(
            middle_actions,
            text="Dua ket qua sang dau vao",
            command=self.move_output_to_input,
            bg="#e5e7eb",
            fg="#111827",
            relief="flat",
            padx=10,
            pady=6,
        ).pack(side="left")

        tk.Button(
            middle_actions,
            text="Sao chep ket qua",
            command=self.copy_result,
            bg="#e5e7eb",
            fg="#111827",
            relief="flat",
            padx=10,
            pady=6,
        ).pack(side="left", padx=10)

        tk.Button(
            middle_actions,
            text="Xoa tat ca",
            command=self.clear_all,
            bg="#ef4444",
            fg="white",
            activebackground="#dc2626",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=6,
        ).pack(side="right")

        status_bar = tk.Label(
            main,
            textvariable=self.status_var,
            font=("Arial", 9),
            bg="#f3f4f6",
            fg="#4b5563",
            anchor="w",
        )
        status_bar.grid(row=6, column=0, sticky="ew", pady=(12, 0))

    def build_text_panel(self, parent, row, title, bg):
        frame = tk.Frame(parent, bg=bg, bd=1, relief="solid", padx=12, pady=12)
        frame.grid(row=row, column=0, sticky="nsew")
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)

        tk.Label(
            frame,
            text=title,
            font=("Arial", 10, "bold"),
            bg=bg,
            fg="#111827",
        ).grid(row=0, column=0, sticky="w", pady=(0, 8))

        text_frame = tk.Frame(frame, bg=bg)
        text_frame.grid(row=1, column=0, sticky="nsew")
        text_frame.grid_columnconfigure(0, weight=1)
        text_frame.grid_rowconfigure(0, weight=1)

        text_widget = tk.Text(
            text_frame,
            wrap="word",
            font=("Consolas", 11),
            height=9,
            bd=1,
            relief="solid",
        )
        text_widget.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=text_widget.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        text_widget.configure(yscrollcommand=scrollbar.set)

        return {"frame": frame, "text": text_widget}

    def get_data(self):
        text = self.txt_input.get("1.0", tk.END).strip()
        key_str = self.ent_key.get().strip()

        if not text:
            messagebox.showwarning("Thieu du lieu", "Vui long nhap van ban can xu ly.")
            return None, None

        try:
            key = int(key_str)
            if key <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Key khong hop le", "Key phai la so nguyen duong.")
            return None, None

        return text, key

    def handle_encrypt(self):
        text, key = self.get_data()
        if text is None:
            return

        self.show_result(self.cipher.encrypt(text, key))
        self.status_var.set("Da ma hoa van ban.")

    def handle_decrypt(self):
        text, key = self.get_data()
        if text is None:
            return

        self.show_result(self.cipher.decrypt(text, key))
        self.status_var.set("Da giai ma van ban.")

    def show_result(self, result):
        self.txt_output.delete("1.0", tk.END)
        self.txt_output.insert("1.0", result)

    def move_output_to_input(self):
        result = self.txt_output.get("1.0", tk.END).strip()
        if not result:
            messagebox.showinfo("Chua co ket qua", "Khong co noi dung de chuyen.")
            return

        self.txt_input.delete("1.0", tk.END)
        self.txt_input.insert("1.0", result)
        self.status_var.set("Da chuyen ket qua sang o dau vao.")

    def copy_result(self):
        result = self.txt_output.get("1.0", tk.END).strip()
        if not result:
            messagebox.showinfo("Chua co ket qua", "Khong co noi dung de sao chep.")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.status_var.set("Da sao chep ket qua.")

    def clear_all(self):
        self.txt_input.delete("1.0", tk.END)
        self.txt_output.delete("1.0", tk.END)
        self.ent_key.delete(0, tk.END)
        self.status_var.set("Da xoa toan bo du lieu.")


if __name__ == "__main__":
    root = tk.Tk()
    app = TranspositionApp(root)
    root.mainloop()
