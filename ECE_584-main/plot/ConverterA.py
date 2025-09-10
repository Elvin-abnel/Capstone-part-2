"""
ConverterA drawing
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingConverter_A:

    def __init__(self, ax, pos_x, pos_y, pos_def='converter'):
        self.ax = ax

        self.Box_Height = 2.5
        self.Box_Width = self.Box_Height/2
        self.Busbar = 0.5
        self.sinMag=1/20

        self.LineWidth = LINE_WIDTH

        self.TextStep = FONTSIZE / 80 / 2

        if pos_def == 'converter':
            self.converter_x = pos_x
            self.converter_y = pos_y
        elif pos_def == 'ConvA':
            self.converter_x = pos_x - 3.5 * self.Radius - 2 * self.Busbar
            self.converter_y = pos_y
        else:
            self.converter_x = 0
            self.converter_y = 0

        self.ConvA_y = pos_y
        self.ConvA_x = 0

    def draw(self):
        #drawing the line before the converter box rectangle

        # print("DrawingConverterA_inside=",self.converter_x)

        busbar_left_start=self.converter_x
        busbar_left_end=busbar_left_start+self.Busbar
        busbar_left=plt.Line2D((busbar_left_start, busbar_left_end), (self.converter_y, self.converter_y), c='black', lw=self.LineWidth)
        self.ax.add_line(busbar_left)
        #drawing the converter box rectangle
        box_series=plt.Rectangle((busbar_left_end,self.converter_y-self.Box_Height/2),self.Box_Width,self.Box_Height, color='black', fill=False)
        self.ax.add_patch(box_series)
        diagonal_line1=plt.Line2D((busbar_left_end, busbar_left_end+self.Box_Width),(self.converter_y+self.Box_Height/2,self.converter_y), c='black', lw=self.LineWidth)
        self.ax.add_line(diagonal_line1)
        diagonal_line2=plt.Line2D((busbar_left_end, busbar_left_end+self.Box_Width),(self.converter_y-self.Box_Height/2,self.converter_y), c='black', lw=self.LineWidth)
        self.ax.add_line(diagonal_line2)

        #drawing the DC lines connections
        lineup=plt.Line2D((busbar_left_end+self.Box_Width/2, busbar_left_end+self.Box_Width/2),(self.converter_y+self.Box_Height/2,self.converter_y+self.Box_Height/2+self.Busbar), c='black', lw=self.LineWidth)
        linedown=plt.Line2D((busbar_left_end+self.Box_Width/2, busbar_left_end+self.Box_Width/2),(self.converter_y-self.Box_Height/2,self.converter_y-self.Box_Height/2-self.Busbar), c='black', lw=self.LineWidth)

        lineupline=plt.Line2D((busbar_left_end+self.Box_Width/2, busbar_left_end+self.Box_Width/2+self.Busbar*2),(self.converter_y+self.Box_Height/2+self.Busbar,self.converter_y+self.Box_Height/2+self.Busbar), c='black', lw=self.LineWidth)
        linedownline=plt.Line2D((busbar_left_end+self.Box_Width/2, busbar_left_end+self.Box_Width/2+self.Busbar*2),(self.converter_y-self.Box_Height/2-self.Busbar,self.converter_y-self.Box_Height/2-self.Busbar), c='black', lw=self.LineWidth)
        self.ax.add_line(lineup)
        self.ax.add_line(linedown)
        self.ax.add_line(lineupline)
        self.ax.add_line(linedownline)

        self.ConvA_x=busbar_left_end+self.Box_Width/2+self.Busbar*2


        #drawing the line after the converter box rectangle
        # busbar_right_start=busbar_left_end+self.Box_Width
        # busbar_right_end=busbar_right_start+self.Busbar
        # busbar_right_p=plt.Line2D((busbar_right_start, busbar_right_end), (self.ConvA_y+self.Box_Height/2,self.ConvA_y+self.Box_Height/2), c='black', lw=self.LineWidth)
        # self.ax.add_line(busbar_right_p)
        # busbar_right_n=plt.Line2D((busbar_right_start, busbar_right_end), (self.ConvA_y-self.Box_Height/2,self.ConvA_y-self.Box_Height/2), c='black', lw=self.LineWidth)
        # self.ax.add_line(busbar_right_n)

        #drawing the sine and the DC symbols
        sin_start_x= busbar_left_end+self.Busbar/2
        sin_start_y= self.ConvA_y#-self.Box_Height*3/8
        dc_start_y= self.ConvA_y+self.Box_Height*3/8
        dc_start_yd= self.ConvA_y-self.Box_Height*3/8

        xsin = np.arange(0, 2*np.pi, 0.1)
        ysin = np.sin(xsin)*self.sinMag+sin_start_y
        
        dcline1u=plt.Line2D((sin_start_x+self.Box_Width*3/8,sin_start_x+2*np.pi*self.sinMag+self.Box_Width*3/8),(dc_start_y+self.sinMag,dc_start_y+self.sinMag), c='black', lw=self.LineWidth)
        dcline2u=plt.Line2D((sin_start_x+self.Box_Width*3/8,sin_start_x+2*np.pi*self.sinMag+self.Box_Width*3/8),(dc_start_y-self.sinMag,dc_start_y-self.sinMag), c='black', lw=self.LineWidth)

        self.ax.add_line(dcline1u)
        self.ax.add_line(dcline2u)

        dcline1d=plt.Line2D((sin_start_x+self.Box_Width*3/8,sin_start_x+2*np.pi*self.sinMag+self.Box_Width*3/8),(dc_start_yd+self.sinMag,dc_start_yd+self.sinMag), c='black', lw=self.LineWidth)
        dcline2d=plt.Line2D((sin_start_x+self.Box_Width*3/8,sin_start_x+2*np.pi*self.sinMag+self.Box_Width*3/8),(dc_start_yd-self.sinMag,dc_start_yd-self.sinMag), c='black', lw=self.LineWidth)

        self.ax.add_line(dcline1d)
        self.ax.add_line(dcline2d)

        xsin_scaled=xsin*self.sinMag+ sin_start_x
        plt.plot(xsin_scaled, ysin, color='black', lw=self.LineWidth)
        


                

    #labels "borrowed" from Xfmr plot
    def label_powerflow(self, label_dictionary, busbar='left'):

        if busbar == 'left':
            label_x = self.converter_x-3.5*self.Busbar
            alignment = 'left'
        else:
            label_x = self.ConvA_x+3.5*self.Busbar
            alignment = 'right'

        label_y = self.converter_y


        if 'current' in label_dictionary:
            label_y = label_y + 4*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['current']) + ' A',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='red'
                         )
            
            
        if 'voltage' in label_dictionary:
            label_y = label_y + 4*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['voltage']) + ' kV',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )


        if 'reactive_power' in label_dictionary:
            label_y = label_y + 4*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['reactive_power']) + ' MVAr',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='green'
                         )

        if 'active_power' in label_dictionary:
            label_y = label_y + 4*self.TextStep
            self.ax.text(label_x, label_y, str(label_dictionary['active_power']) + ' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )

    def label_parameters(self, label_dictionary):
        parameters_print = ['Outer Modulation Index', 'Inner Modulation Index', 'Nsubmodules', 'Capacitance', 'Umax IGBT']

        label_x = (self.ConvA_x - self.converter_x) / 2
        label_y = self.converter_y+self.Box_Height

        for ii in parameters_print:
            if ii in label_dictionary:
                label_y = label_y + 4*self.TextStep
                self.ax.text(label_x, label_y, ii + ': ' + str(label_dictionary[ii]),
                             horizontalalignment='center',
                             verticalalignment='center',
                             fontsize=FONTSIZE,
                             color='black'
                             )

    def label_losses(self,label_dictionary):
        label_x = (self.ConvA_x)+4*self.Busbar
        alignment = 'right'
        label_y = self.converter_y-2.5*self.Busbar
        if 'Ploss' in label_dictionary:
            label_y = label_y - 3*self.TextStep
            self.ax.text(label_x, label_y, 'Ploss='+str(label_dictionary['Ploss']) + ' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )
        if 'Qloss' in label_dictionary:
            label_y = label_y - 3*self.TextStep  
            self.ax.text(label_x, label_y, 'Qloss='+str(label_dictionary['Qloss']) + ' MVAr',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='green'
                         )
 

    

    def label_Conv_class(self, Station, labels):

        label_input = {}
        label_output = {}
        label_losses = {}
        label_parameters = {}

        if "Active Power" in labels:
            label_input['active_power'] = round(Station.Pc/1e6,2)
            label_output['active_power'] =  round(Station.Pdc/1e6,2)
         

        if "Reactive Power" in labels:
            label_input['reactive_power'] = round(Station.Qc/1e6,2)

        if "Voltage"in labels:
            label_input['voltage'] = round(abs(Station.Uc)/1e3,1)
            label_output['voltage'] = round(abs(Station.Udc)/1e3,1)

        if "Current" in labels:
            label_input['current'] = round(abs(Station.Ic),2)
            label_output['current'] = round(abs(Station.Pdc/Station.Udc),2)

        if "Losses" in labels:
            label_losses = {
            'Ploss': round((Station.Pdc-Station.Pc)/1e6,2),
            # 'Qloss': round(line_class.Qloss[0]/1e6,2)
            }

        if "Parameters" in labels:    
            label_parameters = {
                'Outer Modulation Index': str(round(Station.Converter.Mouter,2))+ '',
                'Inner Modulation Index': str(round(Station.Converter.minner,2))+ '',
                'Nsubmodules': str(round(Station.Converter.SubmodNumb,0))+ '',
                'Capacitance': str(round(Station.Converter.submCapacit*1e3,3))+' mF',
                'Umax IGBT': str(round(Station.Converter.UIGBTmax/1e3,2))+' kV',
                #'Pcu': str(line_class.losscu/1000)+ 'kW'
            }
        
     
        self.label_powerflow(label_input)
        self.label_powerflow(label_output, busbar='right')
        self.label_losses(label_losses)
        self.label_parameters(label_parameters)

            


                




if __name__ == '__main__':
    fig, ax_test = plt.subplots(figsize=(15, 15))

    plot = DrawingConverter_A(ax_test, 0, 0)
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
