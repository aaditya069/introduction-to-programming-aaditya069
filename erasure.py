import tkinter as tk
from tkinter import filedialog, messagebox
import os
import random

# ===== FUNCTIONS =====
def pick_file():
    global file_path
    file_path = filedialog.askopenfilename()
    if file_path:
        label.config(text="📄 " + os.path.basename(file_path), fg="#00ff88")
        status_label.config(text="✅ File ready", fg="#00ff88")

def delete_file():
    global file_path
    
    if not file_path:
        messagebox.showwarning("⚠️", "Pick a file first!")
        return
    
    sure = messagebox.askyesno("⚠️ WARNING!", "Delete this file forever?\n\nThis CANNOT be undone!")
    if not sure:
        return
    
    try:
        status_label.config(text="⏳ Erasing...", fg="#ffaa00")
        window.update()
        
        size = os.path.getsize(file_path)
        
        # Overwrite 3 times
        for i in range(3):
            f = open(file_path, 'wb')
            f.write(os.urandom(size))
            f.close()
            status_label.config(text=f"⏳ Pass {i+1}/3", fg="#ffaa00")
            window.update()
        
        # Delete
        os.remove(file_path)
        
        label.config(text="🗑️ DELETED!", fg="#ff4444")
        status_label.config(text="✅ File is GONE!", fg="#00ff88")
        messagebox.showinfo("✅", "File deleted forever!")
        
    except Exception as e:
        status_label.config(text="❌ Error: " + str(e), fg="#ff4444")
        messagebox.showerror("❌", str(e))

# ===== WINDOW =====
window = tk.Tk()
window.title("🗑️ File Eraser")
window.geometry("400x350")
window.configure(bg='#1a1a2e')  # Dark blue background

file_path = ""

# ===== WIDGETS WITH CUSTOM COLORS =====
# Title
title = tk.Label(window, text="🗑️ FILE ERASER", 
                font=("Arial", 20, "bold"), 
                fg="#ff4444", bg="#1a1a2e")
title.pack(pady=15)

# Subtitle
sub = tk.Label(window, text="Permanently delete files", 
              font=("Arial", 10), fg="#aaaaaa", bg="#1a1a2e")
sub.pack()

# File label
label = tk.Label(window, text="No file selected", 
                font=("Arial", 12), fg="#aaaaaa", bg="#1a1a2e")
label.pack(pady=15)

# Browse button - CUSTOM COLOR
browse_btn = tk.Button(window, text="📁 Browse", 
                      command=pick_file,
                      bg="#00ff88",        # Neon green
                      fg="black",          # Black text
                      font=("Arial", 12, "bold"),
                      padx=20, pady=8,
                      relief="raised",     # 3D effect
                      bd=3)                # Border width
browse_btn.pack(pady=5)

# Delete button - CUSTOM COLOR
delete_btn = tk.Button(window, text="🔥 DELETE", 
                      command=delete_file,
                      bg="#ff4444",        # Red
                      fg="white",          # White text
                      font=("Arial", 14, "bold"),
                      padx=30, pady=10,
                      relief="raised",
                      bd=3)
delete_btn.pack(pady=15)

# Status label
status_label = tk.Label(window, text="✅ Ready", 
                       font=("Arial", 10), fg="#00ff88", bg="#1a1a2e")
status_label.pack(pady=10)

# Footer
footer = tk.Label(window, text="⚠️ Cannot be recovered!", 
                 font=("Arial", 8), fg="#666666", bg="#1a1a2e")
footer.pack()

# ===== RUN =====
window.mainloop()
