import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys

class Transformer():
 #MOdel applicable only for two windings Transformer
    def __init__(self) -> None:

        #Defining Elements of the instances (Parameters)
        self.St=0 #Rated XFMR Power (VA)
        self.UL=0 #Rated Primary Voltage (V)
        self.UC=0 #Rated Secondary Voltage (V)
        self.Uk=0 #Short circuit Impedanace (%)
        self.losscu=0 #Load Losses (W)
        self.lossfe=0 #No-Load Losses (W)
        self.tapstep=0 #Size of the tap step in %
        self.tapnumber=1 #amount of tap steps
        self.tapside=1 #Location of the tap
        #Defining Elements of the instances (Variables)
        self.PL=0 #Active Power input (W)
        self.QL=0 #Reactive Power input (VAr)
        self.SL=complex(self.PL,self.QL) #(VA)
        self.IL=0 #Primary Current #A
        self.VLop_mag=0 #Operative voltage Ul #V
        self.VLop_angle_deg=0 #Operative voltage Ul angle (degrees)
        self.VLop=0+0j #Phasor operative voltage (V)
        self.PC=0 #Secondary (Converter) Active Power (W)
        self.QC=0 #Secondary (Converter) Reactive Power (VAr)
        self.SC=complex(self.PC,self.QC) #Secondary (Converter) Aparent Power (VA)
        self.IC=0 #Secondary (Converter) Current (A)
        self.tap_oper=0 #Tap position in operation
        #self.VCop=0 #Operating voltage in the secondary (Converter) (V)



    def calculate_impedance_pu(self):
        #calculating per unit losses usable per instance
        losscupu=self.losscu/self.St
        #print("losscupu=", losscupu)   #For testing only
        lossfepu=self.lossfe/self.St
        #print("lossfe=", lossfepu)   #For testing only
        #calculating shunt current in pu
        Ispu=lossfepu
        #calculating Resistance of Xfmr pu
        Rpu=losscupu/((1-Ispu)**2)
        #print("Rpu=", Rpu)   #For testing only
        #Calculating XFMR Reactance in pu
        Xpu=math.sqrt(self.Uk**2-Rpu**2)
        #print("Xpu=",Xpu) #For testing only
        #calculating Zxfmr in pu
        self.ZXFMRpu=complex(Rpu,Xpu)
        self.RSfepu=1/lossfepu
        #print("RSfepu=",self.RSfepu) #For testing only
        #Return Impedance per unit of Xfmr, No-load Losses (Fe losses), Load Losses (Cu Losses) and Shunt Resistance representing No-Load Losses 
        #return ZXFMRpu, RSfepu

    def calculate_transfer_matrix(self):
        self.calculate_impedance_pu()
        #model considers only real tap changer, no phase shifting. Transfer Matrix in per unit
        #tapside to be a future feature to choose the side where the tap is connected-----------TO BE DEVELOPED LATER--------
        #For now the tap is considered in the "right" side, so, secondary/converter side. A boolean var can be inculded in the function to swap
        #where the shunt admitances are connected to

        #tapratio calculated. Default value is 1.  -----Limits for the tap oper to be included later (tap_oper can't be bigger than tapnumber)----
        tapratio=(1+self.tapstep*self.tap_oper/100)

        #calculating shunt admitance in the tap changer side 
        YT=((1-tapratio)/tapratio**2)/self.ZXFMRpu
        #print("YT=",YT)   #For testing only
        #calculating shunt admitance in the no-tap side together with no-load loss
        YNT=((tapratio-1)/tapratio)/self.ZXFMRpu+1/self.RSfepu
        #print("YNT=",YNT)  #For testing only
        #Creating ABCD constants for the PI model of the XFMR
        A=1+self.ZXFMRpu*YT
        B=self.ZXFMRpu
        C=YT+YNT*(1+YT*self.ZXFMRpu)
        D=1+YNT*self.ZXFMRpu
        #print("A=",A,"B=", B,"C=", C,"D=", D)  #For testing only

        #self.TM=np.array([[D, -B], [-C, A]])     #NOtation with positive power coming in
        self.TM=np.array([[D, B], [C, A]])     #NOtation with positive power coming out

        #print("TM",self.TM) #For testing only
        #TransMAT=np.array([[A, B], [C, D]]) #For testing only
        #print("TransMAT",TransMAT) #For testing only
        #TransMATinv=np.linalg.inv(TransMAT) #For testing only
        #print("TransMATinv",TransMATinv) #For testing only
        #print("Zxfmrpu=",self.ZXFMRpu) #For testing only
        #print("Zxfmr=",self.ZXFMRpu*self.UL**2/self.St, "abs(Zxfmr)=",round(abs(self.ZXFMRpu*self.UL**2/self.St),2),"Ohm")#For Testing Only
        #print("YT=", YT*self.St/(self.UL**2)) #For testing only
        #print("YNT=", YNT*self.St/(self.UL**2)) #For testing only
        #return TM
        
    def XFMR_power_flow(self):
        #inputs in absolute qtys except TM in pu
        self.calculate_transfer_matrix()

        #calculating VL and SL and changing both to PU
        VLoppu=self.VLop_mag*cmath.exp((math.radians(self.VLop_angle_deg))*1j)/self.UL
        SLpu=complex(self.PL, self.QL)/self.St
        
        #calculating IL in pu
        ILpu=np.conj(SLpu/VLoppu)
        #print("IL=", ILpu) #For testing only
        #creating input voltage and current vector of operation in pu, [VL], [IL]
        INPUTMAT=np.array([[VLoppu],[ILpu]])
        #print("INPUTMAT=", INPUTMAT)  #For Testing Only
        #calculating output voltage and current vectors, that is [UCop], [IC], in pu
        OUTPUTMAT=np.dot(self.TM, INPUTMAT)
        #Calculating Output Aparent Power using the voltage and current in the secondary (converter) side
        SCComp=OUTPUTMAT[0]*np.conj(OUTPUTMAT[1])
        #print("SCComppu",SCComp)
        #returning voltage and current in the output UC and IC in pu, also returning SC and input current in pu
        return OUTPUTMAT, SCComp, ILpu
    
    def Ibase(self,SL, V): #simple function to calc Base current
        Ib=SL/(math.sqrt(3)*V)
        return Ib
    
     
    def absolute_power_flow(self):
        #Zxfmr=self.calculate_impedance_pu()
        #self.calculate_transfer_matrix(*Zxfmr)
        #self.calculate_transfer_matrix()
        #print("Zxfmr=",self.ZXFMRpu*self.UL**2/self.St)#For Testing Only
        #print("tm=",tm)  #For Testing Only
        power=self.XFMR_power_flow()
        OUTPUTMAT=power[0]
        #print("OUTPUTMAT=", OUTPUTMAT)  #For Testing Only
        SCComppu=power[1]
        #print("SCComp=", power[1])  #For Testing Only
        ILpu=power[2]
        #print("ILpu=",ILpu)  #For Testing Only
        
        #Calculating base currents
        IBL=self.Ibase(self.St,self.UL)
        #print("IBL=",IBL) #For Testing Only
        IBC=self.Ibase(self.St,self.UC)
        #print("IBC=",IBC) #For Testing Only
        
        #calculating output power in VA
        SC=SCComppu*self.St
        #print("SC=", SC) #For Testing Only

        #Calculating output values in absolute, no longer pu
        self.UCop=OUTPUTMAT[0]*self.UC
        #print("OUTPUTMAT[0]",OUTPUTMAT[0][0])   #For Testing Only
        self.UCop=self.UCop[0]
        print("self.UCop=", self.UCop)  #For Testing Only
        self.IC=OUTPUTMAT[1]*IBC
        print("self.IC",self.IC)  #For Testing Only
        #print("OUTPUTMAT[1]",OUTPUTMAT[1][0])  #For Testing Only
        #print("OUTPUTMAT[1]",OUTPUTMAT[1]*IBC)  #For Testing Only
        #print("OUTPUTMAT[1]",OUTPUTMAT[1][0]*IBC)  #For Testing Only
        self.IC=self.IC[0]
        #print("self.IC=",self.IC)  #For Testing Only
        IL=ILpu*IBL
        #Writing results in the elements of the instance
        self.IL=IL
        #print(self.IL)  #For Testing Only
        self.SC=SC
        self.PC=SC.real
        self.QC=SC.imag
        #print('UC=', self.UC)  #For Testing Only
        #print('self.UC=', self.UC)
        
        #calculate losses
        self.Qloss=self.QL-self.QC
        self.Ploss=self.PL-self.PC
        #print("SC inside the function",self.SC) #For testing only
        self.print_power_flow()

    def print_power_flow(self):
        
        #print(PowerC) #For Testing Only
        print("Input:")
        print("PL=", np.round(self.PL/(1*1e6),4),"MW")
        print("QL=", np.round(self.QL/(1*1e6),4),"MVAr")
        print("VL=", np.round(abs(self.VLop_mag)/(1*1e3),2),"kV")
        print("IL=", np.round(abs(self.IL)/(1*1e0),2),"A")

        #outputs visualization
        print("Output:")
        print("PC=", np.round(self.PC[0]/(1*1e6),4),"MW")
        print("QC=", np.round(self.QC[0]/(1*1e6),4),"MVAr")
        print("VC=", np.round(abs(self.UCop)/(1*1e3),2),"kV")
        print("IC=", np.round(abs(self.IC)/(1*1e0),2),"A")
        print("PLoss=", np.round(self.Ploss[0]/(1*1e6),4),"MW")
        print("QLoss=", np.round(self.Qloss[0]/(1*1e6),4),"MVAr")