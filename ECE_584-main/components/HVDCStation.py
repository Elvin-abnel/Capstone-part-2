import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys
from scipy.optimize import minimize, root

#importing classes
from .lineAC import AC_Line
from .transformer import Transformer
from .converter import Converter
from .lineDC import DC_Line

class HVDC_Station():
    def __init__(self) -> None:
        #Defining instances
        self.AC_Line=AC_Line()
        self.Transformer=Transformer()
        self.Converter=Converter()
        self.DC_line=DC_Line()
        

        #defining input values
        self.Upcc=0 #Rated Voltage in the PCC (V)
        self.Vpccop_magpu=0 #Operating voltage magnitude in the PCC for the given operational point in pu
        self.Vpccop_angle_deg=0 #Operating voltage angle in the PCC for the given operational point (deg)
        self.Udc=0  #Rated Voltage of the DC System (V)
        self.Qpcc=0    #Reactive power required in PCC (VAr)
        self.Ppcc=0     #Active power in pcc (W)
        self.Pdc=0     #Active power in DC (W)
        self.Pc=0    #Active Power in Converter (MW)


        #defining ctrl variables
        self.HasLine=False  #Variable to check if there is a line between the XFMR and the PCC, L and PCC points in the CKT.
        self.RectifierorInverter=0 #Rectifier or inverter (Rectifier=0, Inverter=1)
        self.ctrl=0



    def PowerFlowStation(self):
        # self.ValidatingLineInput()

        # print("Inside PowerFlowStation",self.HasLine)
        
        ####Calculating the INPUT VECTOR in the sending end        
        self.Spcc=complex(self.Ppcc, self.Qpcc)
        self.Vpcc=self.Vpccop_magpu*cmath.exp((math.radians(self.Vpccop_angle_deg))*1j)
        self.Ipccpu=np.conj((self.Spcc/self.Transformer.St)/(self.Vpcc))
        self.INPUTMAT=np.array([[self.Vpcc],[self.Ipccpu]])

        if self.HasLine:
            #Providing inputs to the Line inside the class
            self.AC_Line.Upcc=self.Upcc
            self.AC_Line.Qpcc=self.Qpcc
            self.AC_Line.Ppcc=self.Ppcc
            self.AC_Line.Vpccop_mag=self.Vpccop_magpu*self.Upcc
            self.AC_Line.Vpccop_angle_deg=self.Vpccop_angle_deg
            
            #Code to guaranteee that Line and XFMR use the same bases for matrix fransfer impedanc calc
            self.Transformer.UL=self.AC_Line.Upcc
            self.AC_Line.Sbase=self.Transformer.St
            # print("self.Transformer.S",self.Transformer.St)

            #Cascading the Transfer impedances from Line and XFMR for easeness of calculation (We engineers are Lazy)
            self.AC_Line.transfer_matrix()
            self.AC_Line.absolute_power_flow()

            self.Transformer.calculate_transfer_matrix()
            
            #print("self.Transformer.TM",self.Transformer.TM )  #FOR TESTING ONLY
            #print("self.AC_Line.TM",self.AC_Line.TM )  #FOR TESTING ONLY
            
            self.OUTPUTMATLine=np.dot(self.AC_Line.TM, self.INPUTMAT)
            self.OUTPUTMAT=np.dot(self.Transformer.TM,self.OUTPUTMATLine)

            self.TM=np.dot(self.AC_Line.TM,self.Transformer.TM)
            
            # print("self.TM_With Line",self.TM)   #FOR TESTING ONLY

                   
        else:
            #Providing inputs to the XFMR inside the class
            self.Transformer.UL=self.Upcc
            self.Transformer.QL=self.Qpcc
            self.Transformer.PL=self.Ppcc
            self.Transformer.VLop_mag=self.Vpccop_magpu*self.Upcc
            self.Transformer.VLop_angle_deg=self.Vpccop_angle_deg
            
            self.Transformer.calculate_transfer_matrix()

            self.TM=self.Transformer.TM

            self.OUTPUTMAT=np.dot(self.Transformer.TM, self.INPUTMAT)

            
        # print("self.Spcc=", self.Spcc)   #FOR TESTING ONLY
        # print("type: self.Spcc=", type(self.Spcc))   #FOR TESTING ONLY


        # print("TM.XFMR=",self.Transformer.TM)
        # print("self.Vpcc",self.Vpcc )
        # print("INPUTMAT", self.INPUTMAT)   #FOR TESTING ONLY
        # print("self.TM", self.TM)   #FOR TESTING ONLY

        # self.OUTPUTMAT=np.dot(self.TM, self.INPUTMAT)

        #print("OUTPUTMAT", self.OUTPUTMAT)   #FOR TESTING ONLY

        self.Sc=self.OUTPUTMAT[0][0]*np.conj(self.OUTPUTMAT[1][0])*self.Transformer.St
        self.Pc=self.Sc.real
        self.Qc=self.Sc.imag
        self.Icbase=self.AC_Line.Ibase(self.Transformer.St,self.Transformer.UC)
        self.Ic=self.OUTPUTMAT[1][0]*self.Icbase
        self.Uc=self.OUTPUTMAT[0][0]*self.Transformer.UC

        # print("self.Uc",self.Uc)
        # print("self.OUTPUTMAT[0][0]",abs(self.OUTPUTMAT[0][0]))
        # print("self.Transformer.UC",self.Transformer.UC)


        self.Ipcc=np.conj(self.Spcc/(self.Vpcc*self.Upcc*np.sqrt(3)))

        # print("self.Sc", self.Sc)
        
        #Test power losses 
        #self.Test_Reactive_Power_XFMR() #FOR TESTING ONLY
        #if self.HasLine==1: #FOR TESTING ONLY
        #    self.Test_Reactive_Power_Line() #FOR TESTING ONLY

        #Calculation of the Losses in the station
        self.Plosses=self.Ppcc-self.Pc  #Not including converter's yet
        self.Qlosses=self.Qpcc-self.Qc  #Not including converter's yet

        #Contribution of the converter
        self.Converter.Udc=self.Udc
        self.Converter.Pc=self.Pc
        self.Converter.Uc=abs(self.Uc)
        self.Converter.UcAngle=np.angle(self.Uc,deg=True)
        self.Converter.Qc=self.Qc
        self.Converter.Pdc=self.Pdc
        #print("self.Station.Pdc",self.Pdc/1e6) #FOR TESTING ONLY

        if self.Ppcc<0:
            self.Converter.RecorInv=0
        else:
            self.Converter.RecorInv=1

        


        #print(self.Converter.RecorInv)

        self.Converter.Conver()
        self.Pdc=self.Converter.Pdc
        
        



        #print("self.Stationx.Pdc=",self.Pdc/1e6) #FOR TESTING ONLY

        #self.PrintVariables() #FOR TESTING ONLY

    def calculate_Ppcc_from_Pdc(self, Pdc):
        #print("Test_iter_Pdc",Pdc/1e6, "MW")
        #"""Calculate Ppcc based on Pdc using scipy.optimize.root."""
        ctrl=0
        def equation(Ppcc):
            self.Ppcc = Ppcc[0]
            # self.ctrl=self.ctrl+1
            # print("Ppcc[0]-inter function",Ppcc[0]/1e6, "MW")
            # print("self.Ppcc-inter function",self.Ppcc/1e6, "MW")
            # print("self.Pc-inter function",self.Pc/1e6, "MW")
            # print("type:self.Ppcc-inter function",type(self.Ppcc/1e6))
            # print("type:Ppcc",type(Ppcc/1e6))
            self.PowerFlowStation()
            # print("internal impedance TM PpccfromPdc", self.AC_Line.TM) 
            # print("Pdc",(Pdc)/1e6)
            # print("self.Pdc - Pdc",(self.Pdc - Pdc)/1e6)
            return abs(self.Pdc - Pdc)

        if Pdc>=0: 
            initial_guess = Pdc*(0.8)  # Initial guess for Ppcc
        elif Pdc<0:
            initial_guess = Pdc*(1.2)  # Initial guess for Ppcc

        solution = root(equation, initial_guess, method='hybr', tol=1e-6)
        if solution.success:
            self.Ppcc = solution.x[0]
            #print(type(self.Ppcc))
            #print(self.Ppcc/1e6)
            #self.Ppcc=self.Ppcc[0]
            return self.Ppcc
        else:
            raise ValueError("Root finding did not converge")
        



    def PrintVariables(self):
        self.Converter.meter(Upcc=abs(self.Vpcc*self.Upcc), Ipcc=abs(self.Ipcc), Spcc=abs(self.Spcc),
        Ppcc=self.Spcc.real, Qpcc=self.Spcc.imag, Uc=abs(self.Uc), Ic=abs(self.Ic), Pc=self.Pc, Qc=self.Qc,
        Plosses=self.Plosses, Qlosses=self.Qlosses)
            
    

    def Test_Reactive_Power_XFMR(self): #FOR TESTING ONLY
        #Test power reactive XFMR
        #self.Transformer.ZFMR_L=self.Transformer.ZXFMRpu*(self.Upcc**2/self.Transformer.St)
        print("ZFMR_pu=",round(abs(self.Transformer.ZXFMRpu),2))
        print("ZFMR_pu=",self.Transformer.ZXFMRpu)
        Zbasepcc=((self.Upcc*1e3)**2)/self.Transformer.St
        ZFMR=self.Transformer.ZXFMRpu*Zbasepcc
        print("ZFMR=",ZFMR)
        print("Zbasepcc=",Zbasepcc)
        print("ZFMR_L=",round(abs(self.Transformer.ZXFMRpu*((self.Upcc*1e3)**2/self.Transformer.St)),2), "ohm")
        
        print("Ipcc=",self.Ipcc)

        SlossesXfmr=abs(self.Ipcc)**2*ZFMR
        print("SlossesXfmr=",3*SlossesXfmr/1e6, "MVA")    
    
    def Test_Reactive_Power_Line(self): #FOR TESTING ONLY
        #Test power Line
        print("ZLine_pu=",round(abs(self.AC_Line.Zpu),2))
        print("ZLine_pu=",self.AC_Line.Zpu)
        
        ZLine=self.AC_Line.Zpu*self.AC_Line.Zbase
        YLine=self.AC_Line.Ypu/self.AC_Line.Zbase
        print("ZLine=",ZLine)
        print("self.Zbase=",self.AC_Line.Zbase)
        print("Line_L=",round(abs(ZLine),2), "ohm")
        
        #print("Ipcc=",self.Ipcc)

        SlossesLine=abs(self.Ipcc)**2*ZLine+abs(self.Vpcc)**2/YLine
        print("SlossesLine=",3*SlossesLine/1e6, "MVA")   