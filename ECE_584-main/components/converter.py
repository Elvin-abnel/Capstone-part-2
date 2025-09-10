import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys
from scipy.optimize import minimize, root

class Converter():
    def __init__(self  ) ->None:
        self.Pc=0   #AC Active Power (W)
        self.Qc=0   #AC Reactive Power (VAr)
        self.Pdc=0 #DC Power (W)
        self.Udc=0 #DC Voltage (V)
        self.Uc=0   #AC Voltage (V)
        self.UcAngle=0 #AC Voltage angle (deg)
        self.Mouter=0 #Outer Modulation Index
        self.minner=0 #Inner Modulation Index
        self.PLosses=0 #Power Losses (W)  #To implement later
        self.Qlosses=0  #Reactive power losses in the converter due to the reactors (VAr)
        self.PLossespu=0.01 #Power Losses in pu
        self.UIGBTmax=2600  #Maximum voltage per IGBT (V)
        self.Frequency=60   #Power frequency (Hz)
        self.submCapacit=10*1e-3    #Capacitance in the submodules (F)
        self.Optimize_Voltage=0     #binary variable to Optimize the voltage based on an input of given input of the outer Modulation factor. Variable equal to 1.
        self.RecorInv=0    #Rectifier if 0, Inverter if 1

    def Conver(self):

        Pc=self.Pc
        Pdc=self.Pdc
        # print(" Pc", Pc/1e6, "MW" )
        # print(" Pdc", Pdc/1e6, "MW" )

        #Calculation of initial number of submodules
        self.SubmodNumb=round(self.Udc/2/self.UIGBTmax,0)

        #If to calculate if the submodules are even or odd. Recomendation from CIGRE book to use even numbers
        if self.SubmodNumb % 2==0:
            pass
        else:
            self.SubmodNumb=self.SubmodNumb+1

        #print("InitSubmodNumb=", self.SubmodNumb)   #For testing ONLY

        #script to create the AC voltages in the time domain using inputs 
        periods=2
        self.omega=2*np.pi*self.Frequency
        #range_plot=periods/self.Frequency
        range_plot=periods*2*np.pi#/self.omega
        #print("range plot=", range_plot) #For testing only
        sampling=512
        
        
        x=np.linspace(0,range_plot,int(sampling))
        #print("x",x)
        #Voltages in the time domain
        #self.uc_1=np.sqrt(2/3)*self.Uc*(np.cos((x+np.deg2rad(self.UcAngle))*omega)-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle))*omega))
        #self.uc_2=np.sqrt(2/3)*self.Uc*(np.cos(((x+np.deg2rad(self.UcAngle))+120*np.pi/180)*omega)-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle))*omega))
        #self.uc_3=np.sqrt(2/3)*self.Uc*(np.cos(((x+np.deg2rad(self.UcAngle))-120*np.pi/180)*omega)-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle))*omega))
        #voltages in radians, not time domain
        #self.uc_1=np.sqrt(2/3)*self.Uc*(np.cos(x)-1/6*np.cos(3*(x)))
        #self.uc_2=np.sqrt(2/3)*self.Uc*(np.cos(((x)+120*np.pi/180))-1/6*np.cos(3*((x))))
        #self.uc_3=np.sqrt(2/3)*self.Uc*(np.cos(((x)-120*np.pi/180))-1/6*np.cos(3*((x))))
        
        #calculating the initial UC voltage, seed
        self.Calculate_uc_unit(x)
        self.uc_1, self.uc_2, self.uc_3=self.Calculate_uc(self.Uc)

        #calculating fundamental and third harmonic waves           #####FOR TESTING ONLY#####
        #self.uc_1f=np.sqrt(2/3)*self.Uc*(np.cos((x+np.deg2rad(self.UcAngle))))
        #self.uc_13f=(-self.Uc)/6*np.cos(3*(x+np.deg2rad(self.UcAngle)))
                
        #Recalculating Uc based on the M outer index------OPTIONAL ALGORITHM----
        if self.Optimize_Voltage==0:
            self.Mouter=np.max(np.concatenate((self.uc_1, self.uc_2, self.uc_3)))/(self.Udc/2)
        elif self.Optimize_Voltage==1:
            self.Uc=self.findingMouter()
            self.uc_1, self.uc_2, self.uc_3=self.Calculate_uc(self.Uc)
        else:
            print("Please select a valid option for the "'Optimize_Voltage'" variable, 0 or 1")
            sys.exit()
        
        #print("mouter=", self.Mouter)

        #Calculating the six voltages in the phase legs
        self.u_1p=self.Udc/2-self.uc_1
        self.u_1n=(self.Udc/2+self.uc_1)
        self.u_2p=self.Udc/2-self.uc_2
        self.u_2n=(self.Udc/2+self.uc_2)
        self.u_3p=self.Udc/2-self.uc_3
        self.u_3n=(self.Udc/2+self.uc_3)

        #self.Utest=self.u_1p+self.u_1n #FOR TESTING ONLY
        #self.Utest1=self.uc_1+self.uc_2+self.uc_3 #FOR TESTING ONLY
        #print(self.Utest1)

        #print("self.converter.Pdc", self.Pdc/1e6) #FOR TESTING ONLY

        #Conditional for the Converter losses           ####To develop better later####

        if Pdc>0:
            self.Pc=Pdc*(1-self.PLossespu)
        if Pdc<0:
            self.Pc=Pdc*(1+self.PLossespu)

        if Pc>0:
            self.Pdc=Pc*(1+self.PLossespu)
        if Pc<0:
            self.Pdc=Pc*(1-self.PLossespu)

        #if self.RecorInv==0:
            #if self.Pc==0:
                #self.Pc=self.Pdc*(1+self.PLossespu)
            #elif self.Pdc==0:
                #self.Pdc=self.Pc/(1+self.PLossespu)
        #elif self.RecorInv==1:
            #if self.Pc==0:
                #self.Pc=self.Pdc*(1-self.PLossespu)
            #elif self.Pdc==0:
                #self.Pdc=self.Pc/(1-self.PLossespu)

        # print("self.Converter.Pc", self.Pc/1e6) #FOR TESTING ONLY
        # print("self.Converter.Pdc", self.Pdc/1e6) #FOR TESTING ONLY

        # self.Pc=Pc
        # self.Pdc=Pdc

        #calculating the currents
        #calculate the phasor current
        #self.Pc=self.Pdc*(1+self.PLossespu)
        self.Sc=complex(self.Pc,self.Qc)
        self.Ic=np.conjugate(self.Sc/(self.Uc*cmath.sqrt(3)*cmath.exp(1j*np.deg2rad(self.UcAngle))))
        self.ICangle=cmath.phase(self.Ic)
        self.ICmag=abs(self.Ic)
        

        #print("Ic=", self.Ic)#For TESTING ONLY
        #print("Icmag=", self.ICmag)#For TESTING ONLY
        #print("phase.Ic=", np.rad2deg(self.ICangle)) #For TESTING ONLY

        #calculting AC input currents in the time domain
        #self.ic1=cmath.sqrt(2)*self.ICmag*np.cos((x+self.ICangle)*self.omega)
        #self.ic2=cmath.sqrt(2)*self.ICmag*np.cos((x+self.ICangle+120*np.pi/180)*self.omega)
        #self.ic3=cmath.sqrt(2)*self.ICmag*np.cos((x+self.ICangle-120*np.pi/180)*self.omega)

        #calculting AC input currents in the radians
        self.ic1=cmath.sqrt(2)*self.ICmag*np.cos((x-self.ICangle))
        self.ic2=cmath.sqrt(2)*self.ICmag*np.cos((x-self.ICangle+120*np.pi/180))
        self.ic3=cmath.sqrt(2)*self.ICmag*np.cos((x-self.ICangle-120*np.pi/180))

        #print("ic1=",self.ic1)#For TESTING ONLY
        #print("ic2=",self.ic2)#For TESTING ONLY
        #print("ic3=",self.ic3)#For TESTING ONLY


        #placeholder to find a better solution for the complex problem, to find the actual root cause and a better final solution later
        self.ic1=self.ic1.real
        self.ic2=self.ic2.real
        self.ic3=self.ic3.real

        #print("abs(self.Ic)", abs(self.Ic)) #For TESTING ONLY
        #print(type(self.ic1)) #For TESTING ONLY
        #print("self.ic1", self.ic1) #For TESTING ONLY

        #calculating the DC currents
        self.Idc=abs(self.Pdc)/self.Udc

        #print("self.Idc", self.Idc) #For TESTING ONLY

        #calculating the module currents
        self.im1p=self.sign(self.Pdc)*self.Idc/3+self.ic1/2
        self.im2p=self.sign(self.Pdc)*self.Idc/3+self.ic2/2
        self.im3p=self.sign(self.Pdc)*self.Idc/3+self.ic3/2
                
        self.im1n=self.sign(self.Pdc)*self.Idc/3-self.ic1/2
        self.im2n=self.sign(self.Pdc)*self.Idc/3-self.ic2/2
        self.im3n=self.sign(self.Pdc)*self.Idc/3-self.ic3/2

        self.idcp=self.im1p+self.im2p+self.im3p #For Graphic ONLY
        self.idcn=self.im1n+self.im2n+self.im3n #For Graphic ONLY

        #calculating RMS values for currents
            #Testing the RMS function first
        #print("Ic1RMS=", self.RMS_Calc(self.ic1))
        #print("ICmag=", self.ICmag)

        #calculating RMS for the arm currents
        self.im1pRMS=self.RMS_Calc(self.im1p)
        self.im2pRMS=self.RMS_Calc(self.im2p)
        self.im3pRMS=self.RMS_Calc(self.im3p)
        self.im1nRMS=self.RMS_Calc(self.im1n)
        self.im2nRMS=self.RMS_Calc(self.im2n)
        self.im3nRMS=self.RMS_Calc(self.im3n)

        self.imarmRMS=np.average((self.im1pRMS,self.im2pRMS,self.im3pRMS,self.im1nRMS,self.im2nRMS,self.im3nRMS))

        #print of the RMS values
        #print("im1pRMS=", self.im1pRMS) #For TESTING ONLY
        #print("im2pRMS=", self.im2pRMS) #For TESTING ONLY
        #print("im3pRMS=", self.im3pRMS) #For TESTING ONLY
        #print("im1nRMS=", self.im1nRMS) #For TESTING ONLY
        #print("im2nRMS=", self.im2nRMS) #For TESTING ONLY
        #print("im3nRMS=", self.im3nRMS) #For TESTING ONLY
        #print("imaveRMS=", self.imarmRMS) #For TESTING ONLY

        #calculating maximum point of current in the arms
        self.iarmMax=np.max((np.max(self.im1p),np.max(self.im2p),np.max(self.im3p),np.max(self.im1n),np.max(self.im2n),np.max(self.im3n)))

        #print("iarmMax=", self.iarmMax) #For TESTING ONLY
        
        #print("max(self.im1p)", max(self.im1p)/1e6, "min(self.im1p)", min(self.im1p)/1e6)  #For TESTING ONLY
        

        #print("Idc=", self.Idc) #For TESTING ONLY
        #print("Idcn=", np.average(self.idcn)) #For TESTING ONLY
        #print("Idcp=", np.average(self.idcp)) #For TESTING ONLY

        #calculating the module power
        self.pmp1=self.u_1p*self.im1p
        self.pmp2=self.u_2p*self.im2p
        self.pmp3=self.u_3p*self.im3p
        self.pmn1=self.u_1n*self.im1n
        self.pmn2=self.u_2n*self.im2n
        self.pmn3=self.u_3n*self.im3n

        #print("max(self.pmp1)", max(self.pmp1)/10, "min(self.pmp1)", min(self.pmp1)/10)  #For TESTING ONLY
        #print("max(self.u1p)", max(self.u_1p)/1000, "min(self.u1p)", min(self.u_1p)/1000)  #For TESTING ONLY

        #print("self.im1",self.im1) #For TESTING ONLY
        #print("self.pmp1",self.pmp1)  #For TESTING ONLY
        #print("self.pmp1_Size=",self.pmp1.size) #For TESTING ONLY
        #print("x_Size=",x.size) #For TESTING ONLY

        #calculating the energy with cumulative for the positive modules:
        self.Enep1=1/(self.Frequency*sampling)*np.cumsum(self.pmp1)
        self.Enep2=1/(self.Frequency*sampling)*np.cumsum(self.pmp2)
        self.Enep3=1/(self.Frequency*sampling)*np.cumsum(self.pmp3)
        self.Enen1=1/(self.Frequency*sampling)*np.cumsum(self.pmn1)
        self.Enen2=1/(self.Frequency*sampling)*np.cumsum(self.pmn2)
        self.Enen3=1/(self.Frequency*sampling)*np.cumsum(self.pmn3)

        #calculating the maximum and minimum
        MinEnep1=min(self.Enep1)
        MaxEnep1=max(self.Enep1)
        MinEnep2=min(self.Enep2)
        MaxEnep2=max(self.Enep2)
        MinEnep3=min(self.Enep3)
        MaxEnep3=max(self.Enep3)
        MinEnen1=min(self.Enen1)
        MaxEnen1=max(self.Enen1)
        MinEnen2=min(self.Enen2)
        MaxEnen2=max(self.Enen2)
        MinEnen3=min(self.Enen3)
        MaxEnen3=max(self.Enen3)

        self.Enep1min=self.Enep1-MinEnep1
        self.Enep2min=self.Enep2-MinEnep2
        self.Enep3min=self.Enep3-MinEnep3
        self.Enen1min=self.Enen1-MinEnen1
        self.Enen2min=self.Enen2-MinEnen2
        self.Enen3min=self.Enen3-MinEnen3

        #calculating the energy required in the modules
        self.Enep1max=self.Enep1-MaxEnep1
        self.Enep2max=self.Enep2-MaxEnep2
        self.Enep3max=self.Enep3-MaxEnep3
        self.Enen1max=self.Enen1-MaxEnen1
        self.Enen2max=self.Enen2-MaxEnen2
        self.Enen3max=self.Enen3-MaxEnen3
        
        #Calculating the maximum energy that each submodules can keep
        self.EnerSMMax=(self.submCapacit/2)*self.UIGBTmax**2

        # print("submCapacit",self.submCapacit)

        #Calculating Energy in the individual Submodules
        self.Enersubp1=self.EnerSMMax+self.Enep1max/self.SubmodNumb
        self.Enersubp2=self.EnerSMMax+self.Enep2max/self.SubmodNumb
        self.Enersubp3=self.EnerSMMax+self.Enep3max/self.SubmodNumb
        self.Enersubn1=self.EnerSMMax+self.Enen1max/self.SubmodNumb
        self.Enersubn2=self.EnerSMMax+self.Enen2max/self.SubmodNumb
        self.Enersubn3=self.EnerSMMax+self.Enen3max/self.SubmodNumb

        # print("self.EnerSMMax=",self.EnerSMMax) #For TESTING ONLY
        # print("self.Enersubp1",self.Enersubp1) #For TESTING ONLY


        #calculating the voltage in the individual SM
        self.Usmp1=np.sqrt(2*self.Enersubp1/self.submCapacit)
        self.Usmp2=np.sqrt(2*self.Enersubp2/self.submCapacit)
        self.Usmp3=np.sqrt(2*self.Enersubp3/self.submCapacit)
        self.Usmn1=np.sqrt(2*self.Enersubn1/self.submCapacit)
        self.Usmn2=np.sqrt(2*self.Enersubn2/self.submCapacit)
        self.Usmn3=np.sqrt(2*self.Enersubn3/self.submCapacit)

        self.minnerp1=abs(min((self.uc_1)/(self.Usmp1*self.SubmodNumb)))
        self.minnerp2=abs(min((self.uc_2)/(self.Usmp2*self.SubmodNumb)))
        self.minnerp3=abs(min((self.uc_3)/(self.Usmp3*self.SubmodNumb)))
        self.minnern1=abs(min((self.uc_1)/(self.Usmn1*self.SubmodNumb)))
        self.minnern2=abs(min((self.uc_2)/(self.Usmn2*self.SubmodNumb)))
        self.minnern3=abs(min((self.uc_3)/(self.Usmn3*self.SubmodNumb)))

        self.minner=max( self.minnerp1,  self.minnerp2,  self.minnerp3, self.minnern1, self.minnern2, self.minnern3)

        #print("minnerp1=",self.minnerp1) #For TESTING ONLY
        #print("minnerp2=",self.minnerp2) #For TESTING ONLY
        #print("minnerp3=",self.minnerp3) #For TESTING ONLY


        
        #print("self.pmp1",self.pmp1)  #For TESTING ONLY
        #print("self.Enep1_Size=",self.Enep1.size) #For TESTING ONLY
        #print("self.Enep1=",self.Enep1) #For testing ONLY

        #print("Uc=", self.Uc)
        #self.plottests(range_plot,x, sampling) #For TESTING ONLY

    def reset(self):
        self.Udc = 0
        self.Pc = 0
        self.Uc = 0
        self.UcAngle = 0
        self.Qc = 0
        self.Pdc = 0
        self.RecorInv = 0

    def PrintConverter0(self):
        self.meter(Uc=self.Uc, Pc=self.Pc, Qc=self.Qc, Ic=abs(self.Ic))

    def PrintConverter1(self):
        self.meter(Udc=self.Udc, Pdc=self.Pdc, Idc=self.Idc, IRMSarm=self.imarmRMS, IMAXarm=self.iarmMax)
        print("Nsubmodules=", int(self.SubmodNumb))
        print("Outer Modulation Index=",round(self.Mouter,2))
        print("Inner Modulation Index=",round(self.minner, 3))

     
    def plottests(self, range_plot,x, sampling): #Testing sub-script by ploting it
        fig, ax=plt.subplots(10,sharex=True,figsize=(10,50))
        ax[0].set_xlim(0, range_plot)
        ax[0].plot(x,self.uc_1/1000, label='U1 (kV)',color='XKCD:iris')
        #ax[0].plot(x,self.uc_1f/1000, label='U1f',color='XKCD:iris')
        #ax[0].plot(x,self.uc_13f/1000, label='U1_3f',color='XKCD:iris')
        #ax[0].plot(x,self.uc_1_new/1000, label='U1_new',color='XKCD:iris')
        #ax[0].plot(x,self.uc_2/1000, label='U2 (kV)',color='orange')
        #ax[0].plot(x,self.uc_2_new/1000, label='U2_new',color='orange')
        #ax[0].plot(x,self.uc_3/1000, label='U3 (kV)',color='red')
        #ax[0].plot(x,self.uc_3_new/1000, label='U3_new',color='red')
        #ax[0].plot(x,self.Udc*np.ones(sampling)/2/1000, label='Udcp (kV)',color='green')
        #ax[0].plot(x,-self.Udc*np.ones(sampling)/2/1000, label='Udcn (kV)',color='green')
        #ax[0].plot(x,self.Utest/1000, label='Utest',color='green')
        ax[0].plot(x,self.Usmp1*self.SubmodNumb/1000, label='Usmp1 (kV)',color='XKCD:iris')
        #ax[0].plot(x,self.Usmp2*self.SubmodNumb/1000, label='Usmp2 (kV)',color='orange')
        #ax[0].plot(x,self.Usmp3*self.SubmodNumb/1000, label='Usmp3 (kV)',color='red')
        ax[0].legend(bbox_to_anchor=(1, 1),)
        ax[0].grid()
        ax[1].set_xlim(0, range_plot)
        ax[1].plot(x,self.u_1p/1000, label='U1p (kV)',color='XKCD:iris')
        ax[1].plot(x,self.u_2p/1000, label='U2p (kV)',color='orange')
        ax[1].plot(x,self.u_3p/1000, label='U3p (kV)',color='red')
        ax[1].legend(bbox_to_anchor=(1, 1),)
        ax[1].grid()
        ax[2].set_xlim(0, range_plot)
        ax[2].plot(x,self.u_1n/1000, label='U1n (kV)',color='XKCD:iris')
        ax[2].plot(x,self.u_2n/1000, label='U2n (kV)',color='orange')
        ax[2].plot(x,self.u_3n/1000, label='U3n (kV)',color='red')
        ax[2].legend(bbox_to_anchor=(1, 1),)
        ax[2].grid()
        ax[3].set_xlim(0, range_plot)
        ax[3].plot(x,self.im1p, label='Im1p (A)',color='XKCD:iris')
        ax[3].plot(x,self.im2p, label='Im2p (A)',color='orange')
        ax[3].plot(x,self.im3p, label='Im3p (A)',color='red')
        ax[3].plot(x,self.idcp, label='idcp (A)',color='green')
        ax[3].legend(bbox_to_anchor=(1, 1),)
        ax[3].grid()
        ax[4].set_xlim(0, range_plot)
        ax[4].plot(x,self.im1n, label='Im1n (A)',color='XKCD:iris')
        ax[4].plot(x,self.im2n, label='Im2n (A)',color='orange')
        ax[4].plot(x,self.im3n, label='Im3n (A)',color='red')
        ax[4].plot(x,self.idcn, label='Idcn (A)',color='green')
        ax[4].legend(bbox_to_anchor=(1, 1),)
        ax[4].grid()
        ax[5].set_xlim(0, range_plot)
        ax[5].plot(x,self.pmp1/1e6, label='Pp1 (MW)',color='XKCD:iris')
        ax[5].plot(x,self.pmp2/1e6, label='Pp2 (MW)',color='orange')
        ax[5].plot(x,self.pmp3/1e6, label='Pp3 (MW)',color='red')
        ax[5].legend(bbox_to_anchor=(1, 1),)
        ax[5].grid()
        ax[6].set_xlim(0, range_plot)
        ax[6].plot(x,self.pmn1/1e6, label='Pn1 (MW)',color='XKCD:iris')
        ax[6].plot(x,self.pmn2/1e6, label='Pn2 (MW)',color='orange')
        ax[6].plot(x,self.pmn3/1e6, label='Pn3 (MW)',color='red')
        ax[6].legend(bbox_to_anchor=(1, 1),)
        ax[6].grid()
        ax[7].set_xlim(0, range_plot)
        ax[7].plot(x,self.Enep1/1e6, label='Ep1 (MJ)',color='XKCD:iris')
        ax[7].plot(x,self.Enep2/1e6, label='Ep2 (MJ)',color='orange')
        ax[7].plot(x,self.Enep3/1e6, label='Ep3 (MJ)',color='red')
        ax[7].legend(bbox_to_anchor=(1, 1),)
        ax[7].grid()
        ax[8].set_xlim(0, range_plot)
        ax[8].plot(x,(self.Enep1min)/1e6, label='Ep1corr (MJ)',color='XKCD:iris')
        ax[8].legend(bbox_to_anchor=(1, 1),)
        ax[8].plot(x,self.Enep2min/1e6, label='Ep2corr (MJ)',color='orange')
        ax[8].plot(x,self.Enep3min/1e6, label='Ep3corr (MJ)',color='red')
        ax[8].grid()
        ax[9].set_xlim(0, range_plot)
        ax[9].plot(x,(self.Enep1max)/1e6, label='Ep1corr (MJ)',color='XKCD:iris')
        ax[9].legend(bbox_to_anchor=(1, 1),)
        ax[9].plot(x,self.Enep2max/1e6, label='Ep2corr (MJ)',color='orange')
        ax[9].plot(x,self.Enep3max/1e6, label='Ep3corr (MJ)',color='red')
        ax[9].grid()

        # fig, ax1=plt.subplots(figsize=(10,10))
        # ax1.set_xlim(0, range_plot)
        # ax1.plot(x,self.pmp1, label='Pp1',color='XKCD:iris')
        # ax1.plot(x,self.pmp2, label='Pp2',color='orange')
        # ax1.plot(x,self.pmp3, label='Pp3',color='red')
        # ax1.legend(bbox_to_anchor=(1, 1),)
        # ax1.grid()

    def RMS_Calc(self, array):
        value=np.sqrt(np.mean(np.square(array)))
        return value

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


    #defining Converter voltages:
    def Calculate_uc_unit(self, x): #Function ot calculate the unitary cosines
        self.uc_1_unit=np.cos((x+np.deg2rad(self.UcAngle)))-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle)))
        self.uc_2_unit=np.cos(((x+np.deg2rad(self.UcAngle))+120*np.pi/180))-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle)))
        self.uc_3_unit=np.cos(((x+np.deg2rad(self.UcAngle))-120*np.pi/180))-1/6*np.cos(3*(x+np.deg2rad(self.UcAngle)))
        
    
    def Calculate_uc(self,Uc): #funtion to variate and to calculate the actual UC voltages
        uc_1=np.sqrt(2/3)*Uc*self.uc_1_unit
        uc_2=np.sqrt(2/3)*Uc*self.uc_2_unit
        uc_3=np.sqrt(2/3)*Uc*self.uc_3_unit
        return uc_1, uc_2, uc_3
    
    #defining objective function to get the Uc magnitude from Mouter and Udc
    def objective_function(self, Uc):
        uc_1, uc_2, uc_3 = self.Calculate_uc(Uc)
        #print("uc_1, uc_2, uc_3",uc_1, uc_2, uc_3 ) #For testing ONLY
        mouter1 = self.MoutCalc(uc_1, self.Udc)
        mouter2 = self.MoutCalc(uc_2, self.Udc)
        mouter3 = self.MoutCalc(uc_3, self.Udc)
        current_mouter = max(mouter1, mouter2, mouter3)
        #print(" current_mouter", current_mouter) #For testing ONLY
        return abs(current_mouter - self.Mouter)
    
    def findingMouter(self):
        result=root(self.objective_function,self.Uc)
        return result.x[0]
        


    #Mouter function definition
    def MoutCalc(self, Uc, Udc):
        mouter=max((Uc)/(Udc/2))
        return mouter

    def sign(self,x):
        if x > 0:
            return 1
        elif x < 0:
            return -1
        else:
            return 0
