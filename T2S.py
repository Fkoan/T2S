from gtts import gTTS
import os
from tkinter import *
from tkinter import ttk, messagebox, filedialog

class T2S:
	def __init__(self,root):
		self.root = root
		self.root.title("Text 2 Speech")
		self.root.geometry("330x350")
		self.root.config(bg="gray")
		self.root.resizable(width="false",height="false")
		self.main_box()
		
	def main_box(self):
		self.title_box = Label(self.root,text="Text 2 Speech",bg="brown",font=("Arial",18,"bold"),relief="sunken")
		self.title_box.grid(row=0,column=0,padx=(45,0),pady=(10,0))
		self.dum_dir = Label(self.root,text="Enter your text in the box below",bg="brown")
		self.dum_dir.grid(row=1, column=0,padx=(44,0),pady=(5,0))
		self.text_entry = Entry(self.root,width=40)
		self.text_entry.grid(row=2,column=0,pady=(12,0),padx=(45,0),sticky=EW)
		self.speech_gen = Button(self.root,text="Generate Speech",bg="skyblue",command=self.con)
		self.speech_gen.grid(row=3,column=0,padx=(45,0),pady=(10,0))
		self.abt_btn = Button(self.root,text="About App",bg="skyblue",command=self.about_app)
		self.abt_btn.grid(row=4,column=0,pady=(185,0),padx=(45,0))
		root.bind("<Return>",self.con)

	def con(self,event=None):
		self.text_get = self.text_entry.get()
		self.text_entry.delete(0,END)
		try:
			if len(self.text_get) >= 1:
				language = 'en'
				myobj = gTTS(text=self.text_get,lang=language,slow=False)
				self.root.filename = filedialog.asksaveasfilename(defaultextension=".mp3",filetypes=[("mp3 files", "*.mp3"),("All files", "*.*")],title="Save Speech")			
				if self.root.filename:
					self.speech = myobj.save(self.root.filename)
					messagebox.showinfo("Successful", "Audio saved successfully!")
					self.speech_gen.config(fg="green",bg="white")
					response = messagebox.askyesno("Play Audio", "Do you want to play the audio now?")
					if response == 1:
						os.system(f"start {self.root.filename}")
					else:
						pass
			else:
				messagebox.showerror("Error","Enter something!")
		except:
			messagebox.showerror("Error encountered during conversation", "You are not connected to a wifi!")

	def about_app(self):
		self.abt_btn.config(bg="red")
		messagebox.showinfo("About App","This app is for converting text to speech\nDeveloped by Chris Code aka TumbCEo")		

if __name__=="__main__":
	root = Tk()
	App = T2S(root)
	root.mainloop()

#~ mytext='Welcome to TumbCeo!'
#~ language = 'en'
#~ myobj = gTTS(text=mytext,lang=language,slow=False)
#~ myobj.save("welcome.mp3")
#~ os.system("start welcome.mp3")
