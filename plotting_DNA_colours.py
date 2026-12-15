"""
Plotting a list of ndarrays representing RGB values.

11.12.2026
Alexandra M. Schirmacher

"""

# --- MODULES ---
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator

# --- CREATE FIGURE ---

def create_plot(colour_sequence, frame_size, colours_original):
    """
    Plotting a list of ndarrays representing RGB values as a straight horizontal line.
    colour_sequence: list of np.ndarrays for RGB colour values for the entire sequence length.
    frame_size: integer number of nucleotides originally used to calculate the colours at each position.
    colours_original: dictionary of np.ndarrays for RGB colour values for ATGC.
    """

    x = range(1, len(colour_sequence) +1)  #starting numbering nucleotides at 1

    # straight horizontal line that accepts colour lists
    y = [0.5] * len(x)

    # list to define segments which will be assigned a colour each
    segments = []

    # defining segments
    for i in range(len(x)):
        #centering the base[i] in the center of the segment; otherwise, the bases are at the interface between colours
        segments.append([(x[i] - 0.5, y[i]),   
                         (x[i] + 0.5, y[i])])

    # creates canvas and plotting area (Axes, ax) in one step; ax is required for LineCollection
    fig, ax = plt.subplots()

    #title
    plt.title(
        f'Your DNA sequence in colours\n\nResolution (frame size): \n{frame_size} nucleotides considered per base colour',
        y=0.8,fontsize=12
        )

    # LineCollection is used to create colour changes along the line
    line = LineCollection(segments, colors=colour_sequence, linewidths=40)
    ax.add_collection(line)

    # adjusting limits
    plt.xlim(0, len(colour_sequence) + 0.5)   #centering segments over axis ticks
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))  #only allows integers as x-ticks
    plt.ylim(0,1.5)

    # label x-axis
    plt.xlabel("nucleotide")

    #hide y-axis ticks
    ax.yaxis.set_visible(False)

    #hide y-axis line
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)

    #create legend
    legend_elements = [Patch(facecolor=colour, label=base) for base, colour in colours_original.items()]
    ax.legend(handles=legend_elements, loc="upper center",bbox_to_anchor=(0.5, 0.8), ncol=4)

    plt.show()
