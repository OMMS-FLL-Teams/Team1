# Robot Lib Demonstration
#
# task revision number
task_number="7"     # enter the task number here 
task_revision="5"
#
import robot_library_rev34 as RL

async def T7_Run(): 

    #   enter the list of missions
    print ("Task ",task_number," Rev ",task_revision," - Mission 13")

    await RL.initializeRobotForTask()
    
    waitForPrompt=False  # let's you step through each robot command or run a bunch then go step by step
    RL.debugL1=False     # some debug information
    RL.debugL2=False     # a lot of debug information

    await RL.wait(1000)
    if RL.debugL1: print("  Mission 13: Keystone Species  ")
    #await RL.driveRobot(325,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    #await RL.moveAttachment("right",0,165,False,"hold",True,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",65,50,False,"hold",False,True, waitForPrompt)#to raise attachment
    #await RL.driveRobot(-325,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    await RL.driveRobot(725,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    await RL.turnRobot(45,75,200,"hold",waitForPrompt) # to push, rotate left

    #await RL.turnRobot(-70,75,200,"hold",waitForPrompt) # to push, rotate left
    #await RL.driveRobot(10,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    #await RL.turnRobot(-110,75,200,"hold",waitForPrompt) # to push, rotate left
    #await RL.driveRobot(-190,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    #await RL.turnRobot(-100,75,200,"hold",waitForPrompt) # to push, rotate left
    #await RL.moveAttachment("right",0,150,False,"hold",True,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",70,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.driveRobot(130,750,500,"hold",waitForPrompt) #to move foward before lifting
    
    #await RL.moveAttachment("right",-35,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",-70,75,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.driveRobot(-130,750,500,"hold",waitForPrompt)
    #await RL.turnRobot(-40,200,200,"hold",waitForPrompt)
    #await RL.moveAttachment("right",-90,1000,False,"hold",False,True, waitForPrompt)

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
