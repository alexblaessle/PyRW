#Simple example script of a random walker performing a SCCRW

import pyrw
import numpy as np

#Create RW
rw=pyrw.RWRW.RW()

#Grab domain
d=rw.domain

#Build circular domain
vcenter=d.addVertex([0,0])
c=d.addCircle(vcenter,35)

##Add run
r=rw.addNRuns(1)

#Draw domain
d.draw(ann=False)

#Add predator random walker to the middle of the circular domain
w=rw.addWalker(BCtyp='setBack',typ='pred',RWtyp='SCCRW')

# Define some properties of RWer
w.step.setOrigGamma(0.8)
w.step.setGammaStep(0.3)
w.step.setGammaMin(0.2)

#Define walker of interest
rw.setVarForAllRuns('walkerOfInterest',w)

# Run 
rw.runs[0].start(plotStep=False)

# Plot trajectory
rw.runs[0].plotTraj()

raw_input("Done, press [ENTER] to quit")

