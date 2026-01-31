import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import ImageTk, Image

from sky_generator import generate_sky_image
from image_processing import preprocess_image
from steganography import hide_character, retrieve_character
from speech import speak

class StegoApp:

    def __init__(self, root):
        self.root = root
        root.title("Advanced Image Steganography System")
        root.geometry("520x600")
        self.processed_image = None

        tk.Label(root, text="Secure Image Steganography System", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Button(root, text="Generate Free Sky Image", command=self.generate_image).pack(pady=5)
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=10)
        tk.Label(root, text="Enter ONE character to hide").pack()
        self.char_entry = tk.Entry(root, font=("Arial", 14), width=10)
        self.char_entry.pack(pady=5)
        tk.Button(root, text="Hide Character", command=self.hide).pack(pady=10)
        tk.Button(root, text="Retrieve Character", command=self.retrieve).pack(pady=5)
        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)
        tk.Label(root, text="Output files saved in outputs/ folder", fg="green").pack(pady=5)
        tk.Button(root, text="Select Image", command=self.select_image).pack(pady=5)

    def generate_image(self):
        path = generate_sky_image()
        self.processed_image = preprocess_image(path)
        img = ImageTk.PhotoImage(self.processed_image)
        self.image_label.config(image=img)
        self.image_label.image = img
        messagebox.showinfo("Success", "Sky image generated & preprocessed!")

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
        )
        if file_path == "":
            return

        img = Image.open(file_path).convert("L")
        img = img.resize((128, 128))
        self.processed_image = img

        tk_img = ImageTk.PhotoImage(img)
        self.image_label.config(image=tk_img)
        self.image_label.image = tk_img

        messagebox.showinfo("Success", "Image selected successfully")

    def hide(self):
        if self.processed_image is None:
            messagebox.showerror("Error", "Generate or select an image first")
            return

        char = self.char_entry.get()
        if len(char) != 1:
            messagebox.showerror("Error", "Enter exactly ONE character")
            return

        hide_character(self.processed_image, char)
        messagebox.showinfo("Done", "Character hidden successfully!\nSaved as outputs/sky_stego.png")

    def retrieve(self):
        if self.processed_image is None:
            messagebox.showerror("Error", "No image available")
            return

        char = retrieve_character(self.processed_image)
        self.result_label.config(text=f"Hidden Character: {char}")
        speak(char)


if __name__ == "__main__":
    root = tk.Tk()
    app = StegoApp(root)
    root.mainloop()
