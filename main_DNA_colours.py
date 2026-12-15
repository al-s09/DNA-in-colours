"""
A script to turn a DNA sequence into a coloured representation of itself.

11.12.2026
Alexandra M. Schirmacher

"""
# --- IMPORTS ---
# import all files: GUI, colour map creation, line plotting

from GUI_DNA_colours import GUI_DNA_colours
from DNA_colours import DNA_colours
from plotting_DNA_colours import create_plot

# --- FUNCTIONS ---

def create_output(seq, frame, colours):
    """
    Collects choices from the GUI, passes them to DNA_colours and its output to plotting.
    """
    # Creating an object within DNA_coloirs; attributes are retrieved from the GUI via function callback
    colour = DNA_colours(seq, frame, colours)
    
    # Returned is the list of ndarrays for each position in the sequence.
    # The colour list, frame size and original colour dictionary for ATGC are passed to plotting
    create_plot(colour.colour_list, frame, colours)
    

# --- EXECUTION ---

# Creating an object within the GUI and starting the GUI
app = GUI_DNA_colours(create_output)
app.run()
