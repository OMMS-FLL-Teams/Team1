# Robot Lib Demonstration
#
# task revision number
task_number="8"      
task_revision="6"
#
import robot_library_rev34 as RL

async def T8_Run(): 

     #   enter the list of missions
    print ("Task ",task_number," Rev ",task_revision," - Missions 6, 11, 7, 12 (Y), 15 ")

    await RL.initializeRobotForTask()
    
    waitForPrompt=False  # let's you step through each robot command or run a bunch then go step by step
    RL.debugL1=True     # some debug information
    RL.debugL2=False     # a lot of debug information

    await RL.wait(1000)
    if RL.debugL1: print("  Mission 06: Leafcutter Frenzy")
    await RL.driveRobot(650,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    await RL.turnRobot(-90,100,100,"hold",waitForPrompt)
    await RL.driveRobot(100,750,500,"hold",waitForPrompt)
    #await RL.moveAttachment("right",0,150,False,"hold",True,True, waitForPrompt)#to lower attachment
    await RL.moveAttachment("right",76,100,False,"hold",False,True, waitForPrompt)#to lower attachment
    await RL.turnRobot(67,50,30,"hold",waitForPrompt)
    await RL.turnRobot(-67,200,200,"hold",waitForPrompt)
    #await RL.moveAttachment("right",0,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",-165,1000,False,"hold",False,True, waitForPrompt)

    if RL.debugL1: print("  Mission 11: Window to the Past")
    await RL.driveRobot(170,750,500,"hold",waitForPrompt)
    await RL.turnRobot(44,200,200,"hold",waitForPrompt)
    await RL.driveRobot(-60,750,500,"hold",waitForPrompt)
    await RL.turnRobot(-11,200,200,"hold",waitForPrompt)
    #await RL.driveRobot(50,750,500,"hold",waitForPrompt)
    #await RL.turnRobot(-5,25,25,"hold",waitForPrompt)

    if RL.debugL1: print("  Mission 07: Humongous Fungus")
    await RL.driveRobot(-220,750,500,"hold",waitForPrompt)
    await RL.turnRobot(44,200,200,"hold",waitForPrompt)
    await RL.driveRobot(95,750,500,"hold",waitForPrompt)
    await RL.moveAttachment("right",70,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    await RL.moveAttachment("right",0,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.driveRobot(-100,750,500,"hold",waitForPrompt)
    await RL.moveAttachment("right",72,150,False,"hold",False,True, waitForPrompt)#to lower attachment

    if RL.debugL1: print("  Mission 12: Forest Elder (Y shaped piece)")
    await RL.driveRobot(50,750,500,"hold",waitForPrompt)
    await RL.turnRobot(80,200,200,"hold",waitForPrompt)

    await RL.driveRobot(100,750,500,"hold",waitForPrompt) #125
    await RL.turnRobot(-10,200,200,"hold",waitForPrompt)
    await RL.moveAttachment("right",0,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    await RL.moveAttachment("right",72,150,False,"hold",False,True, waitForPrompt)#to lower attachment


    if RL.debugL1: print("  Mission 15: Biocentric Architecture")

    #await RL.driveRobot(-100,750,500,"hold",waitForPrompt)
    #await RL.moveAttachment("right",0,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.turnRobot(-45,200,200,"hold",waitForPrompt)
    #await RL.driveRobot(600,750,500,"hold",waitForPrompt)
    # example of using an "if" statement to allow different robots to have slightly different settings
    #if RL.hubname == "T1PrimaryHub"   : await RL.driveRobot(690,750,500,"hold",waitForPrompt)
    #if RL.hubname == "T1SecondaryHub" : await RL.driveRobot(695,740,500,"hold",waitForPrompt)
    

    # 
    #  Syntax for the Robot Library commands (for reference) and an example
    # 
    # moveAttachment(attachmentStr,degrees,speed,waitMode,stopMode,resetAngle,stallDetect,waitForPrompt)
    # await RL.moveAttachment("right",-165,1000,False,"hold",False,True, waitForPrompt)
    #
    # driveRobot(dist,speed, accel,stopMode,waitForPrompt)
    # await RL.driveRobot(690,750,500,"hold",waitForPrompt)
    #
    # turnRobot(dir, turnAccel, turnRate, stopMode, waitForPrompt)
    # await RL.turnRobot(-40,200,200,"hold",waitForPrompt)
    #
    # driveRobotInArc(radius,mode,angleOrDist,speed,accel,turnAccel,turnRate,stopMode,waitForPrompt)
    # 
    #
    # driveRobotInArcAndLift(radius,mode,angleOrDist,attachmentStr,degrees,aSpeed,stopMode,resetAngle,stallDetect,waitForPrompt)
    #
    #
    # driveRobotAndLift(dist,dSpeed,accel,attachmentStr,degrees,aSpeed,stopMode,resetAngle,stallDetect,waitForPrompt)
    #
    #
    # turnRobotAndLift(dir,turnAccel, turnRate,attachmentStr,degrees,aSpeed,stopMode,resetAngle,stallDetect,waitForPrompt)
    #
    #
    #