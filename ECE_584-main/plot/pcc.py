"""
PCC drawing
"""

import matplotlib.pyplot as plt

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingPCC:

    def __init__(self, ax, pos_x, pos_y,def_pos="PCCA"):
        self.ax = ax

        self.Radius = 0.5 
        self.Busbar = self.Radius

        self.LineWidth = LINE_WIDTH

        self.TextStep = FONTSIZE / 80 / 2

        if def_pos=="PCCA":
            self.bus_aux=self.Busbar
            self.PCC_x = pos_x
            
        elif def_pos=="PCCB":
            self.bus_aux=-self.Busbar
            self.PCC_x = pos_x-self.bus_aux


        self.PCC_y = pos_y
        

    def draw(self):
        # print("type(PCC.ax)",type(self.ax))  # Debugging: Check the type of self.ax

        # print("self.PCC_x=",self.PCC_x)   # Debugging:
        busbar_hor_start = self.PCC_x
        busbar_hor = plt.Line2D((busbar_hor_start, busbar_hor_start), (self.PCC_y-self.Busbar*3/2, self.PCC_y+self.Busbar*3/2), c='black', lw=self.LineWidth*2)
        self.ax.add_line(busbar_hor)

        
        busbar_aux = plt.Line2D((busbar_hor_start, self.bus_aux+busbar_hor_start), (self.PCC_y, self.PCC_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_aux)
        
        self.PCC_end_x=self.PCC_x+self.Busbar


if __name__ == '__main__':
    fig, ax_test = plt.subplots(figsize=(15, 15))

    plot = DrawingPCC(ax_test, 0, 0,def_pos="PCCB")
    plot.draw()

    # label_input = {
    #     'active_power': 1000,
    #     'reactive_power': 300,
    #     'voltage': 345,
    #     'current': 100
    # }
    # plot.label_powerflow(label_input)

    # label_output = {
    #     'active_power': 998,
    #     'reactive_power': 330,
    #     'voltage': 330,
    #     'current': 110
    # }
    # plot.label_powerflow(label_output, busbar='right')

    # label_parameters = {
    #     'St': '1100 MVA',
    #     'Zcc': '18 %',
    #     'UL': '345 kV',
    #     'US': '360 kV',
    #     'P0': '160 kW',
    #     'Pk': '2000 kW'
    # }
    # plot.label_parameters(label_parameters)

    ax_test.axis('scaled')
    plt.axis('off')
    plt.show()
