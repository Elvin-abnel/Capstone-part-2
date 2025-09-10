import cmath, math
import numpy as np
import matplotlib.pyplot as plt
import sys


class AC_Line():
    def __init__(self) -> None:
        #Line model to consider 2 circuits only
        
        #Defining Elements of the instances (Parameters) 
        self.R=0 #Line Series Resistance of the Line per lenght (Ohm/mi) or (Ohm/km)
        self.L=0 #Line Series Inductance of the line per length (Henry/mi) or (Henry/km)
        self.C=0 #Line Shunt capacitance of the line per lenght (Farad/mi) or (Farad/mi)
        self.InputType=0 # Type of input for the Transmission Line Parameters. --->0=geometric inputs --->1=R,L,C inputs
        self.Freq=60 #Power Frequency (Hz)
        self.ro=100 #Average Resistivity area (ohm-m)
        self.Length=0 #Length (mi) or (km)
        self.LengthUnit="mi"  #Length Unit
        self.phases=3 #number of phases
        self.CktNumb=1 #Number of circuits
        self.NeutNumb=1 #Number of neutrals
        self.Bundle1=1 #Number of subconductors circuit 1
        self.Bundle2=1 #Number of subconductors circuit 2
        self.BundleSeparation1=0 #Separation of bundle Ckt1
        self.BundleSeparation2=0 #Separation of bundle Ckt2
        self.Ckt1Phase1Cord=(0,0) #circuit 1 phase 1 coordinates (x,y)
        self.Ckt1Phase2Cord=(0,0) #circuit 1 phase 2 coordinates (x,y)
        self.Ckt1Phase3Cord=(0,0) #circuit 1 phase 3 coordinates (x,y)
        self.Ckt2Phase1Cord=(0,0) #circuit 2 phase 1 coordinates (x,y)
        self.Ckt2Phase2Cord=(0,0) #circuit 2 phase 2 coordinates (x,y)
        self.Ckt2Phase3Cord=(0,0) #circuit 2 phase 3 coordinates (x,y)
        self.Groun1Cord=(0,0) #neutral 1 coordinates (x,y)
        self.Groun2Cord=(0,0) #neutral 2 coordinates (x,y)
        self.Ckt1Radius=0 #Ckt1 radius
        self.Neutral1Radius=0 #Neutral1 radius
        self.Ckt2Radius=0 #Ckt2 radius
        self.Neutral2Radius=0 #Neutral2 radius
        self.RdcCkt1in=0 #Conductor DC Resistance Circuit 1 @ 20C (Ohm/kft or Ohm/km)
        self.RdcCkt2in=0 #Conductor DC Resistance Circuit 2  @ 20C (Ohm/kft or Ohm/km)
        self.RacCkt1in=0 #Conductor AC Resistance Circuit 1 @ 75C (Ohm/kft or Ohm/km)
        self.RacCkt2in=0 #Conductor AC Resistance Circuit 2  @ 75C (Ohm/kft or Ohm/km)
        self.RacNeut1in=0 #Conductor AC Resistance Neutral 1 @ 75C (Ohm/kft or Ohm/km)
        self.RacNeut2in=0 #Conductor AC Resistance Neutral 2 @ 75C (Ohm/kft or Ohm/km)
        self.Ckt1Ampacity=0 #Ampacity of the ckt1 (A)
        self.Ckt2Ampacity=0 #Ampacity of the ckt2 (A)

        #Defining Elements of the instances (Variables)
        self.Ppcc=0 #Active Power input (W)
        self.Qpcc=0 #Reactive Power input (VAr)
        self.Spcc=complex(self.Ppcc,self.Qpcc) #(VA)
        self.Ipcc=0 #Input Current #A
        self.Vpccop_mag=0 #Operative voltage Upcc #V
        self.Vpccop_angle_deg=0 #Operative voltage Upcc angle (degrees)
        self.Vpccop=0+0j #Phasor operative voltage PCC (V)
        self.Upcc=0    #Base Voltage/Nominal Voltage PCC
        self.Sbase=0    #Base Power
        self.SL=0     #Output Power
        self.UL=0     #Output Voltage
        self.IL=0       #Output Current (A)
         
        
    def calc_dist_cond(self):
        #distance for circuits for inductance
        self.D1ab=self.dist(self.Ckt1Phase1Cord,self.Ckt1Phase2Cord)
        self.D1ac=self.dist(self.Ckt1Phase1Cord,self.Ckt1Phase3Cord)
        self.D1bc=self.dist(self.Ckt1Phase2Cord,self.Ckt1Phase3Cord)
        self.D2ab=self.dist(self.Ckt2Phase1Cord,self.Ckt2Phase2Cord)
        self.D2ac=self.dist(self.Ckt2Phase1Cord,self.Ckt2Phase3Cord)
        self.D2bc=self.dist(self.Ckt2Phase2Cord,self.Ckt2Phase3Cord)
        self.D1a2a=self.dist(self.Ckt1Phase1Cord,self.Ckt2Phase1Cord)
        self.D1a2b=self.dist(self.Ckt1Phase1Cord,self.Ckt2Phase2Cord)
        self.D1a2c=self.dist(self.Ckt1Phase1Cord,self.Ckt2Phase3Cord)
        self.D1b2a=self.dist(self.Ckt1Phase2Cord,self.Ckt2Phase1Cord)
        self.D1b2b=self.dist(self.Ckt1Phase2Cord,self.Ckt2Phase2Cord)
        self.D1b2c=self.dist(self.Ckt1Phase2Cord,self.Ckt2Phase3Cord)
        self.D1c2a=self.dist(self.Ckt1Phase3Cord,self.Ckt2Phase1Cord)
        self.D1c2b=self.dist(self.Ckt1Phase3Cord,self.Ckt2Phase2Cord)
        self.D1c2c=self.dist(self.Ckt1Phase3Cord,self.Ckt2Phase3Cord)
        self.D1a1n=self.dist(self.Ckt1Phase1Cord,self.Groun1Cord)
        self.D1b1n=self.dist(self.Ckt1Phase2Cord,self.Groun1Cord)
        self.D1c1n=self.dist(self.Ckt1Phase3Cord,self.Groun1Cord)
        self.D1a2n=self.dist(self.Ckt1Phase1Cord,self.Groun2Cord)
        self.D1b2n=self.dist(self.Ckt1Phase2Cord,self.Groun2Cord)
        self.D1c2n=self.dist(self.Ckt1Phase3Cord,self.Groun2Cord)
        self.D2a1n=self.dist(self.Ckt2Phase1Cord,self.Groun1Cord)
        self.D2b1n=self.dist(self.Ckt2Phase2Cord,self.Groun1Cord)
        self.D2c1n=self.dist(self.Ckt2Phase3Cord,self.Groun1Cord)
        self.D2a2n=self.dist(self.Ckt2Phase1Cord,self.Groun2Cord)
        self.D2b2n=self.dist(self.Ckt2Phase2Cord,self.Groun2Cord)
        self.D2c2n=self.dist(self.Ckt2Phase3Cord,self.Groun2Cord)
        self.D1n2n=self.dist(self.Groun1Cord,self.Groun2Cord)

        #Setting images
        self.Ckt1Phase1image=(self.Ckt1Phase1Cord[0],-self.Ckt1Phase1Cord[1])
        self.Ckt1Phase2image=(self.Ckt1Phase2Cord[0],-self.Ckt1Phase2Cord[1])
        self.Ckt1Phase3image=(self.Ckt1Phase3Cord[0],-self.Ckt1Phase3Cord[1])
        self.Ckt2Phase1image=(self.Ckt2Phase1Cord[0],-self.Ckt2Phase1Cord[1])
        self.Ckt2Phase2image=(self.Ckt2Phase2Cord[0],-self.Ckt2Phase2Cord[1])
        self.Ckt2Phase3image=(self.Ckt2Phase3Cord[0],-self.Ckt2Phase3Cord[1])
        self.Groun1Cordimage=(self.Groun1Cord[0],-self.Groun1Cord[1])
        self.Groun2Cordimage=(self.Groun2Cord[0],-self.Groun2Cord[1])
        #print("Ckt1Phase1image=", self.Ckt1Phase1image) #For testing ONLY

        #Self images distances for capacitance
        self.D1ap=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt1Phase1Cord)
        self.D1bp=self.distanceimage(self.Ckt1Phase2Cord,self.Ckt1Phase2Cord)
        self.D1cp=self.distanceimage(self.Ckt1Phase3Cord,self.Ckt1Phase3Cord)
        self.D2ap=self.distanceimage(self.Ckt2Phase1Cord,self.Ckt2Phase1Cord)
        self.D2bp=self.distanceimage(self.Ckt2Phase2Cord,self.Ckt2Phase2Cord)
        self.D2cp=self.distanceimage(self.Ckt2Phase3Cord,self.Ckt2Phase3Cord)
        self.D1np=self.distanceimage(self.Groun1Cord,self.Groun1Cord)
        self.D2np=self.distanceimage(self.Groun2Cord,self.Groun2Cord)
        #print("Ckt1Phase1imagedist=", self.D1ap) #For testing ONLY

        #Mutial image distances for capacitance
        self.D1a1bp=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt1Phase2Cord)
        self.D1a1cp=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt1Phase3Cord)
        self.D1c1bp=self.distanceimage(self.Ckt1Phase3Cord,self.Ckt1Phase2Cord)

        self.D2a2bp=self.distanceimage(self.Ckt2Phase1Cord,self.Ckt2Phase2Cord)
        self.D2a2cp=self.distanceimage(self.Ckt2Phase1Cord,self.Ckt2Phase3Cord)
        self.D2c2bp=self.distanceimage(self.Ckt2Phase3Cord,self.Ckt2Phase2Cord)

        self.D1a2ap=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt2Phase1Cord)
        self.D1a2bp=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt2Phase2Cord)
        self.D1a2cp=self.distanceimage(self.Ckt1Phase1Cord,self.Ckt2Phase3Cord)
        self.D1b2ap=self.distanceimage(self.Ckt1Phase2Cord,self.Ckt2Phase1Cord)
        self.D1b2bp=self.distanceimage(self.Ckt1Phase2Cord,self.Ckt2Phase2Cord)
        self.D1b2cp=self.distanceimage(self.Ckt1Phase2Cord,self.Ckt2Phase3Cord)
        self.D1c2ap=self.distanceimage(self.Ckt1Phase3Cord,self.Ckt2Phase1Cord)
        self.D1c2bp=self.distanceimage(self.Ckt1Phase3Cord,self.Ckt2Phase2Cord)
        self.D1c2cp=self.distanceimage(self.Ckt1Phase3Cord,self.Ckt2Phase3Cord)
        self.D1a1np=self.distanceimage(self.Ckt1Phase1Cord,self.Groun1Cord)
        self.D1b1np=self.distanceimage(self.Ckt1Phase2Cord,self.Groun1Cord)
        self.D1c1np=self.distanceimage(self.Ckt1Phase3Cord,self.Groun1Cord)
        self.D1a2np=self.distanceimage(self.Ckt1Phase1Cord,self.Groun2Cord)
        self.D1b2np=self.distanceimage(self.Ckt1Phase2Cord,self.Groun2Cord)
        self.D1c2np=self.distanceimage(self.Ckt1Phase3Cord,self.Groun2Cord)
        self.D2a1np=self.distanceimage(self.Ckt2Phase1Cord,self.Groun1Cord)
        self.D2b1np=self.distanceimage(self.Ckt2Phase2Cord,self.Groun1Cord)
        self.D2c1np=self.distanceimage(self.Ckt2Phase3Cord,self.Groun1Cord)
        self.D2a2np=self.distanceimage(self.Ckt2Phase1Cord,self.Groun2Cord)
        self.D2b2np=self.distanceimage(self.Ckt2Phase2Cord,self.Groun2Cord)
        self.D2c2np=self.distanceimage(self.Ckt2Phase3Cord,self.Groun2Cord)
        self.D1n2np=self.distanceimage(self.Groun1Cord,self.Groun2Cord)

        distances=self.D1ab,self.D1ac,self.D1bc,self.D2ab,self.D2ac,self.D2bc,self.D1a2a,self.D1a2b,self.D1a2c,self.D1b2a,self.D1b2b,self.D1b2c,self.D1c2a,self.D1c2b,self.D1c2c,self.D1a1n,self.D1b1n,self.D1c1n,self.D1a2n,self.D1b2n,self.D1c2n,self.D2a1n,self.D2b1n,self.D2c1n,self.D2a2n,self.D2b2n,self.D2c2n,self.D1n2n
        
        ditstr="D1ab","D1ac","D1bc","D2ab","D2ac","D2bc","D1a2a","D1a2b","D1a2c","D1b2a","D1b2b","D1b2c","D1c2a","D1c2b","D1c2c","D1a1n","D1b1n","D1c1n","D1a2n","D1b2n","D1c2n","D2a1n","D2b1n","D2c1n","D2a2n","D2b2n","D2c2n","D1n2n"
        
        #print(distances) #For testing only
        #array_2d = np.column_stack((ditstr, distances))  #For testing ONLY
        #print(array_2d)  #For testing ONLY

        self.Matrixdist=[]
        self.Matrixdist=np.array([[0,self.D1ab, self.D1ac, self.D1a2a, self.D1a2b, self.D1a2c,self.D1a1n, self.D1a2n],
                          [0,0,self.D1bc, self.D1b2a,self.D1b2b, self.D1b2c,self.D1b1n,self.D1b2n],
                          [0,0,0,self.D1c2a, self.D1c2b,self.D1c2c,self.D1c1n,self.D1c2n],
                          [0,0,0,0,self.D2ab,self.D2ac, self.D2a1n,self.D2a2n],
                          [0,0,0,0,0,self.D2bc,self.D2b1n,self.D2b2n],
                          [0,0,0,0,0,0,self.D2c1n,self.D2c2n],
                          [0,0,0,0,0,0,0,self.D1n2n],
                          [0,0,0,0,0,0,0,0]])
        #print("Self Matrix Raw= ",self.Matrixdist) #For testing only
        
        #capacitance images matrix distance
        self.MatrixImagedist=[]
        self.MatrixImagedist=np.array([[self.D1ap,self.D1a1bp, self.D1a1cp, self.D1a2ap, self.D1a2bp, self.D1a2cp,self.D1a1np, self.D1a2np],
                          [0,self.D1bp,self.D1c1bp, self.D1b2ap,self.D1b2bp, self.D1b2cp,self.D1b1np,self.D1b2np],
                          [0,0,self.D1cp,self.D1c2ap, self.D1c2bp,self.D1c2cp,self.D1c1np,self.D1c2np],
                          [0,0,0,self.D2ap,self.D2a2bp,self.D2a2cp, self.D2a1np,self.D2a2np],
                          [0,0,0,0,self.D2bp,self.D2c2bp,self.D2b1np,self.D2b2np],
                          [0,0,0,0,0,self.D2cp,self.D2c1np,self.D2c2np],
                          [0,0,0,0,0,0,self.D1np,self.D1n2np],
                          [0,0,0,0,0,0,0,self.D2np]])

        #matrix visualizaion testing
        #self.visualMatrix(self.Matrixdist) #For testing only
        #self.visualMatrix(self.MatrixImagedist) #For testing only

        #subscript to delete columns and rows depending of the actual circuit numbers and ground conductors
        MatixSize=len(self.Matrixdist)
        #print("MatrixSize=",MatixSize) #For Test ONLY
        MatrixSizeReq=3*self.CktNumb+self.NeutNumb
        #print("Matriz Size Required=",MatrixSizeReq) #For Test ONLY
        MatrixSizeDif=len(self.Matrixdist)-MatrixSizeReq
        #print("Matriz Size Diference=",MatrixSizeDif) #For Test ONLY

        if self.CktNumb==1 and self.NeutNumb==0:
            to_delete=[MatixSize-5,MatixSize-4, MatixSize-3,MatixSize-2,MatixSize-1]
        elif self.CktNumb==1 and self.NeutNumb==1:
            to_delete=[MatixSize-5, MatixSize-4,MatixSize-3,MatixSize-1]
        elif self.CktNumb==1 and self.NeutNumb==2:
            to_delete=[MatixSize-5, MatixSize-4,MatixSize-3]
        elif self.CktNumb==2 and self.NeutNumb==1:
            to_delete=[MatixSize-1]
        elif self.CktNumb==2 and self.NeutNumb==0:
            to_delete=[MatixSize-2,MatixSize-1]
        elif self.CktNumb==2 and self.NeutNumb==2:
            to_delete=[]
        else:
            print("Input right number of circuits and ground cables")
            exit()
        #print(to_delete) #To test Only
        self.Matrixdist=np.delete(self.Matrixdist,to_delete,0)
        self.Matrixdist=np.delete(self.Matrixdist,to_delete,1)
        self.MatrixImagedist=np.delete(self.MatrixImagedist,to_delete,0)
        self.MatrixImagedist=np.delete(self.MatrixImagedist,to_delete,1)
        #print("MatrixDist",self.Matrixdist)      #To testo ONLY
        #print("MatrixImageDist",self.Matrixdist)      #To testo ONLY


    def impedance_matrix(self):
        self.calc_dist_cond() #calling calc distance 
        NumMatrix=0
        #calculation of De and conversion of Rac to the lenght units
        if self.LengthUnit=="km":
            self.RacCkt1=self.RacCkt1in
            self.RacCkt2=self.RacCkt2in
            self.RacNeut1=self.RacNeut1in
            self.RacNeut2=self.RacNeut2in
            self.RdcCkt1=self.RdcCkt1in
            self.RdcCkt2=self.RdcCkt2in
            self.De=658.368*math.sqrt(self.ro/self.Freq)
            self.Rn=9.869*1e-7*self.Freq*1000
            XlineFactor=2*1e-7*2*math.pi*self.Freq*1000
            self.P_Factor=1/(2*math.pi*8.85*1e-12*1000)
            #Print to Test
            #print("P_factor_km=",self.P_Factor) #Printing for test Only
            #print("Rac1=",self.RacCkt1, "Ohm/km") #Printing for test Only
            #print("Rn=",self.Rn, "Ohm/km") #Printing for test Only
            
        elif self.LengthUnit=="mi":
            self.De=658.368*math.sqrt(self.ro/self.Freq)*3.28084
            #conversion of unit of Resistance
            self.RacCkt1=self.RacCkt1in/0.189394
            self.RacCkt2=self.RacCkt2in/0.189394
            self.RacNeut1=self.RacNeut1in/0.189394
            self.RacNeut2=self.RacNeut2in/0.189394
            self.RdcCkt1=self.RdcCkt1in/0.189394
            self.RdcCkt2=self.RdcCkt2in/0.189394
            self.Rn=9.869*1e-7*self.Freq*1000*1.60934
            XlineFactor=2*1e-7*2*math.pi*self.Freq*1000*1.60934
            self.P_Factor=1/(2*math.pi*8.85*1e-12*1000*1.60934)

            # print("self.RacCkt1in", self.RacCkt1in)
            # print("self.RacCkt1", self.RacCkt1)

            #Print to test
            #print("P_factor_mi=",self.P_Factor) #Printing for test Only
            #print("X_factor_mi=",XlineFactor) #Printing for test Only
            #print("Rac1=",self.RacCkt1, "Ohm/mi") #Printing for test Only
            #print("RacNeut1=",self.RacNeut1, "Ohm/mi") #Printing for test Only
            #print("Rn=",self.Rn, "Ohm/mi") #Printing for test Only
        else:
            print("Error in selecting the units-run pogram again")
            sys.exit()
        #print(self.De) #Printing for test Only
        #print("Rac1=",self.RacCkt1, "Ohm/mi") #Printing for test Only
        #print("Rac1=",self.RacCkt1, "Ohm/mi") #Printing for test Only
        
        #Calculation of GMR for conductors for Inductance
        self.GmrCkt1=self.Ckt1Radius*math.exp(-0.25)
        self.GmrCkt2=self.Ckt2Radius*math.exp(-0.25)
        self.GmrNeut1=self.Neutral1Radius*math.exp(-0.25)
        self.GmrNeut2=self.Neutral2Radius*math.exp(-0.25)

        self.GmrCkt1=self.GMR(self.Bundle1,self.BundleSeparation1,self.GmrCkt1)
        self.GmrCkt2=self.GMR(self.Bundle2,self.BundleSeparation2,self.GmrCkt2)         

        #Calculation of GMR Capacitive for conductors
        self.GmrCkt1C=self.GMR(self.Bundle1,self.BundleSeparation1,self.Ckt1Radius)
        self.GmrCkt2C=self.GMR(self.Bundle2,self.BundleSeparation2,self.Ckt2Radius)         


        #print("GMRCkt1=",self.GmrCkt1C) #Printing for test Only
        #print("GMRCkt2=",self.GmrCkt2C) #Printing for test Only

        

        #print("GMRCkt1=",self.GmrCkt1) #Printing for test Only
        #print("GMRCkt2=",self.GmrCkt2) #Printing for test Only
        #print("GmrNeut1=",self.GmrNeut1) #Printing for test Only
        #print("GmrNeut2=",self.GmrNeut2) #Printing for test Only


        #Creation of DE Matrix
        DEMatrix=np.ones((len(self.Matrixdist),len(self.Matrixdist)))
        #print(len(self.Matrixdist)) #For Test ONLY
        DEMatrix=self.De*DEMatrix
        #print(DEMatrix) #For Test ONLY

        #Creation of Resistance Matrix
        Resist=np.eye(len(self.Matrixdist))
        #print(Resist) #For Test ONLY

        #Calculating Rd, earth Resistant effect
        RnMatrrix=np.ones((len(self.Matrixdist),len(self.Matrixdist)))
        RnMatrrix=RnMatrrix*self.Rn

        #Creation of diagonal matrix to consider the GMR of the conductors or radius if there is no bundle for capacitors
        self.MatrixdistC=self.Matrixdist+np.transpose(self.Matrixdist)
        diagGMRC=self.GmrCkt1C*np.eye(len(self.Matrixdist))
        #print("MatrixdistC-NOdiag",self.MatrixdistC) #For Test ONLY

        #Creation of diagonal matrix to consider the GMR for inductance
        self.Matrixdist=self.Matrixdist+np.transpose(self.Matrixdist)
        #print("Matrixdist-NOdiag",self.Matrixdist) #For Test ONLY
        diagGMR=self.GmrCkt1*np.eye(len(self.Matrixdist))

        #creation of S Matrix (Images distances for capacitance)
        #self.visualMatrix(self.MatrixImagedist) #For Test ONLY
        Smatrix=self.MatrixImagedist+np.transpose(self.MatrixImagedist)-np.diag(np.diag(self.MatrixImagedist))
        #print("Smatrix=",Smatrix) #For Test ONLY
        
                
        #Including Resistance of Ckt 1 to the matrix
        Resist=Resist*self.RacCkt1
        #print(self.Matrixdist) #For Test ONLY
        #print(np.eye(len(self.Matrixdist))) #For Test ONLY

        #Subscript to correct diagonals for the remaining circuit and neutrals
        if self.CktNumb==1 and self.NeutNumb==0:
            pass
        elif self.CktNumb==1 and self.NeutNumb==1:
            #adding distances from neutral 1 for Reactance
            Indextoreduce=1
            diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrNeut1
            #adding distances from neutral 1 for Capacitance
            diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.Neutral1Radius
            #Adding Resistance
            Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.RacNeut1
        elif self.CktNumb==1 and self.NeutNumb==2:
            #adding distances from neutrals ro reactance
            Indextoreduce=2
            diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrNeut2
            diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrNeut1
            #adding distances from neutrals for Capacitance
            diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.Neutral2Radius
            diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.Neutral1Radius
            #adding resistance for neutrals
            Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.RacNeut2
            Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.RacNeut1
        elif self.CktNumb==2 and self.NeutNumb==1:
            #adding distances from circuit 2 and neutral 1
            Indextoreduce=1
            diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrNeut1
            diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.GmrCkt2
            #adding distances  for Capacitance
            diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.Neutral1Radius
            diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.GmrCkt2C
            #Adding Resistance for Circuit 2 and neutral 1
            Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.RacNeut1
            Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.RacCkt2
            Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.RacCkt2
            Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.RacCkt2
        elif self.CktNumb==2 and self.NeutNumb==0:
            #adding distances from circuit 2
            diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2
            #adding distances  for Capacitance
            diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2C
            #Adding Resistance for Circuit 2
            Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.RacCkt2
            Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.RacCkt2
            Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.RacCkt2
        elif self.CktNumb==2 and self.NeutNumb==2:
            #adding distances from circuit 2 and neutrals
            Indextoreduce=2
            diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMR[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.GmrNeut2
            diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMR[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.GmrNeut1
            diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMR[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/diagGMR[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.GmrCkt2
            diagGMR[len(self.Matrixdist)-5,len(self.Matrixdist)-5]=diagGMR[len(self.Matrixdist)-5,len(self.Matrixdist)-5]/diagGMR[len(self.Matrixdist)-5,len(self.Matrixdist)-5]*self.GmrCkt2
            #Adding distances por capacitance
            diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/diagGMRC[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.Neutral2Radius
            diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/diagGMRC[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.Neutral1Radius
            diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/diagGMRC[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/diagGMRC[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.GmrCkt2C
            diagGMRC[len(self.Matrixdist)-5,len(self.Matrixdist)-5]=diagGMRC[len(self.Matrixdist)-5,len(self.Matrixdist)-5]/diagGMRC[len(self.Matrixdist)-5,len(self.Matrixdist)-5]*self.GmrCkt2C
            #adding distances from circuit 2 and neutrals
            Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]=Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]/Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1]*self.RacNeut2
            #print("Resistance Neut2=",Resist[len(self.Matrixdist)-1,len(self.Matrixdist)-1])
            Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]=Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]/Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2]*self.RacNeut1
            #print("Resistance Neut1=",Resist[len(self.Matrixdist)-2,len(self.Matrixdist)-2])
            Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]=Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]/Resist[len(self.Matrixdist)-3,len(self.Matrixdist)-3]*self.RacCkt2
            Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]=Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]/Resist[len(self.Matrixdist)-4,len(self.Matrixdist)-4]*self.RacCkt2
            Resist[len(self.Matrixdist)-5,len(self.Matrixdist)-5]=Resist[len(self.Matrixdist)-5,len(self.Matrixdist)-5]/Resist[len(self.Matrixdist)-5,len(self.Matrixdist)-5]*self.RacCkt2
        else:
            print("Input right number of circuits and ground cables")
            exit()            
        #print(diagGMR) #For testing ONLY

        #Finish building S, Image distances matrix for the capacitance
         

        #Calculating Logarithm portion of the reactance
        logMATR=np.log(DEMatrix)-np.log(self.Matrixdist+diagGMR)

        #calculating logarithm matrix for Capacitance
        LogMATRC=np.log(Smatrix)-np.log(self.MatrixdistC+diagGMRC)
        #print("RD+Dijmatrix=/n",self.MatrixdistC+diagGMRC) #For Testing ONLY
        #print(logMATR) #For Testing ONLY

        #To create REactance matrix
        Xline=XlineFactor*logMATR
        #print(Xline) #For Testing ONLY
        #print("Resistance=",Resist) #For Testing ONLY
        #To create the final resistance matrix
        Rline=Resist+RnMatrrix
        #print("Resistance=",Rline) #For Testing ONLY

        #To create imaginary matrix
        JXline=1j*Xline
        #print(JXline)#For Testing ONLY
        Zline=Rline+JXline
        
        #To create Capacitance matrix
        Pmatrix=LogMATRC*self.P_Factor
        #print("Pmatrix_noredux=",Pmatrix/1000000)#For Testing ONLY

        #print("Zl before reduct=",Zline) #For Testing ONLY

        #reducting the matrixes taking out the neutrals
        if self.NeutNumb==2 or self.NeutNumb==1:
            Zline=self.kron_reduction(Zline,-1*Indextoreduce)
            Pmatrix=self.kron_reduction(Pmatrix,-1*Indextoreduce)
            #print("Pmatrix1=",Pmatrixred) #For Testing ONLY
        
        
        CMatrix=np.linalg.inv(Pmatrix)
        #print("Cmatrix1=",CMatrix*1000000) #For Testing ONLY
        Yline=1j*CMatrix*2*np.pi*self.Freq
        #print("YMatrix1l after reduct=",Yline) #For Testing ONLY

        #print("Zl after reduct=",Zline) #For Testing ONLY
        #print("Yl after reduct=",Yline) #For Testing ONLY

        #Averaging self and mutual impedances for ckt 1
        self.Zself1=(Zline[1,1]+Zline[2,2]+Zline[0,0])/3
        self.Zmutual1=(Zline[0,1]+Zline[0,2]+Zline[1,2])/3
        self.Yself1=(Yline[1,1]+Yline[2,2]+Yline[0,0])/3
        self.Ymutual1=(Yline[0,1]+Yline[0,2]+Yline[1,2])/3

        #print("Zself=",self.Zself1) #For Testing ONLY
        #print("Zmutual=",self.Zmutual1) #For Testing ONLY
        #print("Yself=",self.Yself1) #For Testing ONLY
        #print("Ymutual=",self.Ymutual1) #For Testing ONLY

        #Calculating Sequence impedances and admitances for cirtuit 1
        self.Z1Ckt1=self.Zself1-self.Zmutual1
        self.Z0Ckt1=self.Zself1+2*self.Zmutual1
        self.Y1Ckt1=self.Yself1-self.Ymutual1
        self.Y0Ckt1=self.Yself1+2*self.Ymutual1
        #print("Z1Ckt1=",self.Z1Ckt1) #For Testing ONLY
        #print("Z0Ckt1=",self.Z0Ckt1) #For Testing ONLY
        #print("Y1Ckt1=",self.Y1Ckt1) #For Testing ONLY
        #print("Y0Ckt1=",self.Y0Ckt1) #For Testing ONLY

        if self.CktNumb==2:
            self.Zself2=(Zline[3,3]+Zline[4,4]+Zline[5,5])/3
            self.Zmutual2=(Zline[3,4]+Zline[3,5]+Zline[4,5])/3
            self.Z1Ckt2=self.Zself2-self.Zmutual2
            self.Z0Ckt2=self.Zself2+2*self.Zmutual2
            self.Yself2=(Yline[3,3]+Yline[4,4]+Yline[5,5])/3
            self.Ymutual2=(Yline[3,4]+Yline[3,5]+Yline[4,5])/3
            self.Y1Ckt2=self.Yself2-self.Ymutual2
            self.Y0Ckt2=self.Yself2+2*self.Ymutual2

        #Script to consider the Line parameter input in a different way
        if self.InputType==1:
            self.Rlinepu=self.R*self.Length/self.Zbase
            self.Xlinepu=self.L*self.Length*2*np.pi*self.Freq/self.Zbase
            self.Ylinepu=self.Zbase*self.C*self.Length*2*np.pi*self.Freq
            self.Zpu=np.complex(self.Rlinepu, self.Xlinepu)
            self.Ypu=np.complex(0, self.Ylinepu)
        elif self.InputType==0:
            pass
        else:
            print("Error, input 0 or 1 depending on a valid input for the parameters")
            exit()
        

    def printImpedances(self):
        print("Z1Ckt1=", self.Z1Ckt1)
        print("Z0Ckt1=", self.Z0Ckt1)
        print("Y1Ckt1=", self.Y1Ckt1)
        print("Y0Ckt1=", self.Y0Ckt1)
        if self.CktNumb==2:
            print("Z1Ckt2=" ,self.Z1Ckt2)
            print("Z0Ckt2=" ,self.Z0Ckt2)
            print("Y1Ckt2=", self.Y1Ckt2)
            print("Y0Ckt2=", self.Y0Ckt2)


    def transfer_matrix(self):
        #Using impedances in ohm/km or ohm/mi
        
        #calling to calculate the impedance matrix
        self.impedance_matrix()
        #Defining Line impedances and admitances to run the power flow 
        ZL=self.Z1Ckt1*self.Length
        YL=self.Y1Ckt1*self.Length

        # print("ZL before Parallel within ACLine.py",ZL)
        # print("YL before Parallel within ACLine.py",YL)

        if self.CktNumb==2:
            ZL=self.ParallelImpedance(self.Z1Ckt1, self.Z1Ckt2)
            YL=self.Y1Ckt1+self.Y1Ckt2
        #Get Transfer Matrix in pu
        #print("ZL=",ZL) #For Testing Only
        #print("YL=",YL) #For Testing Only
        #Convert to pu
        self.Zbase=self.Upcc**2/self.Sbase
        self.Zpu=ZL/self.Zbase
        self.Ypu=YL*self.Zbase
        #Creating ABCD constants for the PI model of the XFMR
        A=1+self.Zpu*self.Ypu/2
        B=self.Zpu
        C=self.Ypu/2+self.Ypu/2*(1+self.Ypu*self.Zpu)
        D=1+self.Ypu*self.Zpu/2
        #print("A=",A,"B=", B,"C=", C,"D=", D)  #For testing only
        #self.TM=np.array([[D, -B], [-C, A]])  #NOtation with positive power coming in
        self.TM=np.array([[D, B], [C, A]])  #NOtation with positive power coming out
        #return TM

        # print("self.Ckt1Radius within ACLine.py",self.Ckt1Radius) #For Testing Only
        # print("self.RacCkt1 within ACLine.py",self.RacCkt1) #For Testing Only
        # print("self.Ckt2Radius within ACLine.py",self.Ckt2Radius) #For Testing Only
        # print("self.RacCkt2 within ACLine.py",self.RacCkt2) #For Testing Only
        # print("self.Z1Ckt within ACLine.py",self.Z1Ckt1) #For Testing Only
        # print("self.Y1Ckt within ACLine.py",self.Y1Ckt1) #For Testing Only
        # print("ZL within ACLine.py",ZL) #For Testing Only
        # print("YL within ACLine.py",YL) #For Testing Only
        # print("self.Length within ACLine.py",self.Length) #For Testing Only
        # print("sself.Upcc within ACLine",self.Upcc) #For Testing Only
        # print("self.Sbase within ACLine",self.Sbase/1e6) #For Testing Only
        # print("self.Zbase within ACLine.py",self.Zbase) #For Testing Only


           
    def Line_power_flow(self):  
        self.transfer_matrix()  
        #calculating Vpcc and Spcc and changing both to PU
        self.Vpccoppu=self.Vpccop_mag*cmath.exp((math.radians(self.Vpccop_angle_deg))*1j)/self.Upcc
        self.Spccpu=complex(self.Ppcc, self.Qpcc)/self.Sbase
        
        #calculating Ipcc in pu
        IpccPU=np.conj(self.Spccpu/self.Vpccoppu)
        #print("IpccPU",IpccPU) #For Testing Only
        #creating input voltage and current vector of operation in pu, [Vpcc], [Ipcc]
        INPUTMAT=np.array([[self.Vpccoppu],[IpccPU]])
        #calculating output voltage and current vectors, that is [UL], [IL], in pu
        OUTPUTMAT=np.dot(self.TM, INPUTMAT)
        #print("Outputmat=",OUTPUTMAT) #For Testing Only
        #Calculating Output Aparent Power using the voltage and current in the Line side, SL, UL, IL
        SLpu=OUTPUTMAT[0]*np.conj(OUTPUTMAT[1])
        #print("SLpu=", SLpu)  #For Testing Only
        #returning voltage and current in the output UL and IL in pu, also returning SL and input current in pu
        return OUTPUTMAT, SLpu, IpccPU
    
    def Ibase(self,SL, V): #simple function to calc Base current
        Ib=SL/(math.sqrt(3)*V)
        return Ib
    
    def absolute_power_flow(self):
        #bringing  Power flow function with Power and coltage in the Line side as well as the input current in pu
        power=self.Line_power_flow()
        OUTPUTMAT=power[0]
        SLpu=power[1]
        Ipccpu=power[2]
        #Calculating base currents
        IB=self.Ibase(self.Sbase,self.Upcc)
        #print("IB=",IB) #For Testing Only
        
        #calculating output power in VA
        self.SL=SLpu*self.Sbase
        #print("SL=", SL) #For Testing Only

        #Calculating output values in absolute, no longer pu
        VL=OUTPUTMAT[0]*self.Upcc
        IL=OUTPUTMAT[1]*IB
        self.Ipcc=Ipccpu*IB
        #Writing results in the elements of the instance
        #print("Ipcc=",self.Ipcc, "A")  #For Testing Only
        self.PL=self.SL.real
        self.QL=self.SL.imag
        self.UL=VL
        self.IL=IL
        
        #calculate losses
        self.Qloss=self.Qpcc-self.QL
        self.Ploss=self.Ppcc-self.PL
        #print("SC inside the function",self.SC) #For testing only
        # self.print_power_flow()


    def print_power_flow(self):
        
        #print(PowerC) #For Testing Only
        print("Input:")
        print("Ppcc=", np.round(self.Ppcc/(1*1e6),4),"MW")
        print("Qpcc=", np.round(self.Qpcc/(1*1e6),4),"MVAr")
        print("Vpcc=", np.round(abs(self.Vpccop_mag)/(1*1e3),2),"kV")
        print("Ipcc=", np.round(abs(self.Ipcc)/(1*1e0),2),"A")

        #outputs visualization
        print("Output:")
        print("PL=", np.round(self.PL[0]/(1*1e6),4),"MW")
        print("QL=", np.round(self.QL[0]/(1*1e6),4),"MVAr")
        print("VL=", np.round(abs(self.UL[0])/(1*1e3),2),"kV")
        print("IL=", np.round(abs(self.IL[0])/(1*1e0),2),"A")
        print("PLoss=", np.round(self.Ploss[0]/(1*1e6),4),"MW")
        print("QLoss=", np.round(self.Qloss[0]/(1*1e6),4),"MVAr")

     

    def ParallelImpedance(self, *impedances):
        inverses=0
        for k in impedances:
            inverses=1/k+inverses
        parallelImpedance=1/inverses
        return parallelImpedance


    def kron_reduction(self, MatrixOriginal,index):
        # Split the matrix into submatrices
        Zpp = MatrixOriginal[:index, :index]
        Zpn = MatrixOriginal[:index, index:]
        Znp = MatrixOriginal[index:, :index]
        Znn = MatrixOriginal[index:, index:]

        # Perform the Kron reduction
        Z_reduced = Zpp - Zpn @ np.linalg.inv(Znn) @ Znp

        return Z_reduced
    
    
    def distanceimage(self, coordinate, toimage):
        toimage=(toimage[0],-toimage[1])
        distanceimage=self.dist(coordinate,toimage)
        return distanceimage

    def dist(self,a, b):
        #print("a=",a) #Testing only
        #print("b=",b) #Testing only
        dis=math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
        return dis
    
    def GMR(self, NBundle, distance, radii):
        if NBundle==2:
            GMR=math.sqrt(radii*distance)
        elif NBundle==3:
            GMR=math.pow(radii*distance**2,1/NBundle)
        elif NBundle==4:
            GMR=math.pow(math.sqrt(2)*radii*distance**3,1/NBundle)
        elif NBundle==1:
            GMR=radii
        else:
            print("Number of bundle not supported, consider between 1 and 4")
            quit()
        return GMR


    def PlotLine(self):
        cordTupleCkt1=[self.Ckt1Phase1Cord,self.Ckt1Phase2Cord,self.Ckt1Phase3Cord]
        #print("cordTupleCkt1",cordTupleCkt1)
        cordTupleCkt2=(self.Ckt2Phase1Cord,self.Ckt2Phase2Cord,self.Ckt2Phase3Cord)
        #print("cordTupleCkt2",cordTupleCkt2)
        cordTupleNeu1=[self.Groun1Cord]
        #print("cordTupleNeu1",cordTupleNeu1)
        cordTupleNeu2=[self.Groun2Cord]
        #print("cordTupleNeu2",cordTupleNeu2)

        cordTuple=cordTupleCkt1
        #print("CordTuple-Bef_if=", cordTuple)

        if self.CktNumb==2:
            cordTuple.append(cordTupleCkt2)
            #print("NewcordTupleCkt2=", cordTuple)

        if self.NeutNumb==1:
            cordTuple.append(cordTupleNeu1[0])
            #print("NewcordTupleNeut1=", cordTuple)
        
        if self.NeutNumb==2:
            #print("CordTuple-In_if=", cordTuple)
            cordTuple.append(cordTupleNeu1[0])        
            #print("cordTuple=",cordTuple)
            cordTuple.append(cordTupleNeu2[0])
            #print("NewcordTuplNeut2=", cordTuple)
        #print(cordTuple)

        XCoord,YCoord=zip(*cordTuple)
        #print(XCoord,YCoord) #For testing ONLY 
        linPlot=plt.scatter(XCoord,YCoord)
        linPlot.axes.set_ylim(0)
        linPlot.axes.set_aspect('equal')
        linPlot.axes.margins(2)
        plt.show

#Matrix Visualization test
    def visualMatrix(self, Matrix):
        for x in Matrix:
            for i in range(len(Matrix)):
                print(round(x[i],2), end =' ')
            print()