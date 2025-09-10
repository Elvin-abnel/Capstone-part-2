from shiny import render, reactive
from shiny.express import input, ui

from plot.SMP import DrawingSMP
from plot.lineAC import DrawingACLine
from plot.transformer import DrawingTransformer
from plot.ConverterA import DrawingConverter_A
from plot.ConverterB import DrawingConverterB
from plot.lineDC import DrawingDCLine

from components.lineAC import AC_Line
from components.transformer import Transformer
from components.lineDC import DC_Line as DCLine
from components.converter import Converter
from components.HVDCStation import HVDC_Station
from components.HVDCLink import HVDC_Link

import matplotlib.pyplot as plt
import ast
import matplotlib
# import mpld3


# matplotlib.use('Agg')  # Use the Agg backend for non-interactive rendering

# Define Instances of each element
lineAC_A = AC_Line()
XFMR_A = Transformer()
ConverterA=Converter()
DC_Line=DCLine()
lineAC_B = AC_Line()
XFMR_B = Transformer()
ConverterB=Converter()

#Defining instances of stations and the element in each station

#Station A instance and elements
HVDCStationA=HVDC_Station()
HVDCStationA.AC_Line=lineAC_A
HVDCStationA.Transformer=XFMR_A
HVDCStationA.Converter=ConverterA
HVDCStationA.DC_line=DC_Line

#Station B instance and elements
HVDCStationB=HVDC_Station()
HVDCStationB.AC_Line=lineAC_B
HVDCStationB.Transformer=XFMR_B
HVDCStationB.Converter=ConverterB

#Defining the HVDC Link instance and the elements of that one
HVDCLink=HVDC_Link()
HVDCLink.StationA=HVDCStationA
HVDCLink.StationB=HVDCStationB
HVDCLink.DC_line=DC_Line


ui.page_opts(title="HVDC Link Power Flow",fillable=True)
with ui.sidebar(title="Main Inputs"):
    

######Selection of Topology. To implement in a future phase########

    # ui.input_select(
    #     "topology",
    #     "Topology select:",
    #     {"SMP": "SMP",
    #         "BIP": "BIP",
    #       },
    #       selected="SMP"
    # )


    ui.input_text("DcVoltage", "DC Symmetrical Voltage [kV]", "320")
    ui.input_text("ACVoltageA", "AC Nominal Voltage Network A [kV]", "110")  
    ui.input_text("ACVoltageB", "AC Nominal Voltage Network B [kV]", "110")


    ui.input_switch("ACLineStationA", "AC Line Station A", True)
    ui.input_switch("ACLineStationB", "AC Line Station B", True)

    ui.input_checkbox_group(
        "Outputlocations",
        "Signal Output Locations",
        ["PCC", "Converter","DC"],
        selected=["PCC", "Converter","DC"],
    )
   
    ui.input_checkbox_group(
        "SignalOutput",
        "Signal Outputs",
        ["Power", "Voltages", "Currents"],
        selected=["Power", "Voltages", "Currents"],
    )

