# DNA Colour Converter

## Description

A Python tool for exploring DNA sequences through colour.

This Python-based project explores the intersection of bioinformatics, data visualisation 
and generative art through a multi-resolution visual representation of DNA sequences.

Using a graphical user interface, a DNA sequence can be entered and colours assigned to A, T, G and C. 
Furthermore, the size of a sliding-window frame can be selected. The algorithm calculates one RGB colour 
per sequence position by averaging the colours of the nucleotides within the centred window. 
At sequence boundaries, the average is calculated from the available nucleotides. 
IUPAC ambiguity codes are represented by averaging the colours of their possible constituent bases.

The GUI allows odd window sizes only to ensure symmetrical window frames with one nucleotide at its centre. 
Each nucleotide is represented by a colour derived from its surrounding sequence context 
(the nucleotides inside the frame), enabling the visual exploration of compositional patterns at 
different spatial scales. 
With a window size of one and distinct nucleotide colours, the visualisation represents individual bases. 
Larger windows smooth local variation, making broader compositional patterns easier to explore. 
The resulting linear colour representation can be viewed and saved using Matplotlib.

The choice of palette determines which aspects of sequence composition are emphasised. For example, 
assigning the same colour to A and T and another colour to G and C produces a representation of 
local GC content.

The project aims to explore how biological sequence information can be translated into visually intuitive 
and aesthetically engaging representations, while also exploring biological sequence information.


## Features

- Graphical user interface
- Processing of a user-provided DNA sequence
- Customisable nucleotide colours
- Adjustable sliding-window (frame) size
- Support for IUPAC ambiguity codes
- Input validation with error messages
- Exportable Matplotlib visualisation
- GUI remains open and retains input data, 
allowing repeated visualisations of the same sequence with different settings


## Libraries used

- NumPy
- Matplotlib
- Tkinter


## Installation and usage

Python 3 is required to run this application.

Download the repository and install the required libraries:

```bash
pip install -r requirements.txt
```

Start the application by running:

```bash
python main_DNA_colours.py
```

Tkinter is also required and is included in most standard
Python installations.


## Examples

The same DNA sequence visualised with different colours and frame sizes.
Sequence: NCBI KF515976.1 
(Lactobacillus panis strain PM1 propanediol utilization protein (pduA) gene, complete cds)

### Four different nucleotide colours

**Frame size: 1**

![Frame size 1, 4 colours](Example_figures/Figure_1.png)

**Frame size: 5**

![Frame size 5, 4 colours](Example_figures/Figure_2.png)

**Frame size: 15**

![Frame size 15, 4 colours](Example_figures/Figure_3.png)


### Two different nucleotide colours

**Frame size: 1**

![Frame size 1, 2 colours](Example_figures/Figure_4.png)

**Frame size: 5**

![Frame size 5, 2 colours](Example_figures/Figure_5.png)

**Frame size: 15**

![Frame size 15, 2 colours](Example_figures/Figure_6.png)