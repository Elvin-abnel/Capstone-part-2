import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys
from scipy.optimize import minimize, root
from .lineDC import DC_Line
from .HVDCStation import HVDC_Station


class HVDC_Link():
    def __init__(self) -> None:
        #Defining instances
        self.DC_line=DC_Line()
        self.StationA=HVDC_Station()
        self.StationB=HVDC_Station()

        #defining input values
        self.UpccA=0 #Rated Voltage in the PCC A (V)
        self.UpccB=0 #Rated Voltage in the PCC B (V)
        self.VpccApu=0 #Operating voltage magnitude in the PCC A for the given operational point in pu
        self.VpccAop_angle_deg=0 #Operating voltage angle in the PCC A for the given operational point (deg)
        self.VpccBpu=0 #Operating voltage magnitude in the PCC B for the given operational point in pu
        self.VpccBop_angle_deg=0 #Operating voltage angle in the PCC B for the given operational point (deg)
        self.Udc=0  #Rated Voltage of the DC System (V)
        self.QpccA=0    #Reactive power required in PCC A (VAr)
        self.PpccA=0    #Active power required in PCC A (W)
        self.PpccB=0    #Active power required in PCC B (W)
        self.QpccB=0    #Reactive power required in PCC B (VAr)

        #defining ctrl variables
        self.AHasLine=False  #Variable to check if there is a line between the XFMR and the PCC, L and PCC points in the CKT.
        self.BHasLine=False  #Variable to check if there is a line between the XFMR and the PCC, L and PCC points in the CKT.
        self.ActivePowerInputPoint=0 #Location of the power input specification (PCCA=0, DCLine=1, PCCB=2)

    

    def HVDC_Powerflow(self):

        #Asociating inputs to instances
        # print("Before assignment:")
        # print("self.StationA.Ppcc", self.StationA.Ppcc)
        # print("self.PpccA", self.PpccA)

        #definition of inputs Station A
        self.StationA.Upcc=self.UpccA
        self.StationA.Vpccop_magpu=self.VpccApu
        self.StationA.Vpccop_angle_deg=self.VpccAop_angle_deg
        self.StationA.Qpcc=self.QpccA
        self.StationA.Ppcc=self.PpccA
        self.StationA.HasLine=self.AHasLine

        #definition of inputs of DC Line
        self.StationA.Udc=self.Udc
        

        #definition of inputs Station B
        self.StationB.Upcc=self.UpccB
        self.StationB.Vpccop_magpu=self.VpccBpu
        self.StationB.Vpccop_angle_deg=self.VpccBop_angle_deg
        self.StationB.Qpcc=self.QpccB
        self.StationB.Ppcc=self.PpccB
        self.StationB.HasLine=self.BHasLine
        

        # print("self.StationA.HasLine",self.StationA.HasLine)
        # print("self.StationB.HasLine",self.StationB.HasLine)

        # print("After assignment:")
        # print("self.StationA.Ppcc",self.StationA.Ppcc)
        # print("self.PpccA",self.PpccA)
        
        
        self.StationA.PowerFlowStation()

        #definition of inputs of DC Line
        self.DC_line.Udc1=self.StationA.Udc
        self.DC_line.Pdc1=self.StationA.Pdc

        # print("DC_line.Pdc1=", self.DC_line.Pdc1/1e6) #For Printing Only
        
        self.DC_line.DCPowerFlowMono() #Power flow run up to the left side converter

        #These two lines take the voltage and power from the left side of the DC line and provide it as input to converter B(Left side)
        self.StationB.Pdc=self.DC_line.Pdc2
        self.StationB.Udc=self.DC_line.Udc2

        # New code to handle the case when StationA.Ppcc is positive
        if self.StationA.Ppcc > 0:
            # Ensure StationB.Udc remains constant
            self.StationB.Udc = self.Udc
            # print("self.StationB.Udc",self.StationB.Udc/1e3)
            # print("self.StationB.Pdc",self.StationB.Pdc/1e6)

            # Calculate the new Udc for StationA based on the fixed Udc at StationB
            self.DC_line.Udc2 = self.StationB.Udc
            self.DC_line.Pdc2 = self.StationB.Pdc
            self.DC_line.Idc = self.DC_line.Pdc2 / self.DC_line.Udc2
            self.DC_line.Udc1 = self.DC_line.Udc2 - (self.DC_line.Idc * self.DC_line.Rdc)
            self.StationA.Udc = self.DC_line.Udc1
            # print("self.StationA.Udc",self.StationA.Udc/1e3)

            # Recalculate the power flow at StationA with the new Udc
            self.StationA.PowerFlowStation()

            # Update the DC line inputs with the new Udc at StationA
            self.DC_line.Udc1 = self.StationA.Udc
            self.DC_line.Pdc1 = self.StationA.Pdc

            self.DC_line.DCPowerFlowMono()  # Recalculate power flow in the DC line

            # Update StationB with the recalculated power flow
            self.StationB.Pdc = self.DC_line.Pdc2
            self.StationB.Udc = self.DC_line.Udc2

        #     self.StationB.calculate_Ppcc_from_Pdc(-self.StationB.Pdc)
        #     self.PpccB = self.StationB.Ppcc
        # else:
        #     self.StationB.calculate_Ppcc_from_Pdc(-self.StationB.Pdc)
        #     self.PpccB = self.StationB.Ppcc
        
        self.StationB.calculate_Ppcc_from_Pdc(-self.StationB.Pdc)
        self.PpccB = self.StationB.Ppcc



        #Functions to print outputs up to the Converter B (Left Side)
        self.StationA.Converter.meter(UpccA=abs(self.VpccApu*self.UpccA), IpccA=abs(self.StationA.Ipcc), SpccA=abs(self.StationA.Spcc),
                             PpccA=self.StationA.Spcc.real, QpccA=self.StationA.Spcc.imag, UcA=abs(self.StationA.Uc), IcA=abs(self.StationA.Ic), 
                             PcA=self.StationA.Pc, QcA=self.StationA.Qc, PlossesA=self.StationA.Plosses, QlossesA=self.StationA.Qlosses)
        self.StationA.Converter.PrintConverter1()
        self.DC_line.PrintDCvariables()

        #Functions to print outputs from to the Converter B (Left Side)
        self.StationB.Converter.meter(UpccB=abs(self.VpccBpu*self.UpccB), IpccB=abs(self.StationB.Ipcc), SpccB=abs(self.StationB.Spcc),
                             PpccB=self.StationB.Spcc.real, QpccB=self.StationB.Spcc.imag, UcB=abs(self.StationB.Uc), IcB=abs(self.StationB.Ic), 
                             PcB=self.StationB.Pc, QcB=self.StationB.Qc, PlossesB=self.StationB.Plosses, QlossesB=self.StationB.Qlosses)
        self.StationB.Converter.PrintConverter1()

    
    def error_checks(self):
        if self.StationA.RectifierorInverter==self.StationB.RectifierorInverter:
            if self.StationA.RectifierorInverter==1:
                print("Error! The link can not have two inverters, one of the links converters need to be changed")
            elif self.StationA.RectifierorInverter==0:
                print("Error! The link can not have two rectifiers, one of the links converters need to be changed")
            else:
                print("Error! Choose a valid input for the type of converters either rectifier (=0) or inverter (=1)")
            sys.exit

        #Detection of redundant input of Active power
        if self.PpccA!= 0 and (self.Pdc!= 0 or self.PpccB!=0):
            print("Power in the PpccA will be used as input for the calc, Pdc and PpccB provided values will be disregarded. If Pdc is the valid input value, keep Ppcc as 0")
            self.Pdc=0
        elif self.PpccA ==0 and self.Pdc==0 and self.PpccB==0:
            print("Invalid Active power input, at least one of the values PpccA, PpccB or  Pdc must be different than zero")
            sys.exit()