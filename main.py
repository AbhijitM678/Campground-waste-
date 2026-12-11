import tkinter as tk
from tkinter import ttk

ITEMS=[
    ("Apple core","Compost","🍎"),("Plastic bottle","Recycling","🧴"),("Food wrapper","Landfill","📦"),
    ("Paper map","Recycling","🗺"),("Banana peel","Compost","🍌"),("Broken plastic clip","Landfill","🔩")
]
CATEGORIES=["Compost","Recycling","Landfill"]
COLORS={"Compost":"#6f9b62","Recycling":"#4b8db8","Landfill":"#8b8176"}

class WasteSort:
    def __init__(self,root):
        self.root=root;root.title("Campground Waste Sort Trial");root.geometry("900x650");root.minsize(740,560)
        ttk.Label(root,text="Campground Waste Sort Trial",font=("Segoe UI",18,"bold")).pack(pady=(12,2))
        ttk.Label(root,text="Select a litter card, then place it in the correct sample container.").pack()
        self.selected=None;self.done=set();self.correct=0
        self.cards=ttk.LabelFrame(root,text="Campsite litter cards",padding=10);self.cards.pack(fill="x",padx=14,pady=10)
        self.card_buttons=[]
        for i,(name,cat,icon) in enumerate(ITEMS):
            b=ttk.Button(self.cards,text=f"{icon}  {name}",command=lambda j=i:self.select(j))
            b.grid(row=i//3,column=i%3,padx=6,pady=5,sticky="ew");self.card_buttons.append(b)
        for col in range(3):self.cards.columnconfigure(col,weight=1)
        bins=ttk.Frame(root,padding=12);bins.pack(fill="both",expand=True)
        for cat in CATEGORIES:
            frame=ttk.LabelFrame(bins,text=cat,padding=10);frame.pack(side="left",fill="both",expand=True,padx=6)
            box=tk.Canvas(frame,bg="#f4f6f3",height=190,highlightthickness=0)
            box.pack(fill="both",expand=True)
            box.create_rectangle(28,45,150,165,fill=COLORS[cat],outline="#41564a",width=3)
            box.create_text(89,100,text=cat.upper(),fill="white",font=("Segoe UI",10,"bold"))
            ttk.Button(frame,text=f"Sort into {cat}",command=lambda c=cat:self.sort(c)).pack(pady=8)
        bottom=ttk.Frame(root,padding=12);bottom.pack(fill="x")
        self.status=ttk.Label(bottom,text="Select a card to begin.",font=("Segoe UI",10,"bold"));self.status.pack(side="left")
        self.progress=ttk.Progressbar(bottom,length=220,maximum=len(ITEMS));self.progress.pack(side="right",padx=8)
        ttk.Button(bottom,text="Reset trial",command=self.reset).pack(side="right")

    def select(self,index):
        if index in self.done:return
        self.selected=index
        self.status.config(text=f"Selected: {ITEMS[index][0]} — choose a container.")

    def sort(self,category):
        if self.selected is None:
            self.status.config(text="Select a litter card first.");return
        i=self.selected;name,correct,_=ITEMS[i]
        if category==correct:
            self.correct+=1;self.done.add(i);self.card_buttons[i].state(["disabled"])
            self.status.config(text=f"Correct: {name} sorted into {category}.")
        else:
            self.status.config(text=f"Not quite: {name} does not belong in {category}. Try again.")
        self.progress["value"]=len(self.done);self.selected=None
        if len(self.done)==len(ITEMS):
            self.status.config(text=f"Trial complete! Accuracy: {self.correct}/{len(ITEMS)} correct.")

    def reset(self):
        self.selected=None;self.done.clear();self.correct=0
        for b in self.card_buttons:b.state(["!disabled"])
        self.progress["value"]=0;self.status.config(text="Select a card to begin.")

if __name__=="__main__":
    root=tk.Tk();WasteSort(root);root.mainloop()
