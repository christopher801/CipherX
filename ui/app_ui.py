"""
CipherX GUI Application
Modern dark-themed interface for encryption/decryption operations
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
from datetime import datetime

from core.encryption import encrypt_text, decrypt_text, encrypt_file, decrypt_file
from core.hashing import check_password_strength
from utils.helpers import copy_to_clipboard, validate_input, setup_logger


class CipherXApp:
    """Main application class for CipherX"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CipherX 🔐")
        self.root.geometry("700x650")
        self.root.resizable(True, True)
        
        # Set dark theme colors
        self.bg_color = "#0f172a"
        self.fg_color = "#f1f5f9"
        self.accent_color = "#3b82f6"
        self.success_color = "#10b981"
        self.warning_color = "#f59e0b"
        self.error_color = "#ef4444"
        
        self.root.configure(bg=self.bg_color)
        
        # Setup logging
        self.logger = setup_logger()
        
        # Create GUI elements
        self.setup_ui()
        
        # Bind keyboard shortcuts
        self.setup_shortcuts()
        
        self.logger.info("CipherX application started")
    
    def setup_ui(self):
        """Create all GUI elements"""
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="CipherX 🔐",
            font=("Segoe UI", 24, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = tk.Label(
            main_frame,
            text="Professional Encryption Tool",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Password Frame
        password_frame = tk.Frame(main_frame, bg=self.bg_color)
        password_frame.pack(fill=tk.X, pady=(0, 10))
        
        password_label = tk.Label(
            password_frame,
            text="Password:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        password_label.pack(anchor=tk.W)
        
        self.password_entry = tk.Entry(
            password_frame,
            show="•",
            font=("Segoe UI", 11),
            bg="#1e293b",
            fg=self.fg_color,
            insertbackground=self.fg_color
        )
        self.password_entry.pack(fill=tk.X, pady=(5, 5))
        self.password_entry.bind('<KeyRelease>', self.on_password_change)
        
        # Password strength indicator
        self.strength_frame = tk.Frame(password_frame, bg=self.bg_color)
        self.strength_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.strength_label = tk.Label(
            self.strength_frame,
            text="Password strength: ",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.fg_color
        )
        self.strength_label.pack(side=tk.LEFT)
        
        self.strength_value = tk.Label(
            self.strength_frame,
            text="Not entered",
            font=("Segoe UI", 9, "bold"),
            bg=self.bg_color,
            fg="#64748b"
        )
        self.strength_value.pack(side=tk.LEFT)
        
        # Show/Hide password checkbox
        self.show_password_var = tk.BooleanVar()
        show_password_check = tk.Checkbutton(
            password_frame,
            text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password_visibility,
            bg=self.bg_color,
            fg=self.fg_color,
            selectcolor=self.bg_color
        )
        show_password_check.pack(anchor=tk.W)
        
        # Input Frame
        input_frame = tk.Frame(main_frame, bg=self.bg_color)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        input_label = tk.Label(
            input_frame,
            text="Input:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        input_label.pack(anchor=tk.W)
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=6,
            font=("Consolas", 10),
            bg="#1e293b",
            fg=self.fg_color,
            insertbackground=self.fg_color
        )
        self.input_text.pack(fill=tk.BOTH, expand=True, pady=(5, 5))
        
        # Buttons Frame
        buttons_frame = tk.Frame(main_frame, bg=self.bg_color)
        buttons_frame.pack(fill=tk.X, pady=10)
        
        # Row 1 buttons
        row1_frame = tk.Frame(buttons_frame, bg=self.bg_color)
        row1_frame.pack(fill=tk.X, pady=(0, 5))
        
        self.encrypt_text_btn = tk.Button(
            row1_frame,
            text="🔒 Encrypt Text",
            command=self.encrypt_text_action,
            bg="#10b981",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.encrypt_text_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.decrypt_text_btn = tk.Button(
            row1_frame,
            text="🔓 Decrypt Text",
            command=self.decrypt_text_action,
            bg="#f59e0b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.decrypt_text_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_btn = tk.Button(
            row1_frame,
            text="🗑️ Clear",
            command=self.clear_fields,
            bg="#64748b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.copy_btn = tk.Button(
            row1_frame,
            text="📋 Copy Output",
            command=self.copy_output,
            bg="#3b82f6",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.copy_btn.pack(side=tk.LEFT, padx=5)
        
        # Row 2 buttons
        row2_frame = tk.Frame(buttons_frame, bg=self.bg_color)
        row2_frame.pack(fill=tk.X)
        
        self.encrypt_file_btn = tk.Button(
            row2_frame,
            text="📁 Encrypt File",
            command=self.encrypt_file_action,
            bg="#10b981",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.encrypt_file_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.decrypt_file_btn = tk.Button(
            row2_frame,
            text="📂 Decrypt File",
            command=self.decrypt_file_action,
            bg="#f59e0b",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.decrypt_file_btn.pack(side=tk.LEFT, padx=5)
        
        self.save_output_btn = tk.Button(
            row2_frame,
            text="💾 Save Output",
            command=self.save_output,
            bg="#8b5cf6",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=5,
            cursor="hand2"
        )
        self.save_output_btn.pack(side=tk.LEFT, padx=5)
        
        # Output Frame
        output_frame = tk.Frame(main_frame, bg=self.bg_color)
        output_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        output_label = tk.Label(
            output_frame,
            text="Output:",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        output_label.pack(anchor=tk.W)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            height=6,
            font=("Consolas", 10),
            bg="#1e293b",
            fg=self.fg_color,
            insertbackground=self.fg_color
        )
        self.output_text.pack(fill=tk.BOTH, expand=True, pady=(5, 5))
        
        # Status Bar
        self.status_label = tk.Label(
            main_frame,
            text="Ready",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg="#94a3b8",
            anchor=tk.W
        )
        self.status_label.pack(fill=tk.X, pady=(5, 0))
    
    def setup_shortcuts(self):
        """Setup keyboard shortcuts"""
        self.root.bind('<Control-c>', lambda e: self.copy_output())
        self.root.bind('<Control-l>', lambda e: self.clear_fields())
    
    def toggle_password_visibility(self):
        """Toggle password visibility"""
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="•")
    
    def on_password_change(self, event=None):
        """Update password strength indicator when password changes"""
        password = self.password_entry.get()
        if password:
            strength = check_password_strength(password)
            self.strength_value.config(
                text=strength['strength'],
                fg=strength['color']
            )
        else:
            self.strength_value.config(
                text="Not entered",
                fg="#64748b"
            )
    
    def update_status(self, message, is_error=False):
        """Update status bar with message"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        status_text = f"[{timestamp}] {message}"
        self.status_label.config(
            text=status_text,
            fg=self.error_color if is_error else "#94a3b8"
        )
        
        if is_error:
            self.logger.error(message)
        else:
            self.logger.info(message)
    
    def clear_fields(self):
        """Clear all input and output fields"""
        self.input_text.delete(1.0, tk.END)
        self.output_text.delete(1.0, tk.END)
        self.password_entry.delete(0, tk.END)
        self.update_status("Fields cleared")
    
    def copy_output(self):
        """Copy output text to clipboard"""
        output = self.output_text.get(1.0, tk.END).strip()
        if output:
            copy_to_clipboard(self.root, output)
            self.update_status("Output copied to clipboard")
        else:
            self.update_status("Nothing to copy", is_error=True)
    
    def save_output(self):
        """Save output text to file"""
        output = self.output_text.get(1.0, tk.END).strip()
        if not output:
            self.update_status("No output to save", is_error=True)
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(output)
                self.update_status(f"Output saved to {file_path}")
            except Exception as e:
                self.update_status(f"Failed to save file: {str(e)}", is_error=True)
    
    def encrypt_text_action(self):
        """Handle text encryption"""
        text = self.input_text.get(1.0, tk.END).strip()
        password = self.password_entry.get()
        
        if not text or not password:
            self.update_status("Please enter both text and password", is_error=True)
            return
        
        try:
            encrypted = encrypt_text(text, password)
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, encrypted)
            self.update_status("Text encrypted successfully")
        except Exception as e:
            self.update_status(str(e), is_error=True)
    
    def decrypt_text_action(self):
        """Handle text decryption"""
        encrypted_text = self.input_text.get(1.0, tk.END).strip()
        password = self.password_entry.get()
        
        if not encrypted_text or not password:
            self.update_status("Please enter both encrypted text and password", is_error=True)
            return
        
        try:
            decrypted = decrypt_text(encrypted_text, password)
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, decrypted)
            self.update_status("Text decrypted successfully")
        except Exception as e:
            self.update_status(str(e), is_error=True)
    
    def encrypt_file_action(self):
        """Handle file encryption"""
        password = self.password_entry.get()
        
        if not password:
            self.update_status("Please enter a password", is_error=True)
            return
        
        file_path = filedialog.askopenfilename(title="Select file to encrypt")
        
        if file_path:
            try:
                self.update_status("Encrypting file...")
                encrypted_path = encrypt_file(file_path, password)
                self.update_status(f"File encrypted successfully: {encrypted_path}")
                self.input_text.delete(1.0, tk.END)
                self.input_text.insert(1.0, f"Original file: {file_path}\nEncrypted file: {encrypted_path}")
            except Exception as e:
                self.update_status(str(e), is_error=True)
    
    def decrypt_file_action(self):
        """Handle file decryption"""
        password = self.password_entry.get()
        
        if not password:
            self.update_status("Please enter a password", is_error=True)
            return
        
        file_path = filedialog.askopenfilename(
            title="Select encrypted file to decrypt",
            filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                self.update_status("Decrypting file...")
                decrypted_path = decrypt_file(file_path, password)
                self.update_status(f"File decrypted successfully: {decrypted_path}")
                self.input_text.delete(1.0, tk.END)
                self.input_text.insert(1.0, f"Encrypted file: {file_path}\nDecrypted file: {decrypted_path}")
            except Exception as e:
                self.update_status(str(e), is_error=True)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()