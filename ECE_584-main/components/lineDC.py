import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys


class DC_Line():
    def __init__(self  ) ->None:
        #Defining Elements of the instances (Parameters) 
        self.RdcCondin=0  #Conductor resistance input @20C (ohm/km) or (ohm/kft)
        self.RdcCond=0  #Conductor resistance input @20C (ohm/km) or (ohm/mi)
        self.radius=0 #conductor radius
        self.poles=2 #Number of poles
        self.Pole1Cord=(0,0) #Coordinates pole 1
        self.Pole2Cord=(0,0) #Coordinates pole 2
        self.TempOps=75 #TL operation temperature
        self.TempRef=20 #TL Conductor Temperature of referance
        self.alpha=0.00403 #Resistance Thermal Coeficient (1/K) (Aluminum as reference)
        self.InputType=0 # Type of input for the Transmission Line Parameters. --->0=geometric inputs --->1=R,L,C inputs
        self.ro=100 #Average Resistivity area (ohm-m)
        self.GroundElectrode=0 #Resistance of ground electrode (ohm)
        self.Length=0 #Length (mi) or (km)
        self.LengthUnit="mi"  #Length Unit
        self.CktAmpacity=0 #Ampacity of the ckt (A)
        
        #Defining Elements of the instances (Inputs)
        self.Udc1=0  #Rated DC voltage in the source (V)
        self.Idc=0  #Rated DC current in the source (A)
        self.Pdc1=0 #Rated DC power in the source ()
        self.Udc2=0  #Rated DC voltage in the source
        self.Pdc2=0  #Rated DC power in the source


    def Resistance(self):

        if self.LengthUnit=="mi":
            self.RdcCond=self.RdcCondin/0.189394
        else:
             self.RdcCond=self.RdcCondin
            

        self.RToper=self.RdcCond*(1+self.alpha*(self.TempOps-self.TempRef))
        if self.poles==2:
            self.Rdc=self.RToper*self.Length*self.poles
        elif self.poles==1:
            self.Rdc=self.RToper*self.Length+self.GroundElectrode


    def DCPowerFlowMono(self):
        self.Resistance()
        self.Idc=self.Pdc1/self.Udc1

        # print("self.Idc",self.Idc) #For testing Only

        self.Udc2=self.Udc1+self.Idc*self.Rdc

        # print("self.Udc2",self.Udc2) #For testing Only

        self.Pdc2=(self.Udc2*self.Idc)  #Multiplied per -1 to change from load to generation

    def PrintDCvariables(self):
        self.meter(Udc1=self.Udc1, Pdc1=self.Pdc1, Idc=self.Idc, Udc2=self.Udc2,  Pdc2=self.Pdc2)

    def meter(self,**kwargs): #function to round, convert to kilos and Megas for the variables
        #x=0
        #print(V)
        for name, value in kwargs.items():
            unit=""
            FirstChar=name[0]
            match FirstChar:
                case "U":
                    unit="V"
                case "V":
                    unit="V"
                case "P":
                    unit="W"
                case "I":
                    unit="A"
                case "Q":
                    unit="VAr"
                case "S":
                    unit="VA"
            
            if abs(value)>1000 and abs(value)<1000000 and not unit=="A":
                value=np.round(value/1000,2)
                print(f"{name}={value} k{unit}")
            elif  abs(value)>1000000:
                value=np.round(value/1000000, 2)
                print(f"{name}={value} M{unit}")
            elif abs(value)>10000 and abs(value)<1000000 and unit=="A":
                value=np.round(value/1000,2)
            else:
                value=np.round(value, 2)
                print (f"{name}={value} {unit}")