with ui.navset_pill(id="tab", selected="Main HVDC Panel"):

    with ui.nav_panel("Main HVDC Panel"):

        with ui.layout_column_wrap():
            ui.page_opts(fillable=True)
            with ui.card(min_height="400px",max_height="400px", full_screen=False):
                ui.card_header("HVDC Operational Conditions")
                ui.page_opts(fillable=True)
                with ui.layout_column_wrap(
                    width=0.5,
                    # col_widths={(6,6)},
                    #row_heights=(2, 2),
                    # height="700px",
                    fill=True, fillable=True,
                ):
                
                    ui.input_slider("ActivePowerA", "Active Power PCC A [MW]", -2000, 2000, 500)
                    ui.input_slider("ReactivePowerB", "Reactive Power PCC B [Mvar]", -600, 600, 150)
                    ui.input_slider("ReactivePowerA", "Reactive Power PCC A [Mvar]", -600, 600, 150)
                    ui.input_slider("OperativeVoltageB", "Operative Voltage PCC B [pu]", 0.5, 1.5, 1.0)
                    ui.input_slider("OperativeVoltageA", "Operative Voltage PCC A [pu]", 0.5, 1.5, 1.0)
                    ui.input_slider("OperativeVoltageAngleB", "Operative Voltage Angle PCC B [deg]", -15, 20, 0)
                    ui.input_slider("OperativeVoltageAngleA", "Operative Voltage Angle PCC A [deg]", -15, 20, 0)
                    ui.input_action_button("simulation", "Update Calculation")


            with ui.card(min_height="400px",max_height="400px", full_screen=False):
                ui.card_header("HVDC Component Parameters")
                ui.page_opts(fillable=True)

                with ui.accordion(id="acc", open=False):
                    with ui.accordion_panel("AC Line Station A"):
                        with ui.panel_conditional("input.ACLineStationA"):
                            ui.input_text("LineLengthA", "Line Length [mi]", "50")

                            ui.input_select(
                                "circuitsA",
                                "Circuits to choose:",
                                {"1": "Single Circuit", "2":"Double Circuit"},selected= "2",
                            )

                            ui.input_select(
                                "neutralsA",
                                "Neutrals to choose:",
                                {"1": "Single Neutral", "2":"Double Neutral"},selected= "1",
                            )
                            #print("input select",{input.circuits()} )

                            
                            with ui.accordion(id="CircuitsinfoA", open="Circuits Information"):
                                with ui.accordion_panel("Circuit 1"):
                                    ui.input_text("Ckt1Phase1CordA", "Phase 1 coordinates (x,y) (ft)", "(-10,25)")
                                    ui.input_text("Ckt1Phase2CordA", "Phase 2 coordinates (x,y) (ft)", "(-10,35)")
                                    ui.input_text("Ckt1Phase3CordA", " Phase 3 coordinates (x,y) (ft)", "(-10,45)")
                                    ui.input_text("Ckt1RadiusA", "Conductor radius (in)", "0.881") #Bluebird ASCR by default
                                    ui.input_text("RacCkt1A", "AC Conductor resistance @ 75°C (Ω/kft)", "0.011")  #Bluebird ASCR by default
                                    ui.input_text("Ckt1AmpacityA", "Ampacity (A)", "1623")
                                    ui.input_text("Bundle1A", "Number of bundled conductors", "1")
                                    ui.input_text("BundleSeparation1A", "Separation of bundled conductors (ft)", "1")

                                with ui.accordion_panel("Circuit 2"):
                                    ui.input_text("Ckt2Phase1CordA", "Phase 1 coordinates (x,y) (ft)", "(10,25)")
                                    ui.input_text("Ckt2Phase2CordA", "Phase 2 coordinates (x,y) (ft)", "(10,35)")
                                    ui.input_text("Ckt2Phase3CordA", "Phase 3 coordinates (x,y) (ft)", "(10,45)")
                                    ui.input_text("Ckt2RadiusA", "Conductor radius (in)", "0.881") #Bluebird ASCR by default
                                    ui.input_text("RacCkt2A", "AC Conductor resistance @ 75°C (Ω/kft)", "0.011")  #Bluebird ASCR by default
                                    ui.input_text("Ckt2AmpacityA", "Ampacity (A)", "1623")
                                    ui.input_text("Bundle2A", "Number of bundled conductors", "1")
                                    ui.input_text("BundleSeparation2A", "Separation of bundled conductors (ft)", "1")

                                with ui.accordion_panel("Neutrals"):
                                    ui.input_text("Neutral1CordA", "Neutral 1 coordinates (x,y) (ft)", "(-7,55)")
                                    ui.input_text("Neutral2CordA", "Neutral 2 coordinates (x,y) (ft)", "(7,55)")
                                    ui.input_text("Neutral1RadiusA", "Neutral 1 radius (in)", "0.1925")         #7/8 Alumoweld steel wire by default
                                    ui.input_text("Neutral2RadiusA", "Neutral 2 radius (in)", "0.1925")
                                    ui.input_text("RacNeut1A", "Neutral 1 AC Conductor resistance @ 20°C (Ω/kft)", "0.4458")
                                    ui.input_text("RacNeut2A", "Neutral 2 AC Conductor resistance @ 20°C (Ω/kft)", "0.4458")


                    with ui.accordion_panel("Transformer Station A"): 
                        ui.input_text("transPowerRatingA", "Power rating [MVA]", "1000")
                        #ui.input_text("transNetworkVoltageA", "Nominal network voltage [kV]", "110")  
                        ui.input_text("transConverterVotlageA", "Nominal converter voltage [kV]", "345")
                        ui.input_text("transUkA", "Zcc  [%]", "20")
                        ui.input_text("transNoLoadLossesA", "No Load Losses [kW]", "250")
                        ui.input_text("transLoadLossesA", "Load Losses [kW]", "1000")
                        # ui.input_text("tapChangerPointA", "Tap position", "1")    #To implement in a later stage     
                    
                    with ui.accordion_panel("DC Line"):
                        ui.input_select(
                            "DCpoles",
                            "Poles:",
                            {"1": "Single Pole", "2":"Double Pole"},selected="2",
                        )

                        ui.input_text("LineLengthDC", "Line Length [mi]", "200")
                        # ui.input_text("DCPoles", "Poles)", "2")
                        ui.input_text("ConductorResistanceDC", "DC Conductor resistance @ 20°C (Ω/kft)", "0.0081") #ACSR Bluebird as default
                        ui.input_text("DCAmpacity", "Ampacity (A)", "1623")

                        with ui.panel_conditional("input.DCpoles==='1'"):
                            ui.input_text("GroundElectrodeDC", "DC Ground Electrode Resistance (Ω)", "8.5536")
                    
                    with ui.accordion_panel("Transformer Station B"):  
                        ui.input_text("transPowerRatingB", "Power rating [MVA]", "1000")
                        #ui.input_text("transNetworkVoltageB", "Nominal network voltage [kV]", "110")  
                        ui.input_text("transConverterVotlageB", "Nominal converter voltage [kV]", "345")
                        ui.input_text("transUkB", "Zcc  [%]", "20")
                        ui.input_text("transNoLoadLossesB", "No Load Losses [kW]", "250")
                        ui.input_text("transLoadLossesB", "Load Losses [kW]", "1000")
                        # ui.input_text("tapChangerPointB", "Tap position", "1") #To implement in a later stage

                    with ui.accordion_panel("AC Line Station B"):
                        with ui.panel_conditional("input.ACLineStationA"):
                            ui.input_text("LineLengthB", "Line Length [mi]", "50")

                            ui.input_select(
                                "circuitsB",
                                "Circuits to choose:",
                                {"1": "Single Circuit", "2":"Double Circuit"},selected= "2",
                            )

                            ui.input_select(
                                "neutralsB",
                                "Neutrals to choose:",
                                {"1": "Single Neutral", "2":"Double Neutral"},selected= "2",
                            )
                            #print("input select",{input.circuits()} )

                            with ui.accordion(id="CircuitsinfoB", open="Circuits Information"):
                                with ui.accordion_panel("Circuit 1"):
                                    ui.input_text("Ckt1Phase1CordB", "Phase 1 coordinates (x,y) (ft)", "(-10,25)")
                                    ui.input_text("Ckt1Phase2CordB", "Phase 2 coordinates (x,y) (ft)", "(-10,35)")
                                    ui.input_text("Ckt1Phase3CordB", " Phase 3 coordinates (x,y) (ft)", "(-10,45)")
                                    ui.input_text("Ckt1RadiusB", "Conductor radius (in)", "0.881")
                                    ui.input_text("RacCkt1B", "AC Conductor resistance @ 75°C (Ω/kft)", "0.011")
                                    ui.input_text("Ckt1AmpacityB", "Ampacity (A)", "1623")
                                    ui.input_text("Bundle1B", "Number of bundled conductors", "1")
                                    ui.input_text("BundleSeparation1B", "Separation of bundled conductors (ft)", "1")

                                with ui.accordion_panel("Circuit 2"):
                                    ui.input_text("Ckt2Phase1CordB", "Phase 1 coordinates (x,y) (ft)", "(10,25)")
                                    ui.input_text("Ckt2Phase2CordB", "Phase 2 coordinates (x,y) (ft)", "(10,35)")
                                    ui.input_text("Ckt2Phase3CordB", "Phase 3 coordinates (x,y) (ft)", "(10,45)")
                                    ui.input_text("Ckt2RadiusB", "Conductor radius (in)", "0.881")
                                    ui.input_text("RacCkt2B", "AC Conductor resistance @ 75°C (Ω/kft)", "0.011")
                                    ui.input_text("Ckt2AmpacityB", "Ampacity (A)", "1623")
                                    ui.input_text("Bundle2B", "Number of bundled conductors", "1")
                                    ui.input_text("BundleSeparation2B", "Separation of bundled conductors (ft)", "1")
                                with ui.accordion_panel("Neutrals"):
                                    ui.input_text("Neutral1CordB", "Neutral 1 coordinates (x,y) (ft)", "(-7,55)")
                                    ui.input_text("Neutral2CordB", "Neutral 2 coordinates (x,y) (ft)", "(7,55)")
                                    ui.input_text("Neutral1RadiusB", "Neutral 1 radius (in)", "0.1925")
                                    ui.input_text("Neutral2RadiusB", "Neutral 2 radius (in)", "0.1925")
                                    ui.input_text("RacNeut1B", "Neutral 1 AC Conductor resistance @ 20°C (Ω/kft)", "0.4458")
                                    ui.input_text("RacNeut2B", "Neutral 2 AC Conductor resistance @ 20°C (Ω/kft)", "0.4458")

        with ui.card(min_height="400px"):
            ui.page_opts(fillable=True)
            # @reactive.effect
            @render.plot()
            @reactive.event(input.simulation, input.ActivePowerA,input.ReactivePowerA,input.ReactivePowerB,input.OperativeVoltageA,input.OperativeVoltageB,
                            input.OperativeVoltageAngleA,input.OperativeVoltageAngleB, input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                            input.ACLineStationA,input.ACLineStationB, input.signalOutputACLineA,input.Outputlocations,
                            ignore_init=False)
            
            def render_plot_SMP():

                return plot_SMP()
    
    with ui.nav_panel("Line A"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputACLineA",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputACLineA, input.simulation,
                        ignore_init=False)
        
        def render_plot_line():
            if input.ACLineStationA():
                return Plot_LineA()
            else:
                return None
            
        def render_plot_SMP():

                return plot_SMP()

    with ui.nav_panel("XFMR A"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputXFMRA",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputXFMRA, input.simulation,
                        ignore_init=False)
        
        def render_plot_XFMRA():

            return plot_XFMRA()
        
        def render_plot_SMP():

                return plot_SMP()

    with ui.nav_panel("Converter A"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputConvA",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputConvA, input.simulation,
                        ignore_init=False)
        
        def render_plot_ConvA():

            return plot_ConvA()

    with ui.nav_panel("DC Line"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputDCLine",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputDCLine, input.simulation,
                        ignore_init=False)
        
        def render_plot_lineDC():
            return Plot_LineDC()
        
    with ui.nav_panel("Converter B"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputConvB",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputConvB, input.simulation,
                        ignore_init=False)
        
        def render_plot_ConvB():

            return plot_ConvB()

    with ui.nav_panel("XFMR B"):
        ui.page_opts(fillable=True)
        ui.input_checkbox_group(
                                "signalOutputXFMRB",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputXFMRB, input.simulation,
                        ignore_init=False)
        
        def render_plot_XFMRB():

            return plot_XFMRB()
    
    with ui.nav_panel("Line B"):
        ui.input_checkbox_group(
                                "signalOutputACLineB",
                                "Signal output",
                                ["Active Power", "Reactive Power", "Voltage", "Current", "Parameters", "Losses"],
                                selected=["Active Power", "Reactive Power", "Voltage", "Current", "Parameters","Losses"],
                            )
        @render.plot()
        @reactive.event(input.DcVoltage, input.ACVoltageA, input.ACVoltageB,input.SignalOutput,
                        input.ACLineStationA,input.ACLineStationB,input.signalOutputACLineA, input.simulation,
                        ignore_init=False)
        
        def render_plot_linB():

            if input.ACLineStationB():
                return Plot_LineB()
            
            else:
                return None

 
