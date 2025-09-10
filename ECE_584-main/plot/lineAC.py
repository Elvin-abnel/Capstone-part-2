"""
AC Line drawing
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingACLine:
    def __init__(self, ax, pos_x, pos_y, pos_def='PCC'):
        self.ax = ax

        self.Box_Height = 0.25
        self.Box_Width = 2*self.Box_Height
        self.Busbar = 0.5

        self.LineWidth = LINE_WIDTH

        self.TextStep = FONTSIZE / 80 / 2

        if pos_def == 'PCC':
            self.PCC_x = pos_x
            self.PCC_y = pos_y
        elif pos_def == 'XFMR':
            self.PCC_x = pos_x +self.busbar*2+self.Box_Width
            self.PCC_y = pos_y
        else:
            self.PCC_x = 0
            self.PCC_y = 0

        self.XFMR_y = pos_y
        self.XFMR_x = 0

    def draw(self):

        # print("ACLine_ax_Type",type(self.ax)) # Debugging:

        #drawing the line before the series impedance rectangle
        busbar_left_start=self.PCC_x
        busbar_left_end=busbar_left_start+self.Busbar
        busbar_left=plt.Line2D((busbar_left_start, busbar_left_end), (self.PCC_y, self.PCC_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_left)
        #drawing the series impedance rectangle
        box_series=plt.Rectangle((busbar_left_end,self.PCC_y-self.Box_Height/2),self.Box_Width,self.Box_Height, color='black', fill=False)
        self.ax.add_patch(box_series)
        #drawing the line after the series impedance rectangle
        busbar_right_start=busbar_left_end+self.Box_Width
        busbar_right_end=busbar_right_start+self.Busbar
        busbar_right=plt.Line2D((busbar_right_start, busbar_right_end), (self.PCC_y,self.PCC_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_right)
        self.XFMR_x=busbar_right_end
        #drawing the shunt components
        #drawing the left branch
        busbar_vert_left_x=busbar_left_start+self.Busbar/2
        busbar_vert_left_y_start=self.PCC_y
        busbar_vert_left_y_end=self.PCC_y-self.Busbar/2
        busbar_vert_left=plt.Line2D((busbar_vert_left_x,busbar_vert_left_x), (busbar_vert_left_y_start,busbar_vert_left_y_end),c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_vert_left)
        #drawing the left branch shunt impedance
        box_shunt_left=plt.Rectangle((busbar_vert_left_x-self.Box_Height/2,busbar_vert_left_y_end),self.Box_Width,self.Box_Height,angle=-90, color='black', fill=False)
        self.ax.add_patch(box_shunt_left)

        busbar_vert_left_x2=busbar_left_start+self.Busbar/2
        busbar_vert_left_y_start2=busbar_vert_left_y_end-self.Box_Width
        busbar_vert_left_y_end2=busbar_vert_left_y_start2-self.Busbar/2
        busbar_vert_left2=plt.Line2D((busbar_vert_left_x2,busbar_vert_left_x2), (busbar_vert_left_y_start2,busbar_vert_left_y_end2),c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_vert_left2)
        
        #drawing the right branch
        busbar_vert_right_x=busbar_right_start+self.Busbar/2
        busbar_vert_right_y_start=self.PCC_y
        busbar_vert_right_y_end=self.PCC_y-self.Busbar/2
        busbar_vert_right=plt.Line2D((busbar_vert_right_x,busbar_vert_right_x), (busbar_vert_right_y_start,busbar_vert_right_y_end),c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_vert_right)
        #drawing the right branch shunt impedance
        box_shunt_right=plt.Rectangle((busbar_vert_right_x-self.Box_Height/2,busbar_vert_right_y_end),self.Box_Width,self.Box_Height,angle=-90, color='black', fill=False)
        self.ax.add_patch(box_shunt_right)

        busbar_vert_right_x2=busbar_right_start+self.Busbar/2
        busbar_vert_right_y_start2=busbar_vert_right_y_end-self.Box_Width
        busbar_vert_right_y_end2=busbar_vert_right_y_start2-self.Busbar/2
        busbar_vert_right2=plt.Line2D((busbar_vert_right_x2,busbar_vert_right_x2), (busbar_vert_right_y_start2,busbar_vert_right_y_end2),c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_vert_right2)

    #labels "borrowed" from Xfmr plot
    def label_powerflow(self, label_dictionary, busbar='left'):

        if busbar == 'left':
            label_x = self.PCC_x
            alignment = 'left'
        else:
            label_x = self.XFMR_x
            alignment = 'right'

        label_y = self.PCC_y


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
        parameters_print = ['RL', 'XL', 'YL',
                             #'UC', 'UL', 'St'
                             ]

        label_x = (self.XFMR_x - self.PCC_x) / 2
        label_y = self.PCC_y+self.TextStep*3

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
        label_x = (self.XFMR_x)
        alignment = 'right'
        label_y = self.PCC_y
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
 

    

    def label_lineAC_class(self, line_class, labels):
        
        label_input = {}
        label_output = {}
        label_losses = {}
        label_parameters = {}

        if "Active Power" in labels:
            label_input['active_power'] = round(line_class.Ppcc/1e6,2)
            label_output['active_power'] =  round(line_class.PL[0]/1e6,2)
         

        if "Reactive Power" in labels:
            label_input['reactive_power'] = round(line_class.Qpcc/1e6,2)
            label_output['reactive_power'] =  round(line_class.QL[0]/1e6,2)

        if "Voltage"in labels:
            label_input['voltage'] = round(abs(line_class.Vpccop_mag)/1e3,1)
            label_output['voltage'] = round(abs(line_class.UL[0])/1e3,1)

        if "Current" in labels:
            label_input['current'] = round(abs(line_class.Ipcc),2)
            label_output['current'] = round(abs(line_class.IL[0]),2)

        if "Losses" in labels:
            label_losses = {
            'Ploss': round(line_class.Ploss[0]/1e6,2),
            'Qloss': round(line_class.Qloss[0]/1e6,2)
            }

        if "Parameters" in labels:    
            label_parameters = {
                'RL': str(round(np.real(line_class.Zpu*line_class.Zbase),2))+ ' Ω',
                'XL': str(round(np.imag(line_class.Zpu*line_class.Zbase),2))+ ' Ω',
                'YL': str(round(line_class.Ypu/line_class.Zbase*1e6,3))+' μSiemens',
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

    plot = DrawingACLine(ax_test, 0, 0)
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
