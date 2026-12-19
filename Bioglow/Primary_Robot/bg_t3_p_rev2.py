# Robot Lib Demonstration
#
# task revision number
task_number="3"     # enter the task number here 
task_revision="2"
#
import robot_library_rev34 as RL

async def T3_Run(): 

    #   enter the list of missions
    print ("Task ",task_number," Rev ",task_revision," - Mission 8")

    await RL.initializeRobotForTask()
    
    waitForPrompt=False  # let's you step through each robot command or run a bunch then go step by step
    RL.debugL1=False     # some debug information
    RL.debugL2=False     # a lot of debug information

    await RL.wait(1000)
    if RL.debugL1: print(" Mission 8: Tangled (tree)")

    await RL.driveRobot(400,750,500,"hold",waitForPrompt)
    await RL.turnRobot(55,200,200,"hold",waitForPrompt)
    await RL.driveRobot(395,750,500,"hold",waitForPrompt)
    await RL.turnRobot(-55,200,200,"hold",waitForPrompt)
    await RL.moveAttachment("right",68,100,False,"hold",True,True, waitForPrompt)
    await RL.driveRobot(110,750,500,"hold",waitForPrompt)
    await RL.moveAttachment("right",5,100,False,"hold",False,True, waitForPrompt)
    await RL.moveAttachment("left",1100,500,False,"hold",True,True, waitForPrompt)
    await RL.moveAttachment("left",400,500,False,"hold",False,True, waitForPrompt)
    await RL.driveRobot(-110,300,500,"hold",waitForPrompt)

    if RL.debugL1: print("  mission 5: reaching roots")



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