@reactive.calc
def POWERFLOW():
    # print("input.ACLineStationB",input.ACLineStationB)
    # print("input.ACLineStationA",input.ACLineStationA)
    # HVDCLink.HVDC_Powerflow()
    return


def plot_SMP():
    ui.page_opts(fillable=True)

    UpdateCalcs()
    
    labels = input.SignalOutput()

    labels2=input.Outputlocations()

    # print("labels",labels)
    print("---------------------------------------------------------------------------------------------",
          "-----------------------------------------------------------------------------------------")
    
    fig, ax = plt.subplots(figsize=(30, 30))
    Plot_SMP = DrawingSMP(fig, ax, AHasLine=input.ACLineStationA(), BHasLine=input.ACLineStationB())
    Plot_SMP.draw()
    Plot_SMP.label_SMP_class(HVDCLink,labels,labels2)
    # print("PpccB",HVDCLink.PpccB)
    
    ax.axis('scaled')
    plt.axis('off')
    return fig


def Plot_LineA():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsline=input.signalOutputACLineA()

    # print("labelsline", labelsline)

    # Plot results
    Plot_Line = DrawingACLine(ax, 0, 0)
    Plot_Line.draw()
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_Line.label_lineAC_class(HVDCLink.StationA.AC_Line, labelsline)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def Plot_LineB():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsline=input.signalOutputACLineB()

    # print("labelsline", labelsline)

    # Plot results
    Plot_Line = DrawingACLine(ax, 0, 0)
    Plot_Line.draw()
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_Line.label_lineAC_class(HVDCLink.StationB.AC_Line, labelsline)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def plot_XFMRA():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsXFMRA=input.signalOutputXFMRA()

    # print("labelsline", labelsXFMRA)

    if HVDCLink.AHasLine:
        labelstoprint=[HVDCLink.StationA.AC_Line.PL[0], HVDCLink.StationA.AC_Line.QL[0], HVDCLink.StationA.AC_Line.UL[0], HVDCLink.StationA.Pc, HVDCLink.StationA.Qc,HVDCLink.StationA.Uc]
    else:
        labelstoprint=[HVDCLink.StationA.Ppcc, HVDCLink.StationA.Qpcc, HVDCLink.StationA.Upcc*HVDCLink.StationA.Vpccop_magpu, HVDCLink.StationA.Pc, HVDCLink.StationA.Qc,HVDCLink.StationA.Uc]

    # Plot results
    Plot_XFMR_A = DrawingTransformer(ax, 0, 0)
    Plot_XFMR_A.draw()
    
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_XFMR_A.label_transformer_class(labelstoprint, HVDCLink.StationA.Transformer, labelsXFMRA)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def plot_XFMRB():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsXFMRB=input.signalOutputXFMRB()

    # print("labelsline", labelsXFMRB)

    if HVDCLink.BHasLine:
        labelstoprint=[HVDCLink.StationB.AC_Line.PL[0], HVDCLink.StationB.AC_Line.QL[0], HVDCLink.StationB.AC_Line.UL[0], HVDCLink.StationB.Pc, HVDCLink.StationB.Qc,HVDCLink.StationB.Uc]
    else:
        labelstoprint=[HVDCLink.StationB.Ppcc, HVDCLink.StationB.Qpcc, HVDCLink.StationB.Upcc*HVDCLink.StationB.Vpccop_magpu, HVDCLink.StationB.Pc, HVDCLink.StationB.Qc,HVDCLink.StationB.Uc]    

    # Plot results
    Plot_XFMR_B = DrawingTransformer(ax, 0, 0)
    Plot_XFMR_B.draw()
    
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_XFMR_B.label_transformer_class(labelstoprint, HVDCLink.StationB.Transformer, labelsXFMRB)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def plot_ConvA():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsline=input.signalOutputConvA()

    # print("labelsline", labelsline)

    # Plot results
    Plot_ConvA = DrawingConverter_A(ax, 0, 0)
    Plot_ConvA.draw()
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_ConvA.label_Conv_class(HVDCLink.StationA, labelsline)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def plot_ConvB():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsline=input.signalOutputConvB()

    # print("labelsline", labelsline)

    # Plot results
    Plot_ConvB = DrawingConverterB(ax, 0, 0)
    Plot_ConvB.draw()
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_ConvB.label_Conv_class(HVDCLink.StationB, labelsline)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def Plot_LineDC():

    UpdateCalcs()

    fig, ax = plt.subplots(figsize=(30, 30))

    labelsline=input.signalOutputDCLine()

    # print("labelsline", labelsline)

    # Plot results
    Plot_LineDC = DrawingDCLine(ax, 0, 0)
    Plot_LineDC.draw()
    # HVDCLink.StationA.AC_Line.absolute_power_flow()
    Plot_LineDC.label_lineDC_class(HVDCLink, labelsline)
    # print("HVDCLink.StationA.AC_Line.ppcc",HVDCLink.StationA.AC_Line.Ppcc)
    # print("HVDCLink.StationA.ppcc",HVDCLink.StationA.Ppcc)

    ax.axis('scaled')
    plt.axis('off')

    return fig

