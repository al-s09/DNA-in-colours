"""
A class to generate a list of RGB values from an input DNA sequence.
A sliding frame is used to consider neighbouring nucleotides for the colour generation at each individual position.
To be used with the corresponding main file.
Arguments: DNA sequence, frame size, dictionary of colour values for ATGC in np.ndarray format.

10.12.2026
Alexandra M. Schirmacher

"""
# --- MODULES ---
import numpy as np


# --- CLASS ---
# class to generate and store a colour map from an input sequence and frame size
# seq: DNA input sequence (str)
# frame_size: number of base at position i + surrounding bases (int)
# colours_nuc: a dictionary specifying colours for A, T, C, G

class DNA_colours:
    """
    A class to generate a list of RGB values from an input DNA sequence.
    A sliding frame is used to consider neighbouring nucleotides for the colour generation at each individual position.
    """
    
    # CLASS ATTRIBUTES
    
    #dictionary of ambiguous bases as class attribute; enables colour generation for ambiguous bases
    #IUPAC nucleotide ambiguity codes
    __ambiguous_bases = {
        "B":"CGT",
        "D":"AGT",
        "H":"ACT",
        "K":"GT",
        "M":"AC",
        "N":"ACGT",
        "R":"AG",
        "S":"CG",
        "V":"ACG",
        "W":"AT",
        "Y":"CT"
        }
    
    # INITIALISING AN OBJECT 
    def __init__(self, seq, frame_size, colours_nuc):
        """
        seq: DNA input sequence (str)
        frame_size: number of nucleotides inside the frame (nucleotide at position i + surrounding bases)
        colours_nuc: a dictionary specifying colours for A, T, C, G as RGB values in np.ndarrays with values from 0 to 1
        colours_expanded: dictionary specifying colours for non ambiguous and ambiguous bases as RGB values in np.ndarrays with values from 0 to 1
        """
        self.seq = seq
        self.frame_size = frame_size
        self.colours_nuc = colours_nuc
        
        self.colours_expanded = self.expand_colours()
        self.colour_list = self.sliding_colour_frame()
    
    
    # FUNCTIONS

    #adding colours for ambiguous bases to a new colour dictionary
    #the old dictionary is not changed so it can be returned with print() without all the extra colours for ambiguous bases
    def expand_colours(self):
        """
        Add colours for ambiguous bases to a new colour dictionary,
        starting from a dictionary that defines RGB values inside np.ndarrays for bases ATGC
        """
        self.colours_expanded = self.colours_nuc.copy()
        
        #loop through the dictionary of ambiguous bases
        for key,value in self.__ambiguous_bases.items():
            #local variable to store colour values
            new_colour = []
            #loop through each base in value
            for i in value:
                #retrieve arrays from colour dictionary for each base and append to new_colour list
                new_colour.append(self.colours_nuc[i])

            #create an average of the array; axis=0 ensures to average over the columns
            new_colour = np.mean(new_colour, axis=0)
            self.colours_expanded[key] = new_colour
        return self.colours_expanded
    
    
    # colour creation for each index position of a DNA string
    # the colour for each index is a calculated average based on the current nucleotide
    # and the surrounding n nucleotides (neighbourhood), determined by the frame
    # Output: a list of NumPy arrays, with one RGB array per nucleotide at each index position.
    # Each number has a value between 0 and 1.    
    def sliding_colour_frame(self):
        """
        Calculate nucleotide colours using a centred sliding frame.        
        Each colour represents the average colour of the current nucleotide and its surrounding nucleotides.
        Returns a list of np.ndarrays with one RGB array per nucleotide, with channel values between 0 and 1.
        """   
        #sym_frame_trail: number of nucleotides left to current i;
        #-1 to substract current i before integer division (rounds down any decimals after division to a whole number and returns an int)
        sym_frame_trail = (self.frame_size -1) // 2
        #sym_frame_lead: number of nucleotides right to current i;
        #-1 to substract current i before division and rounding up to include any remainder
        sym_frame_lead = self.frame_size - 1 - sym_frame_trail

        # list to collect the final colour arrays
        colour_list = []
        
        for i in range(len(self.seq)):
            #if statement to account for start of a sequence when there are not enough positions to fill the frame before i
            if i < sym_frame_trail:
                #slice sequence to get current frame that determines colour at index i
                frame = self.seq[: i + sym_frame_lead + 1]
            else:
                #determine frame position and collect bases inside the frame by slicing the sequence seq; the list will be used for colour calculation
                #ignore missing bases for building the average where the frame would leave the sequence
                frame = self.seq[i - sym_frame_trail : i + sym_frame_lead + 1]
        
            #get colour arrays corresponding to nucleotides in the frame from the dictionary colours_expanded
            colours_in_frame = [self.colours_expanded[nucleotide] for nucleotide in frame]
            
            #calculate mean and append to colour_list --> every position in the DNA sequence was now assigned a colour
            colour_list.append(np.mean(colours_in_frame, axis=0))

        return colour_list
    
    
    # defining the string for print()    
    def __str__(self):
        return f'Sequence: {self.seq}\nFrame size: {self.frame_size}\nColours per nucleotide: {self.colours_nuc}'