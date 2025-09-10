"""
DC Line drawing
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingDCLine:
    def __init__(self, ax, pos_x, pos_y, pos_def='ConvA'):
        self.ax = ax

        self.Box_Height = 0.25
        self.Box_Width = 2*self.Box_Height
        self.Busbar = 0.5

        self.LineWidth = LINE_WIDTH

        self.TextStep = FONTSIZE / 80 / 2

        if pos_def == 'ConvA':
            self.ConvA_x = pos_x
            self.ConvA_y = pos_y
        elif pos_def == 'ConvB':
            self.ConvA_x = pos_x - 3.5 * self.Radius - 2 * self.Busbar
            self.ConvA_y = pos_y
        else:
            self.ConvA_x = 0
            self.ConvA_y = 0

        self.ConvB_y = pos_y
        self.ConvB_x = 0

    def draw(self):
        #drawing the line before the series impedance rectangle

        busbar_left_start=self.ConvA_x
        busbar_left_end=busbar_left_start+self.Busbar*5

        # print("busbar_left_start=",busbar_left_start)
        # print("busbar_left_end=",busbar_left_end)

        busbar_left=plt.Line2D((busbar_left_start, busbar_left_end), (self.ConvA_y+self.Busbar, self.ConvA_y+self.Busbar), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_left)
        #drawing the series impedance rectangle
        box_series=plt.Rectangle((busbar_left_end,self.ConvA_y-self.Box_Height/2+self.Busbar),self.Box_Width,self.Box_Height, color='black', fill=False)
        self.ax.add_patch(box_series)

        #drawing the line after the series impedance rectangle
        busbar_right_start=busbar_left_end+self.Box_Width
        busbar_right_end=busbar_right_start+self.Busbar*5
        busbar_right=plt.Line2D((busbar_right_start, busbar_right_end), (self.ConvA_y+self.Busbar,self.ConvA_y+self.Busbar), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_right)
        self.ConvB_x=busbar_right_end

        # print("busbar_right_start=",busbar_right_start)
        # print("busbar_right_end=",busbar_right_end)

        #drawing the line underneath
        line_below_start=self.ConvA_x
        line_below_end=busbar_right_end
        line_underneath=plt.Line2D((line_below_start, line_below_end), (self.ConvA_y-10*self.Box_Height-self.Busbar,self.ConvA_y-10*self.Box_Height-self.Busbar), c='black', lw=self.LineWidth)
        self.ax.add_line(line_underneath)
        

    #labels "borrowed" from Xfmr plot
    def label_powerflow(self, label_dictionary, busbar='left'):

        if busbar == 'left':
            label_x = self.ConvA_x
            alignment = 'left'
        else:
            label_x = self.ConvB_x
            alignment = 'right'

        label_y = self.ConvA_y-2*self.TextStep


        if 'current' in label_dictionary:
            label_y = label_y + 2*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['current']) + ' A',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='red'
                         )
            
            
        if 'voltage' in label_dictionary:
            label_y = label_y + 2*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['voltage']) + ' kV',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )


        if 'reactive_power' in label_dictionary:
            label_y = label_y + 2*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['reactive_power']) + ' MVAr',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='green'
                         )

        if 'active_power' in label_dictionary:
            label_y = label_y + 2*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['active_power']) + ' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )

    def label_parameters(self, label_dictionary):
        parameters_print = ['Rdc']

        label_x = (self.ConvB_x - self.ConvA_x) / 2
        label_y = self.ConvA_y-2*self.TextStep

        for ii in parameters_print:
            if ii in label_dictionary:
                label_y = label_y + 2*self.TextStep
                self.ax.text(label_x, label_y, ii + ': ' + str(label_dictionary[ii]),
                             horizontalalignment='center',
                             verticalalignment='center',
                             fontsize=FONTSIZE,
                             color='black'
                             )

    def label_losses(self,label_dictionary):
        label_x = (self.ConvB_x)
        alignment = 'right'
        label_y = self.ConvA_y-2*self.TextStep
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
 

    

    def label_lineDC_class(self, Link, labels):
        label_input = {}
        label_output = {}
        label_losses = {}
        label_parameters = {}

        if "Active Power" in labels:
            label_input['active_power'] = round(Link.StationA.Pdc/1e6,2)
            label_output['active_power'] =  round(Link.StationB.Pdc/1e6,2)
         

        if "Voltage"in labels:
            label_input['voltage'] = round(abs(Link.StationA.Udc)/1e3,1)
            label_output['voltage'] = round(abs(Link.StationB.Udc)/1e3,1)

        if "Current" in labels:
            label_input['current'] = round(abs(Link.StationA.Converter.Idc),2)
            # label_output['current'] = round(abs(line_class.IL[0]),2)

        if "Losses" in labels:
            label_losses = {
            'Ploss': round((abs(Link.StationA.Pdc+Link.StationB.Pdc))/1e6,2),
            }

        if "Parameters" in labels:    
            label_parameters = {
                'Rdc': str(round(Link.DC_line.RToper,2))+ ' Ω',
                # 'XL': str(round(np.imag(line_class.Zpu*line_class.Zbase),2))+ ' Ω',
                # 'YL': str(round(line_class.Ypu/line_class.Zbase*1e6,3))+' μSiemens',
                #'UC': str(line_class.UC/1000)+'kV',
                #'Pfe': str(line_class.lossfe/1000)+'kW',
                #'Pcu': str(line_class.losscu/1000)+ 'kW'
            }
        
     
        self.label_powerflow(label_input)
        self.label_powerflow(label_output, busbar='right')
        self.label_losses(label_losses)
        self.label_parameters(label_parameters)

            


                




if __name__ == '__main__':
    fig, ax_test = plt.subplots(figsize=(15, 15))

    plot = DrawingDCLine(ax_test, 0, 0)
    plot.draw()

    label_input = {
        'active_power': 1000,
        #'reactive_power': 300,
        'voltage': 345,
        'current': 100
    }
    plot.label_powerflow(label_input)

    label_output = {
        'active_power': 998,
        #'reactive_power': 330,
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
