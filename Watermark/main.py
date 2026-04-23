from PIL import Image, ImageTk, ImageDraw, ImageFont
import glob, os ,sys
from tkinter import font, filedialog, colorchooser
import tkinter as tk

root = tk.Tk()

class WatermarkMake:
##-----UI-----##
    def __init__(self,root):
        self.root = root
        self.root.title("Add Watermark")
        self.root.resizable(False, False)
        self.root.configure(bg="#0d0d0d")
    
        #Font
        self.title_font = tk.font.Font(family="Courier New", size=18, weight="bold")
        self.upload_font = tk.font.Font(family="Courier New", size=14)
        self.save_font = tk.font.Font(family="Courier New", size=14)
        self.add_watermark_font = tk.font.Font(family="Courier New", size=16)
        self.text_font = tk.font.Font(family="Courier New", size=14)
        
    def create_ui(self):
        top_frame = tk.Frame(self.root, bg="#0d0d0d", padx=10, pady=10)
        top_frame.pack()
        btn_frame = tk.Frame(top_frame, bg="#0d0d0d", padx=5)
        btn_frame.pack()
        self.upload_btn = tk.Button(
            btn_frame, text = "Upload Image", 
            font=self.upload_font, cursor="hand2",
            command=self._upload_img
        )
        self.upload_btn.pack(side="left",padx=5)
        self.save_btn = tk.Button(
            btn_frame, text="Save Image",
            font=self.save_font, cursor="hand2",
            command= self._save_img
        )
        self.save_btn.pack(side="left")

        image_frame = tk.Frame(self.root, bg="#0d0d0d",padx=10,pady=10)
        image_frame.pack()
        self.img_lbl = tk.Label(
            image_frame, text="Image will be placed here.",
            font=self.text_font, bg="#0d0d0d",
            fg="white" 
        )
        self.img_lbl.pack()

        controls_frame = tk.Frame(self.root, bg="#0d0d0d", padx=10, pady=10)
        controls_frame.pack()

        txt_label = tk.Label(controls_frame,
                             text="Watermark Text:",
                             bg="#0d0d0d", fg="white",
                             font=self.text_font)
                             
        txt_label.grid(row=0, column=0, padx=5, pady=5)

        self.add_txt = tk.Entry(
            controls_frame, font=self.text_font,
            bg="#0d0d0d",fg="white",insertbackground="white"
        )
        self.add_txt.grid(row=0, column=1, padx=5)

        size_lbl = tk.Label(
            controls_frame, text="Font Size:",
            bg="#0d0d0d", fg="white",
            font=self.text_font
        )
        size_lbl.grid(row=1,column=0, padx=5, pady=5)

        self.font_size_var = tk.StringVar(value="20")

        self.text_size = tk.OptionMenu(
            controls_frame, self.font_size_var,
            "10","20","30","40","50", 
        )
        self.text_size.grid(row=1, column=1,padx=5)

        self.watermark_btn = tk.Button(
            self.root, text="Add Watermark",
            command= self._add_watermark ,font=self.text_font
        )
        self.watermark_btn.pack(pady=10)

        pos_lbl = tk.Label(
            controls_frame,text= "Position:",
            bg="#0d0d0d", fg="white", 
            font = self.text_font
        )
        pos_lbl.grid(row=2, column=0, padx=5, pady=5)

        self.pos_var = tk.StringVar(value="Bottom right")
        self.pos_menu = tk.OptionMenu(
            controls_frame, self.pos_var,
            "Top Left", "Top Right", "Top Center",
            "Center", "Bottom Left", "Bottom", 
            "Bottom Right"
        )
        self.pos_menu.grid(row=2, column=1,padx=5, pady=5)
        color_btn = tk.Button(
        controls_frame, text="Pick Color",
        command=self.add_color
        )
        color_btn.grid(row=3, column=1)

    def _upload_img(self):
        file_name = filedialog.askopenfilename(initialdir="/gui/pillow",
                    filetypes=[("Images", "*.jpg *.jpeg *.png")])
        
        if not file_name:
            return
        
        self.original_img = Image.open(file_name)
        self.file_name = file_name

        display = self.original_img.copy()
        display.thumbnail((400,400))
        self.img = display

        self.tk_img = ImageTk.PhotoImage(self.img)
        self.img_lbl.config(image=self.tk_img,text="")

    def add_color(self):
        color = colorchooser.askcolor(title="Pick a color")[1]
        if color:
            self.watermark_color = color

    def _add_watermark(self):
        if not hasattr(self, "img"):
            return
        
        user_txt = self.add_txt.get()
        if not user_txt:
            return
        user_size = int(self.font_size_var.get())

        save_img = self.original_img.copy()
        draw = ImageDraw.Draw(save_img)
        try:
            wm_font = ImageFont.truetype("arial.ttf", user_size)
        except IOError:
            try:
                wm_font = ImageFont.truetype("DejaVuSans.ttf", user_size)
            except:
                wm_font = ImageFont.load_default()
        
        bbox = draw.textbbox((0,0), user_txt, font=wm_font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
        width, height = save_img.size
        position = (width - text_w - 10, height - text_h - 10)

        pos = self.pos_var.get()
        margin = 10

        if pos == "Top Left":
            position = (margin, margin)
        elif pos == "Top Center":
            position = ((width - text_w) // 2, margin)
        elif pos == "Top Right":
            position = ((width - text_w - margin), margin)
        elif pos == "Center":
            position = ((width - text_w) // 2, (height - text_h) // 2)
        elif pos == "Bottom Left":
            position = (margin, (height - text_h - margin))
        elif pos == "Bottom Center":
            position = ((width - text_w)//2, (height - text_h - margin))
        else:
            position = ((width - text_w - margin), (height - text_h - margin))

        draw.text(position, user_txt, fill=getattr(self, "watermark_color", "white"), font=wm_font)

        self.watermark_img = save_img

        display_copy = save_img.copy()
        display_copy.thumbnail((400, 400))

        self.tk_img = ImageTk.PhotoImage(display_copy)
        self.img_lbl.config(image=self.tk_img, text="")
        self.img_lbl.image = self.tk_img

        self._last_wm_text = user_txt
        self._last_wm_size = user_size

    def _save_img(self):
        if not hasattr(self, "watermark_img"):
            return
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Files", "*.png *"), ("JPEG Files", "*.jpeg")]
        )
        if not file_path:
            return
            
        self.watermark_img.save(file_path)
   
app = WatermarkMake(root)
app.create_ui()
root.mainloop()