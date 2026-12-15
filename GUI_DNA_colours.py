"""
A script to create a GUI that accepts a DNA string and frame size as input,
and generates a coloured representation via matplotlib.

11.12.2026
Alexandra M. Schirmacher

"""
# --- MODULES ---

import tkinter as tk
import tkinter.font as font
from tkinter import messagebox

from matplotlib.colors import to_hex
from matplotlib.colors import to_rgb

import numpy as np

# --- CLASS ---

class GUI_DNA_colours:
    """
    A simple tkinter GUI to allow the user to enter a DNA sequence and select colours and frame size.

    """
    def __init__(self, pass_choices):
        self.pass_choices = pass_choices

        # CREATE GUI WINDOW
        self.root = tk.Tk()
        self.root.geometry('800x620')
        self.root.title('DNA in colours')
        self.root.resizable(False,False)

        # FONTS
        font_large = font.Font(family="Abadi", size=14)
        font_small = font.Font(family="Abadi", size=12)


        # FRAMES
        #frame1_buttons = tk.Frame(self.root)

        # LABELS
        label_title = tk.Label(self.root, text = "DNA-COLOUR-CONVERTER", font = font_large)
        
        label_subtitle = tk.Label(
            self.root,
            text = (
                "This tool enables you to translate your DNA sequence into colour.\n"
                "Each nucleotide is assigned a colour, and colours from neighbouring nucleotides\n"
                "are used to calculate the colour for each position."
                ),
            font = font_small)
        
        label0_empty = tk.Label(self.root, width=15)  # spacer in the grid
        label1_instr_seq = tk.Label(self.root, text = "Paste your DNA sequence here:", font=font_large)
        label2_instr_seq = tk.Label(self.root, text = "All IUPAC codes for DNA nucleotides are allowed.", font=font_small)
        
        label3_instr_col = tk.Label(self.root, text = "Choose your colour for each nucleotide:", font=font_large)

        label4_instr_frame = tk.Label(self.root, text='Select your frame size:', font=font_large)
        
        label5_instr_frame = tk.Label(
            self.root,
            text = (
                'This determines how many nucleotides\n'
                'are considered for colour generation at any position\n'
                '(nucleotide at this position + next neighbours).\n'
                '1 means only the nucleotide at the current postion is considered.'
                ),
            font=font_small)

        # ENTRY FIELD
        self.entry = tk.Text(self.root, width=50, height=4)
        
        # DROPDOWN MENUS
        # colour options as supported by Matplotlib
        colours = [
            "black", "grey", "white", "firebrick", "red", "orange", "gold", "yellow",
            "forestgreen", "lime", "deepskyblue", "blue", "darkviolet", "deeppink"
            ]
        
        # VarVars
        self.varA = tk.StringVar(value="red")       
        self.varT = tk.StringVar(value="yellow")       
        self.varG = tk.StringVar(value="lime")       
        self.varC = tk.StringVar(value="blue")
        
        #selection: seletced colour; OptionMenu automatically passes this to lambda
        choices_A = tk.OptionMenu(self.root, self.varA, *colours, command=lambda selection: self.update_colour_selection(choices_A, selection))
        choices_T = tk.OptionMenu(self.root, self.varT, *colours, command=lambda selection: self.update_colour_selection(choices_T, selection))
        choices_G = tk.OptionMenu(self.root, self.varG, *colours, command=lambda selection: self.update_colour_selection(choices_G, selection))
        choices_C = tk.OptionMenu(self.root, self.varC, *colours, command=lambda selection: self.update_colour_selection(choices_C, selection))
        
        # display colours instead of colour names for each entry in the dropdown menu
        for i, colour in enumerate(colours):
            # convert matplotlib colours into hex codes to display them in tkinter
            choices_A['menu'].entryconfigure(i, background=to_hex(colour), label="")
            choices_T['menu'].entryconfigure(i, background=to_hex(colour), label="")
            choices_G['menu'].entryconfigure(i, background=to_hex(colour), label="")
            choices_C['menu'].entryconfigure(i, background=to_hex(colour), label="")
        
        # display nucleotide codes instead of colour name
        choices_A.config(textvariable='', text='A', font=font_small, background=to_hex(self.varA.get()), activebackground=to_hex(self.varA.get()))
        choices_T.config(textvariable='', text='T', font=font_small, background=to_hex(self.varT.get()), activebackground=to_hex(self.varT.get()))
        choices_G.config(textvariable='', text='G', font=font_small, background=to_hex(self.varG.get()), activebackground=to_hex(self.varG.get()))
        choices_C.config(textvariable='', text='C', font=font_small, background=to_hex(self.varC.get()), activebackground=to_hex(self.varC.get()))
                
        # SLIDER
        # VarVar
        self.var_frame = tk.IntVar(value=5)
        frame_slider = tk.Scale(self.root, variable=self.var_frame, from_=1, to=25, resolution=2, length=400, orient="horizontal", font=font_small)
        
        # BUTTONS
        button_submit = tk.Button(self.root, text = 'Submit data and create plot', font=font_large, bg='beige', command=self.submit_choices)

        # ARRANGEMENT of widgets with geometry manager .grid()
        # order top to bottom:
        label0_empty.grid(column=0, row=0)  # spacer in the grid
        label_title.grid(column=1, row=0, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        label_subtitle.grid(column=1, row=1, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        
        # DNA sequence entry
        label1_instr_seq.grid(column=1, row=3, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        label2_instr_seq.grid(column=1, row=4, columnspan=2, sticky=tk.EW, padx=5, pady=5)    
        self.entry.grid(column=1, row=5, rowspan=2, columnspan=2, sticky=tk.EW, padx=5, pady=5)

        # Colour selection
        label3_instr_col.grid(column=1, row=7,  columnspan=2, sticky=tk.EW, padx=5, pady=5)
        choices_A.grid(column=1, row=8, sticky=tk.EW, padx=5, pady=5)
        choices_T.grid(column=1, row=9, sticky=tk.EW, padx=5, pady=5)
        choices_G.grid(column=2, row=8, sticky=tk.EW, padx=5, pady=5)
        choices_C.grid(column=2, row=9, sticky=tk.EW, padx=5, pady=5)

        # Frame selection
        label4_instr_frame.grid(column=1, row=10, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        label5_instr_frame.grid(column=1, row=11, columnspan=2, sticky=tk.EW, padx=5)
        frame_slider.grid(column=1, row=12, columnspan=2, sticky=tk.EW, padx=5, pady=5)

        #buttons
        button_submit.grid(column=1, row=14, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        


    # --- FUNCTIONS ---
    def update_colour_selection(self,listmenu, selection):
        """ updates colour displayed in the ListMenus according to colour selection """
        listmenu.config(bg=to_hex(selection), activebackground=to_hex(selection))
    
    
    def run(self):
        """ Start GUI """
        self.root.mainloop()
    
    
    def qc(self, seq, frame):
        """
        Quality control of entered DNA sequence and frame number.
        Checks for invalid characters, empty DNA string, and frame size smaller than DNA length.
        Displays error messages for any concerns.
        """
        
        # quality control
        allowed_letters = ['A', 'T', 'C', 'G', 'B', 'D', 'H', 'K', 'M', 'N', 'R', 'S', 'V', 'W', 'Y']
        
        #avoiding empty DNA strings
        if seq == "":
            messagebox.showerror("No sequence entered", "Please enter a DNA sequence.")
            return False
            
        #Avoiding a frame larger than the DNA sequence
        elif len(seq) < frame:
            messagebox.showerror("Frame too large", "The frame you selected is longer than your sequence. Please adjust.")
            return False
        
        #Checking DNA sequence to avoid characters that are not allowed.  
        elif any(base not in allowed_letters for base in seq):
            messagebox.showerror(
                "Invalid sequence entered.",
                ("The sequence you entered contains invalid characters.\n"
                 f"Please ensure to enter a DNA sequence.\nValid characters: {allowed_letters}")
                )
            return False
        
        return True
        
        
    def submit_choices(self):
        """
        Prepares input data:
            DNA sequence: removes whitespaces and converts all letters into upper case.
            colours: Packs colour choices into ndarrays
        Calls qc (quality control) to check for valid input.
        Passes normalised DNA sequence, dictionary of colour ndarrays and selected frame size through a function callback.
        """
        #entered choices
        seq = self.entry.get("1.0", "end-1c")
        colours = {
            'A':np.array(to_rgb(self.varA.get())),
            'T':np.array(to_rgb(self.varT.get())),
            'G':np.array(to_rgb(self.varG.get())),
            'C':np.array(to_rgb(self.varC.get()))
            }
        frame = self.var_frame.get()
                 
        #converting sequence to upper case and stripping of any whitespace characters to normalise input
        seq = seq.upper()
        seq = "".join(seq.split())
        
        #run quality checks
        qc_check = self.qc(seq, frame)
        if qc_check == False:
            return
        
        self.pass_choices(seq, frame, colours)
        
