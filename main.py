from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox


# logo ve png yükleme yeri
window = Tk()
window.geometry("300x550")
window.title("Secret Notes")

photo = PhotoImage(file= "topsecret.png")
window.iconphoto(False, photo)

img = ImageTk.PhotoImage(Image.open("topsecret.png"))
panel = Label(window, image=img)
panel.pack(side=TOP)
panel.config(pady = 15)

# logo png bitti

def xor_cypher(secret,key):
    result = ""
    for i, char in enumerate(secret):
        result += chr(ord(char) ^ ord(key[i % len(key)]))
    return result

def save_and_encrypt():
    title = title_entry.get()
    secret = secret_entry.get(1.0, END)
    key = key_entry.get()

    if title == "" or secret == "":
        messagebox.showerror("Error", "Please enter all fields")
        return

    encrypted = xor_cypher(secret, key)

    with open("secret.txt", "a", encoding="utf-8") as f:
        f.write(f"Title: {title}\n")
        f.write(f"{encrypted}\n")
        f.write("---\n")

def decrypt():
    encrypted = secret_entry.get("1.0", END).strip()
    key = key_entry.get()

    if encrypted == "" or key == "":
        messagebox.showerror("HATA", "Boş bırakma!")
        return

    decrypted = xor_cypher(encrypted, key)

    secret_entry.delete("1.0", END)
    secret_entry.insert(END, decrypted)

    print("Çözüldü!")















#title yeri
title_label = Label(window, text="Enter Your Title", pady= 15)
title_label.pack()

title_entry = Entry(window)
title_entry.pack()


#secret yeri

secret_label = Label(window, text="Enter Your Secret", pady= 10)
secret_label.pack()
secret_entry = (Text(window, height=12, width=30))
secret_entry.pack()

# key yeri
key_label = Label(window, text="Enter Your Master Key", pady= 10)
key_label.pack()
key_entry = Entry(window)
key_entry.pack()


#butonlar

save_button = Button(window, text= "Save & Encrypt", command=save_and_encrypt)
save_button.pack()

save_button.pack()
decode_button = Button(window, text= "Decrypt", command= decrypt)
decode_button.pack()


















window.mainloop()