"""
Transformer drawing
"""

import matplotlib.pyplot as plt
import numpy as np

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingTransformer:

    def __init__(self, ax, pos_x, pos_y, pos_def='network'):
        self.ax = ax

        self.Radius = 0.5 
        self.Busbar = self.Radius

        self.LineWidth = LINE_WIDTH

        self.TextStep = FONTSIZE / 80 / 2

        if pos_def == 'network':
            self.Network_x = pos_x
            self.Network_y = pos_y
        elif pos_def == 'converter':
            self.Network_x = pos_x - 3.5 * self.Radius - 2 * self.Busbar
            self.Network_y = pos_y
        else:
            self.Network_x = 0
            self.Network_y = 0

        self.Converter_y = pos_y
        self.Converter_x = 0

    def draw(self):

        busbar_left_start = self.Network_x
        busbar_links_end = busbar_left_start + self.Busbar
        busbar_left = plt.Line2D((busbar_left_start, busbar_links_end), (self.Network_y, self.Network_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_left)

        circle_left_x = busbar_links_end + self.Radius
        circle_left = plt.Circle((circle_left_x, self.Network_y), self.Radius, fill=False,lw=self.LineWidth)
        self.ax.add_patch(circle_left)

        circle_right_x = circle_left_x + 1.5 * self.Radius
        circle_right = plt.Circle((circle_right_x, self.Network_y), self.Radius, fill=False,lw=self.LineWidth)
        self.ax.add_patch(circle_right)

        busbar_right_start = circle_right_x + self.Radius
        busbar_right_end = busbar_right_start + self.Busbar
        busbar_right = plt.Line2D((busbar_right_start, busbar_right_end), (self.Network_y, self.Network_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_right)

        self.Converter_x = busbar_right_end

    def label_powerflow(self, label_dictionary, busbar='left'):

        if busbar == 'left':
            label_x = self.Network_x
            alignment = 'left'
        else:
            label_x = self.Converter_x
            alignment = 'right'

        label_y = self.Network_y


        if 'current' in label_dictionary:
            label_y = label_y + self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['current']) + ' A',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='red'
                         )
            
            
        if 'voltage' in label_dictionary:
            label_y = label_y + self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['voltage']) + ' kV',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )


        if 'reactive_power' in label_dictionary:
            label_y = label_y + self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['reactive_power']) + ' MVAr',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='green'
                         )

        if 'active_power' in label_dictionary:
            label_y = label_y + self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['active_power']) + ' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )

    def label_parameters(self, label_dictionary):
        parameters_print = ['Pcu', 'Pfe', 'Zcc', 'UC', 'UL', 'St']

        label_x = (self.Converter_x - self.Network_x) / 2
        label_y = self.Network_y + self.Radius

        for ii in parameters_print:
            if ii in label_dictionary:
                label_y = label_y + self.TextStep
                self.ax.text(label_x, label_y, ii + ': ' + str(label_dictionary[ii]),
                             horizontalalignment='center',
                             verticalalignment='center',
                             fontsize=FONTSIZE,
                             color='black'
                             )

    def label_losses(self,label_dictionary):
        label_x = (self.Converter_x)
        alignment = 'right'
        label_y = self.Network_y
        if 'Ploss' in label_dictionary:
            label_y = label_y - self.TextStep
            self.ax.text(label_x, label_y, 'Ploss='+str(label_dictionary['Ploss']) + ' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )
        if 'Qloss' in label_dictionary:
            label_y = label_y - self.TextStep    
            self.ax.text(label_x, label_y, 'Qloss='+str(label_dictionary['Qloss']) + ' MVAr',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='green'
                         )
 

    

    def label_transformer_class(self, labelstoprint,transformer_class, labels):

        label_input = {}
        label_output = {}
        label_losses = {}
        label_parameters = {}

        if "Active Power" in labels:
            # print("labelstoprint[0]",labelstoprint[0])
            # print("labelstoprint[1]",labelstoprint[1])
            # print("labelstoprint[3]",labelstoprint[3])
            label_input['active_power'] = round(labelstoprint[0]/1e6,2)
            label_output['active_power'] =  round(labelstoprint[3]/1e6,2)
         

        if "Reactive Power" in labels:
            label_input['reactive_power'] = round(labelstoprint[1]/1e6,2)
            label_output['reactive_power'] =  round(labelstoprint[4]/1e6,2)

        if "Voltage"in labels:
            label_input['voltage'] = round(abs(labelstoprint[2])/1e3,1)
            label_output['voltage'] = round(abs(labelstoprint[5])/1e3,1)

        if "Current" in labels:
            label_input['current'] = round(abs(complex(labelstoprint[0],labelstoprint[1])/(np.sqrt(3)*labelstoprint[2])),2)
            label_output['current'] = round(abs(complex(labelstoprint[3],labelstoprint[4])/(np.sqrt(3)*labelstoprint[2])),2)

        if "Losses" in labels:
            label_losses = {
            'Ploss': round((labelstoprint[3]-labelstoprint[0])/1e6,2),
            'Qloss': round((labelstoprint[4]-labelstoprint[1])/1e6,2)
            }
        
        if "Parameters" in labels:
            label_parameters = {
                'St': str(transformer_class.St/1000000) + ' MVA',
                'Zcc': str(transformer_class.Uk*100)+'%',
                'UL': str(transformer_class.UL/1000)+'kV',
                'UC': str(transformer_class.UC/1000)+'kV',
                'Pfe': str(transformer_class.lossfe/1000)+'kW',
                'Pcu': str(transformer_class.losscu/1000)+ 'kW'
            }

        self.label_powerflow(label_input)
        self.label_powerflow(label_output, busbar='right')
        self.label_losses(label_losses)
        self.label_parameters(label_parameters)







if __name__ == '__main__':
    fig, ax_test = plt.subplots(figsize=(15, 15))

    plot = DrawingTransformer(ax_test, 0, 0)
    plot.draw()

    label_input = {
        'active_power': 1000,
        'reactive_power': 300,
        'voltage': 345,
        'current': 100
    }
    plot.label_powerflow(label_input)

    label_output = {
        'active_power': 998,
        'reactive_power': 330,
        'voltage': 330,
        'current': 110
    }
    plot.label_powerflow(label_output, busbar='right')

    label_parameters = {
        'St': '1100 MVA',
        'Zcc': '18 %',
        'UL': '345 kV',
        'US': '360 kV',
        'P0': '160 kW',
        'Pk': '2000 kW'
    }
    plot.label_parameters(label_parameters)

    ax_test.axis('scaled')
    plt.axis('off')
    plt.show()
