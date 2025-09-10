"""
Symmetrical Monopole drawing
"""

# import sys
# import os

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from .lineAC import DrawingACLine
from .transformer import DrawingTransformer
from .ConverterA import DrawingConverter_A
from .lineDC import DrawingDCLine
from .ConverterB import DrawingConverterB
from .pcc import DrawingPCC

#################
FONTSIZE = 12
LINE_WIDTH = 0.8
LINE_CONNECTION = 1


#################


class DrawingSMP:
    PCCA_x: int=0
    PCCA_y: int=0

    def __init__(self, fig=None,  ax=None, AHasLine=True,BHasLine=True):
        
        self.ax = ax
        self.fig=fig
        self.Busbar = 0.5

        self.LineWidth = LINE_WIDTH
        self.TextStep = FONTSIZE / 80 / 2 *3

        self.AHasLine=AHasLine
        self.BHasLine=BHasLine

        self.StationA_Pcc=None
        self.StationA_ACLine=None
        self.StationA_XFMR=None
        self.StationA_Converter=None

        self.StationB_Pcc=None
        self.StationB_ACLine=None
        self.StationB_XFMR=None
        self.StationB_Converter=None

        self.DCLine=None
        self.DCLine_Pos=None
        self.DCLine_Neg=None

       
    def draw(self):

        # print("type(SMP.ax)",type(self.ax))  # Debugging: Check the type of self.ax

        # Draw the bus at PCCA
        self.StationA_Pcc= DrawingPCC(self.ax, self.PCCA_x, self.PCCA_y)
        self.StationA_Pcc.draw()
        pos_x = self.StationA_Pcc.PCC_end_x
        pos_y= self.StationA_Pcc.PCC_y

        # Draw the first AC Line
        if self.AHasLine:
            self.StationA_ACLine = DrawingACLine(self.ax, pos_x, pos_y)
            self.StationA_ACLine.draw()
            pos_x = self.StationA_ACLine.XFMR_x
            pos_y= self.StationA_ACLine.XFMR_y

        # Draw the first Transformer
        self.StationA_XFMR = DrawingTransformer(self.ax, pos_x, pos_y)
        self.StationA_XFMR.draw()
        pos_x = self.StationA_XFMR.Converter_x

        # Draw the first Converter (ConverterA)
        self.StationA_Converter = DrawingConverter_A(self.ax, pos_x, pos_y)
        self.StationA_Converter.draw()
        pos_x = self.StationA_Converter.ConvA_x

        # Draw the DC Line
        self.DCLine = DrawingDCLine(self.ax, pos_x, pos_y + self.StationA_Converter.Box_Height/2)
        self.DCLine.draw()
        pos_x = self.DCLine.ConvB_x
        self.DCLine.pos_y_Pos=self.DCLine.ConvA_y+self.DCLine.Busbar
        self.DCLine.pos_y_Neg=self.DCLine.ConvA_y-self.DCLine.Busbar-10*self.DCLine.Box_Height

        # print("dc_line.ConvB_x=",dc_line.ConvB_x)
        # print(" pos_x=", pos_x)

        # Draw the second Converter (ConverterB)
        self.StationB_Converter = DrawingConverterB(self.ax, pos_x, pos_y)
        self.StationB_Converter.draw()
        pos_x = self.StationB_Converter.converter_x

        # print("converterB.ConvB_x=",converterB.ConvB_x)
        # print(" pos_x=", pos_x)

        # Draw the second Transformer
        self.StationB_XFMR = DrawingTransformer(self.ax, pos_x, pos_y)
        self.StationB_XFMR.draw()
        pos_x = self.StationB_XFMR.Converter_x
        # self.PCCB_x=pos_x

        # Draw the second AC Line
        if self.BHasLine:
            self.StationB_ACLine = DrawingACLine(self.ax, pos_x, pos_y)
            self.StationB_ACLine.draw()
            pos_x = self.StationB_ACLine.XFMR_x
            # self.PCCB_x=pos_x

        # print("self.StationB_ACLine.XFMR_x=",pos_x)

        # Draw the bus at PCCA
        self.StationB_Pcc = DrawingPCC(self.ax, pos_x, pos_y, def_pos="PCCB")
        self.StationB_Pcc.draw()
        pos_x=self.StationB_Pcc.PCC_end_x-self.StationB_Pcc.Busbar
        self.PCCB_x=pos_x

        #Drawing A side
        label_x=(self.StationA_Pcc.PCC_end_x+self.StationA_Converter.ConvA_x)/2
        label_y=pos_y= self.StationA_Pcc.PCC_y+ self.StationA_Converter.Box_Height
        StationARect=patches.FancyBboxPatch((self.StationA_Pcc.PCC_end_x-self.Busbar,self.StationA_Pcc.PCC_y-self.StationA_Converter.Box_Height/2-self.Busbar),
                                   self.StationA_Converter.ConvA_x-self.Busbar/2,
                                   label_y+self.Busbar*2,
                                   boxstyle="round,pad=0.2",
                                   linestyle='--',
                                   edgecolor='cyan', 
                                   fill=False, 
                                   )
        self.ax.add_patch(StationARect)

        self.ax.text(label_x, label_y,'Station A',
                    horizontalalignment='center',
                    verticalalignment='center',
                    fontsize=FONTSIZE*1.5,
                    color='black'
                    )

        #Drawing B side
        label_x=(self.StationB_Pcc.PCC_end_x+self.DCLine.ConvB_x)/2
        label_y=pos_y= self.StationA_Pcc.PCC_y+ self.StationA_Converter.Box_Height

        StationBRect=patches.FancyBboxPatch((self.StationB_Converter.ConvB_x+self.Busbar/2,self.StationB_Pcc.PCC_y-self.StationB_Converter.Box_Height/2-self.Busbar),
                                   (self.StationB_Pcc.PCC_end_x-(self.StationB_Converter.ConvB_x+self.Busbar)-self.Busbar/2),
                                   label_y+self.Busbar*2,
                                   boxstyle="round,pad=0.2",
                                   linestyle='--',
                                   edgecolor='cyan', 
                                   fill=False, 
                                   )
        self.ax.add_patch(StationBRect)

        self.ax.text(label_x, label_y,'Station B',
                    horizontalalignment='center',
                    verticalalignment='center',
                    fontsize=FONTSIZE*1.5,
                    color='black'
                    )
        

        self.ax.axis('scaled')
        plt.axis('off')
        # plt.show()


    #labels for extremes of the Link 
    def label_powerflow(self, label_dictionary, busbar='left'):

        if busbar == 'left':
            label_x = self.PCCA_x
            alignment = 'left'
        else:
            label_x = self.PCCB_x
            alignment = 'right'

        label_y = self.PCCA_y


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
    #labels for the DC of the Link 
    def label_Power_Flow_DC(self, label_dictionary, Neg, busbar='left'):
        
        if busbar == 'left':
            label_x = self.DCLine.ConvA_x
            alignment = 'left'
        else:
            label_x = self.DCLine.ConvB_x
            alignment = 'right'

        label_y = self.PCCA_y
        label_y_pos=self.DCLine.pos_y_Pos
        label_y_neg=self.DCLine.pos_y_Neg

        if 'current' in label_dictionary:
            label_y_pos=label_y_pos+self.TextStep
            self.ax.text(label_x,label_y_pos,str(label_dictionary['current'])+' A',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='red'
                         )
            
            #Drafting the current arrow
            if Neg:
                current_arrow_pos=plt.arrow(label_x,self.DCLine.pos_y_Pos, self.DCLine.Busbar,0,
                                            color='red',
                                            head_width=3*LINE_WIDTH/20,
                                            length_includes_head=True
                                            )
            else:
                current_arrow_pos=plt.arrow(label_x+self.DCLine.Busbar,self.DCLine.pos_y_Pos, (-1)*self.DCLine.Busbar,0,
                                            color='red',
                                            head_width=3*LINE_WIDTH/20,
                                            length_includes_head=True
                                            )

            
        if 'voltage' in label_dictionary:
            label_y_pos=label_y_pos+self.TextStep
            self.ax.text(label_x,label_y,str(label_dictionary['voltage'])+' kV',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )
            self.ax.text(self.DCLine.ConvA_x,self.PCCA_y+self.DCLine.Box_Width,"+",
                         horizontalalignment='left',
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )
            self.ax.text(self.DCLine.ConvA_x,self.PCCA_y-self.DCLine.Box_Width,"-",
                         horizontalalignment='left',
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )
            self.ax.text(self.DCLine.ConvB_x,self.PCCA_y+self.DCLine.Box_Width,"+",
                         horizontalalignment='right',
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )
            self.ax.text(self.DCLine.ConvB_x,self.PCCA_y-self.DCLine.Box_Width,"-",
                         horizontalalignment='right',
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='blue'
                         )
            
        if 'active_power' in label_dictionary:
            label_y_pos=label_y_pos+self.TextStep
            self.ax.text(label_x,label_y_pos,str(label_dictionary['active_power'])+' MW',
                         horizontalalignment=alignment,
                         verticalalignment='center',
                         fontsize=FONTSIZE,
                         color='magenta'
                         )

    #labels for the losses
    def label_losses(self,label_dictionary):
        label_x = (self.PCCB_x)
        alignment = 'right'
        label_y = self.PCCA_y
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
    #labels for power flow of the converters
    def label_converters(self, label_dictionary, busbar='left'):

            if busbar == 'left':
                label_x = self.StationA_XFMR.Converter_x+self.Busbar
                alignment = 'right'
            else:
                label_x = self.StationB_Converter.converter_x-self.Busbar
                alignment = 'left'

            label_y = self.PCCA_y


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
        

    def label_SMP_class(self, SMP_class, labels, labels2):
        
        label_input = {}
        label_output = {}
        label_DC_input = {}
        label_DC_output = {}
        label_converterA= {}
        label_converterB= {}

        if "Power" in labels:
            if "PCC" in labels2:
                label_input['active_power'] = round(SMP_class.PpccA / 1e6, 2)
                label_input['reactive_power'] = round(SMP_class.QpccA / 1e6, 2)
                label_output['active_power'] = round(SMP_class.PpccB / 1e6, 2)
                label_output['reactive_power'] = round(SMP_class.QpccB / 1e6, 2)
            if "DC" in labels2:    
                label_DC_input['active_power'] = round(abs(SMP_class.StationA.Pdc)/1e6, 2)
                label_DC_output['active_power'] = round(abs(SMP_class.DC_line.Pdc2)/1e6, 2)
            if "Converter" in labels2:
                label_converterA['active_power']= round(SMP_class.StationA.Pc / 1e6, 2)
                label_converterA['reactive_power']=round(SMP_class.StationA.Qc / 1e6, 2)
                label_converterB['active_power']=round(SMP_class.StationB.Pc / 1e6, 2)
                label_converterB['reactive_power']=round(SMP_class.StationB.Qc / 1e6, 2)

            # print(label_input)

        if "Voltages" in labels:
            if "PCC" in labels2:
                label_input['voltage'] = round(abs(SMP_class.VpccApu * SMP_class.UpccA) / 1e3, 1)
                label_output['voltage'] = round(abs(SMP_class.VpccBpu * SMP_class.UpccB) / 1e3, 1)
            if "DC" in labels2: 
                label_DC_input['voltage'] = round(abs(SMP_class.StationA.Udc)/1e3, 1)
                label_DC_output['voltage'] = round(abs(SMP_class.StationB.Udc)/1e3, 1)
            if "Converter" in labels2:
                label_converterA['voltage']= round(abs(SMP_class.StationA.Uc) / 1e3, 1)
                label_converterB['voltage']= round(abs(SMP_class.StationB.Uc) / 1e3, 1)


        Neg=False
        if "Currents" in labels:
            if "PCC" in labels2:
                label_input['current'] = round(abs(SMP_class.StationA.Ipcc), 2)
                label_output['current'] = round(abs(SMP_class.StationB.Ipcc), 2)
            if "DC" in labels2: 
                label_DC_input['current'] = round(abs(SMP_class.DC_line.Idc), 2)
                if SMP_class.DC_line.Idc<0:
                    Neg=True
                else:
                    Neg=False
            if "Converter" in labels2:
                label_converterA['current']= round(abs(SMP_class.StationA.Ic), 1)
                label_converterB['current']= round(abs(SMP_class.StationB.Ic), 1)

            
            

        self.label_powerflow(label_input)
        self.label_powerflow(label_output, busbar='right')
        self.label_Power_Flow_DC(label_DC_input,Neg)
        self.label_Power_Flow_DC(label_DC_output, Neg, busbar='right')
        self.label_converters(label_converterA)
        self.label_converters(label_converterB, busbar='right')

        label_losses = {
            # 'Ploss': round(SMP_class.Ploss[0] / 1e6, 2),
            # 'Qloss': round(SMP_class.Qloss[0] / 1e6, 2)
        }
        self.label_losses(label_losses)

            


                




if __name__ == '__main__':
    

    fig, ax_test = plt.subplots(figsize=(10, 10))

    plot = DrawingSMP(fig,ax_test, 0, 0)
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
    #plt.axis('off')
    plt.show()
