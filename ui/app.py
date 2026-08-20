import tkinter as tk
from tkinter import ttk
BG="#0b1016"; PANEL="#121922"; TEXT="#e6edf3"; MUTED="#7f8b99"; GREEN="#62d99a"
class App(tk.Tk):
    def __init__(self):
        super().__init__(); self.title("AWS Migration Planner"); self.geometry("1120x700"); self.configure(bg=BG); self.build()
    def build(self):
        side=tk.Frame(self,bg=PANEL,width=260); side.pack(side="left",fill="y")
        tk.Label(side,text="MIGRATION PLANNER",bg=PANEL,fg=TEXT,font=("Segoe UI",14,"bold")).pack(anchor="w",padx=22,pady=(28,30))
        for x in ["Overview","Network","Compute","Data","Observability"]: tk.Label(side,text=x,bg=PANEL,fg=TEXT if x=="Overview" else MUTED,anchor="w").pack(fill="x",padx=22,pady=9)
        tk.Label(side,text="CONFIGURATION",bg=PANEL,fg=MUTED,font=("Segoe UI",9,"bold")).pack(anchor="w",padx=22,pady=(35,6))
        tk.Label(side,text="Region",bg=PANEL,fg=MUTED).pack(anchor="w",padx=22); self.region=ttk.Combobox(side,values=["ap-south-1","us-east-1","eu-west-1"],state="readonly"); self.region.set("ap-south-1"); self.region.pack(fill="x",padx=22,pady=5)
        tk.Label(side,text="VPC CIDR",bg=PANEL,fg=MUTED).pack(anchor="w",padx=22,pady=(10,0)); self.cidr=tk.StringVar(value="10.20.0.0/16"); ttk.Entry(side,textvariable=self.cidr).pack(fill="x",padx=22,pady=5)
        main=tk.Frame(self,bg=BG); main.pack(fill="both",expand=True,padx=25,pady=22)
        tk.Label(main,text="Architecture overview",bg=BG,fg=TEXT,font=("Segoe UI",22,"bold")).pack(anchor="w")
        tk.Label(main,text="Reference layout · review before applying Terraform",bg=BG,fg=MUTED).pack(anchor="w",pady=(2,18))
        self.c=tk.Canvas(main,bg=PANEL,highlightthickness=1,highlightbackground="#27313d"); self.c.pack(fill="both",expand=True); self.draw()
    def draw(self):
        self.c.delete("all"); boxes=[("Users",45,130),("ALB",220,130),("ECS / App",395,70),("RDS",650,70),("S3",650,195),("CloudWatch",395,260)]
        for label,x,y in boxes:self.c.create_rectangle(x,y,x+145,y+68,fill="#1a2430",outline="#4a5868");self.c.create_text(x+72,y+34,text=label,fill=TEXT,font=("Segoe UI",11,"bold"))
        for a,b in [((190,164),(220,164)),((365,164),(395,104)),((540,104),(650,104)),((540,164),(650,229)),((468,138),(468,260))]:self.c.create_line(*a,*b,fill=GREEN,width=2)
        self.c.create_text(30,35,text=f"Region: {self.region.get()}    VPC: {self.cidr.get()}",anchor="w",fill=MUTED,font=("Segoe UI",10))
if __name__=="__main__": App().mainloop()