def UpdateCalcs():
    #Load inputs of the elements
    HVDCLink.UpccA = float(input.ACVoltageA()) * 1e3
    HVDCLink.UpccB = float(input.ACVoltageB()) * 1e3
    HVDCLink.Udc = float(input.DcVoltage()) * 1e3 * 2
    HVDCLink.VpccApu = float(input.OperativeVoltageA())
    HVDCLink.VpccBpu = float(input.OperativeVoltageB())
    HVDCLink.VpccAop_angle_deg = float(input.OperativeVoltageAngleA())
    HVDCLink.VpccBop_angle_deg = float(input.OperativeVoltageAngleB())
    HVDCLink.PpccA = float(input.ActivePowerA()) * 1e6
    HVDCLink.QpccA = float(input.ReactivePowerA()) * 1e6
    HVDCLink.QpccB = float(input.ReactivePowerB()) * 1e6

    HVDCLink.AHasLine=input.ACLineStationA._value
    HVDCLink.BHasLine=input.ACLineStationB._value
    # print("input.ACLineStationB",input.ACLineStationB)

    # Update AC Line A parameters
    lineAC_A.Length = float(input.LineLengthA())
    lineAC_A.CktNumb = float(input.circuitsA())
    lineAC_A.NeutNumb = float(input.neutralsA())
    lineAC_A.Ckt1Phase1Cord = ast.literal_eval(input.Ckt1Phase1CordA())
    lineAC_A.Ckt1Phase2Cord = ast.literal_eval(input.Ckt1Phase2CordA())
    lineAC_A.Ckt1Phase3Cord = ast.literal_eval(input.Ckt1Phase3CordA())
    lineAC_A.Ckt2Phase1Cord = ast.literal_eval(input.Ckt2Phase1CordA())
    lineAC_A.Ckt2Phase2Cord = ast.literal_eval(input.Ckt2Phase2CordA())
    lineAC_A.Ckt2Phase3Cord = ast.literal_eval(input.Ckt2Phase3CordA())
    lineAC_A.Ckt1Radius = float(input.Ckt1RadiusA()) / 12
    lineAC_A.Ckt2Radius = float(input.Ckt2RadiusA()) / 12
    lineAC_A.RacCkt1in = float(input.RacCkt1A())
    lineAC_A.RacCkt2in = float(input.RacCkt2A())
    lineAC_A.Ckt1Ampacity = float(input.Ckt1AmpacityA())
    lineAC_A.Ckt2Ampacity = float(input.Ckt2AmpacityA())
    lineAC_A.Groun1Cord = ast.literal_eval(input.Neutral1CordA())
    lineAC_A.Groun2Cord = ast.literal_eval(input.Neutral2CordA())
    lineAC_A.Neutral1Radius = float(input.Neutral1RadiusA()) / 12
    lineAC_A.Neutral2Radius = float(input.Neutral2RadiusA()) / 12
    lineAC_A.RacNeut1in = float(input.RacNeut1A())
    lineAC_A.RacNeut2in = float(input.RacNeut2A())

    # Update Transformer A parameters
    XFMR_A.St = float(input.transPowerRatingA()) * 1e6
    XFMR_A.UC = float(input.transConverterVotlageA()) * 1e3
    XFMR_A.Uk = float(input.transUkA()) / 100
    XFMR_A.losscu = float(input.transLoadLossesA()) * 1e3
    XFMR_A.lossfe = float(input.transNoLoadLossesA()) * 1e3
    # XFMR_A.tap_oper = float(input.tapChangerPointA())

    # Update DC Line parameters
    DC_Line.Length = float(input.LineLengthDC())
    DC_Line.poles = float(input.DCpoles())
    DC_Line.RdcCondin = float(input.ConductorResistanceDC())
    DC_Line.CktAmpacity = float(input.DCAmpacity())
    DC_Line.GroundElectrode=float(input.GroundElectrodeDC())

    # Update Transformer B parameters
    XFMR_B.St = float(input.transPowerRatingB()) * 1e6
    XFMR_B.UC = float(input.transConverterVotlageB()) * 1e3
    XFMR_B.Uk = float(input.transUkB()) / 100
    XFMR_B.losscu = float(input.transLoadLossesB()) * 1e3
    XFMR_B.lossfe = float(input.transNoLoadLossesB()) * 1e3
    # XFMR_B.tap_oper = float(input.tapChangerPointB())

    # Update AC Line B parameters
    lineAC_B.Length = float(input.LineLengthB())
    lineAC_B.CktNumb = float(input.circuitsB())
    lineAC_B.NeutNumb = float(input.neutralsB())
    lineAC_B.Ckt1Phase1Cord = ast.literal_eval(input.Ckt1Phase1CordB())
    lineAC_B.Ckt1Phase2Cord = ast.literal_eval(input.Ckt1Phase2CordB())
    lineAC_B.Ckt1Phase3Cord = ast.literal_eval(input.Ckt1Phase3CordB())
    lineAC_B.Ckt2Phase1Cord = ast.literal_eval(input.Ckt2Phase1CordB())
    lineAC_B.Ckt2Phase2Cord = ast.literal_eval(input.Ckt2Phase2CordB())
    lineAC_B.Ckt2Phase3Cord = ast.literal_eval(input.Ckt2Phase3CordB())
    lineAC_B.Ckt1Radius = float(input.Ckt1RadiusB()) / 12
    lineAC_B.Ckt2Radius = float(input.Ckt2RadiusB()) / 12
    lineAC_B.RacCkt1in = float(input.RacCkt1B())
    lineAC_B.RacCkt2in = float(input.RacCkt2B())
    lineAC_B.Ckt1Ampacity = float(input.Ckt1AmpacityB())
    lineAC_B.Ckt2Ampacity = float(input.Ckt2AmpacityB())
    lineAC_B.Groun1Cord = ast.literal_eval(input.Neutral1CordB())
    lineAC_B.Groun2Cord = ast.literal_eval(input.Neutral2CordB())
    lineAC_B.Neutral1Radius = float(input.Neutral1RadiusB()) / 12
    lineAC_B.Neutral2Radius = float(input.Neutral2RadiusB()) / 12
    lineAC_B.RacNeut1in = float(input.RacNeut1B())
    lineAC_B.RacNeut2in = float(input.RacNeut2B())

    # Here is where hte magic happens ???!!! 
    HVDCLink.HVDC_Powerflow()


