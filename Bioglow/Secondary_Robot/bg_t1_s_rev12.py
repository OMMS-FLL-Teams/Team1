#
# task revision number
task_number="1"    
task_revision="12"
#
import robot_library_rev34 as RL

async def T1_Run(): 

    #   enter the list of missions
    print ("Task ",task_number," Rev ",task_revision," - Missions 1, 2")

    await RL.initializeRobotForTask()
    
    waitForPrompt=False  # let's you step through each robot command or run a bunch then go step by step
    RL.debugL1=True     # some debug information
    RL.debugL2=False     # a lot of debug information

    await RL.wait(1000)
    if RL.debugL1: print("mission 1: drone survey")
    await RL.driveRobot(100,750,500,"hold",waitForPrompt)
    await RL.turnRobot(-10,200,200,"hold",waitForPrompt)
    await RL.driveRobot(200,750,500,"hold",waitForPrompt)
    await RL.turnRobot(-40,100,100,"hold",waitForPrompt)
    await RL.turnRobot(40,100,100,"hold",waitForPrompt)
    await RL.driveRobot(-200,750,500,"hold",waitForPrompt)
    await RL.turnRobot(10,200,200,"hold",waitForPrompt)
    await RL.driveRobot(-100,750,500,"hold",waitForPrompt)
    
    
    if RL.debugL1: print("mission 2: exploding seeds")
    await RL.turnRobot(-50,150,500,"hold",waitForPrompt)
    await RL.driveRobot(260,150,500,"hold",waitForPrompt)
    await RL.moveAttachment("left",-800,500,False,"hold",False,True, waitForPrompt)
    await RL.driveRobot(-350,200,500,"hold",waitForPrompt)
    
    if RL.debugL1: print("  description of the first step in the task")
    #await RL.turnRobot(-37,300,250,"hold",waitForPrompt)
    #await RL.moveAttachment("right",150,100,False,"hold",True,True, waitForPrompt)
    #await RL.driveRobot(230,150,500,"hold",waitForPrompt)
    #await RL.moveAttachment("right",140,100,False,"hold",False,True, waitForPrompt)
    #await RL.driveRobot(-150,150,500,"hold",waitForPrompt)
    
    
    
    
    
    
    
    
    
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