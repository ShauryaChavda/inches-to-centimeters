from tkinter import*
from tkinter import ttk,messagebox
scr=Tk()
scr.title("Inches to Centimeters")
scr.geometry("400x200")
confactors={"inches":39.3701,"centimeters":100}
inframe=ttk.Frame(scr,padding="10 10 10 10")
inframe.grid(row=0,column=0,sticky=(Tk.W,Tk.E,Tk.N,Tk.S))
inval=Tk.StringVar()
inentry=ttk.Entry(inframe,width=10,textvariable=inval,font=("Arial",12))
inentry.grid(rwo=0,column=0,sticky=(Tk.W,Tk.E))
inentry.focus()
fromunit=Tk.StringVar(value="inches")
fromunitmenu=ttk.Combobox(inframe,textvariable=fromunit,values=list(confactors.keys()),state="readonly")
fromunitmenu.grid(row=0, column=1, sticky=(Tk.W, Tk.E), padx=5)
to_unit = Tk.StringVar(value="Centimeters")
to_unit_menu = ttk.Combobox(inframe, textvariable=to_unit, values=list(confactors.keys()), state="readonly")
to_unit_menu.grid(row=0, column=2, sticky=(Tk.W, Tk.E), padx=5)
def convert_length():
        try:
            value = float(inval.get())
            from_unit_factor = confactors[fromunit.get()]
            to_unit_factor = confactors[to_unit.get()]

            # Conversion logic: convert to base unit (meters), then to target unit
            result = value * from_unit_factor / to_unit_factor

            result_var.set(f"{result:.4f} {to_unit.get()}")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid numeric value.")
        except KeyError:
            messagebox.showerror("Error", "Please select valid units.")
convert_button = ttk.Button(inframe, text="Convert", command=convert_length)
convert_button.grid(row=0, column=3, sticky=(Tk.W, Tk.E), padx=5)
output_frame = ttk.Frame(scr, padding="10 10 10 10")
output_frame.grid(row=1, column=0, sticky=(Tk.W, Tk.E, Tk.N, Tk.S))
result_var = Tk.StringVar()
result_label = ttk.Label(output_frame, textvariable=result_var, font=('Arial', 14, 'bold'))
result_label.grid(row=0, column=0, sticky=(Tk.W, Tk.E))
if __name__ == "__main__":
        scr.mainloop()