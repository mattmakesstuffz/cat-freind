import tkinter as tk

root = tk.Tk()
root.title("🐱 Desktop Cat")
root.attributes("-topmost", True)

cat_text = r"""
 /\ /\ 
(=^.^=)
"""

# Main frame (acts like full clickable surface)
frame = tk.Frame(root, bg="white")
frame.pack(fill="both", expand=True)

cat = tk.Label(
    frame,
    text=cat_text,
    font=("Courier", 20),
    bg="white",
    padx=10,
    pady=10
)
cat.pack()

# Position + movement
x, y = 300, 300
dx, dy = 4, 4

def move():
    global x, y, dx, dy

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    x += dx
    y += dy

    if x <= 0 or x >= screen_w - 150:
        dx *= -1
    if y <= 0 or y >= screen_h - 150:
        dy *= -1

    root.geometry(f"+{x}+{y}")
    root.after(50, move)

# 🖱️ DRAG FROM ANY PART
def start_drag(event):
    root.offset_x = event.x_root - root.winfo_x()
    root.offset_y = event.y_root - root.winfo_y()

def drag(event):
    global x, y
    x = event.x_root - root.offset_x
    y = event.y_root - root.offset_y
    root.geometry(f"+{x}+{y}")

# Bind drag to EVERYTHING
for widget in (root, frame, cat):
    widget.bind("<Button-1>", start_drag)
    widget.bind("<B1-Motion>", drag)

move()
root.mainloop()