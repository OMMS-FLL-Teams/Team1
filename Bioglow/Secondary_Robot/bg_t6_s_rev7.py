# Robot Lib Demonstration
#
# task revision number
task_number="6"     # enter the task number here 
task_revision="7"
#
import robot_library_rev34 as RL

# change # in T#_Run() to the number of the task
async def T6_Run(): 

     #   enter the list of missions
    print ("Task ",task_number," Rev ",task_revision," - Mission 12 (loop)")

    await RL.initializeRobotForTask()
    
    waitForPrompt=False  # let's you step through each robot command or run a bunch then go step by step
    RL.debugL1=False     # some debug information
    RL.debugL2=False     # a lot of debug information

    await RL.wait(1000)
    if RL.debugL1: print("  Mission 12: Forest Elder (red loop)")
    await RL.driveRobot(425,750,500,"hold",waitForPrompt) #from start point, move forward to M12
    await RL.turnRobot(20,200,200,"hold",waitForPrompt) #turn right
    await RL.driveRobot(37,750,500,"hold",waitForPrompt) # move forward a bit
    await RL.turnRobot(-17,75,200,"hold",waitForPrompt) # to grab, rotate left
    await RL.driveRobot(-140,47,500,"hold",waitForPrompt) # now move backwards slowly
    await RL.turnRobot(17,20,200,"hold",waitForPrompt) # a full tern to drop the ring 
    await RL.driveRobot(25,47,500,"hold",waitForPrompt) # now move backwards slowly
    await RL.turnRobot(35,20,100,"hold",waitForPrompt) # a full tern to drop the ring 
    #await RL.turnRobot(35,20,200,"hold",waitForPrompt) #to commence M?

    if RL.debugL1: print("  Mission ?")
    await RL.driveRobot(-50,750,500,"hold",waitForPrompt) # move backwards a bit
    await RL.turnRobot(-50,75,200,"hold",waitForPrompt) #to start M?
    await RL.driveRobot(-250,750,500,"hold",waitForPrompt) #
    #await RL.turnRobot(-72,75,200,"hold",waitForPrompt) #
    #await RL.driveRobot(10,750,500,"hold",waitForPrompt) #
    #await RL.turnRobot(-72,75,200,"hold",waitForPrompt) #
    #start mission 3 
    #await RL.driveRobot(-50,750,500,"hold",waitForPrompt) #from start point 3rd thick line, move forward to M?
    #await RL.turnRobot(-100,75,200,"hold",waitForPrompt) # to push, rotate left
    #await RL.moveAttachment("right",0,150,False,"hold",True,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",70,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.driveRobot(130,750,500,"hold",waitForPrompt) #to move foward before lifting
    
    #await RL.moveAttachment("right",-35,150,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.moveAttachment("right",35,75,False,"hold",False,True, waitForPrompt)#to lower attachment
    #await RL.driveRobot(-130,750,500,"hold",waitForPrompt) #to move foward before lifting
    #await RL.moveAttachment("right",-70,75,False,"hold",False,True, waitForPrompt)#to lower attachment
    
















    
    #await RL.moveAttachment("right",-165,1000,False,"hold",False,True, waitForPrompt)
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
