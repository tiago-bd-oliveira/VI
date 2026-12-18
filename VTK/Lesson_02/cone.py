###############################################################################
#       						Cone.py
###############################################################################

# This example creates a polygonal model of a Cone e visualize the results in a
# VTK render window.
# The program creates the cone, rotates it 360º and closes
# The pipeline  source -> mapper -> actor -> renderer  is typical
# and can be found in most VTK programs

# Imports
import vtk

class vtkMyCallback(object):
    def __init__(self, renderer):
        self.ren = renderer

    def __call__(self, caller, ev):
        # Just do this to demonstrate who called callback and the event that triggered it.
        print(caller.GetClassName(), 'Event Id:', ev)
        # Now print the camera position.
        print("Camera Position: %f, %f, %f" % (self.ren.GetActiveCamera().GetPosition()[0],self.ren.GetActiveCamera().GetPosition()[1],self.ren.GetActiveCamera().GetPosition()[2]))


# We Create an instance of vtkConeSource and set some of its
# properties. The instance of vtkConeSource "cone" is part of a
# visualization pipeline (it is a source process object); it produces data
# (output type is vtkPolyData) which other filters may process.

coneSource = vtk.vtkConeSource()

# We create an instance of vtkPolyDataMapper to map the polygonal data
# into graphics primitives. We connect the output of the cone source
# to the input of this mapper.

coneMapper = vtk.vtkPolyDataMapper()
coneMapper.SetInputConnection( coneSource.GetOutputPort() )

# We create an actor to represent the cone. The actor orchestrates rendering
# of the mapper's graphics primitives. An actor also refers to properties
# via a vtkProperty instance, and includes an internal transformation
# matrix. We set this actor's mapper to be coneMapper which we created
# above.

property = vtk.vtkProperty()
property.SetColor(1.0, 0.3882, 0.2784)
property.SetDiffuse(0.7)
property.SetSpecular(0.4)
property.SetSpecularPower(20)
property.SetOpacity(0.5)

coneActor = vtk.vtkActor()
coneActor.SetMapper(coneMapper)
coneActor.SetProperty(property)

coneActor2 = vtk.vtkActor()
coneActor2.SetMapper(coneMapper)
coneActor2.SetPosition(0, 2, 0)
coneActor2.SetProperty(property)

# Create the Renderer and assign actors to it. A renderer is like a
# viewport. It is part or all of a window on the screen and it is
# responsible for drawing the actors it has.  We also set the background
# color here.
ren = vtk.vtkRenderer()
ren.AddActor( coneActor )
ren.AddActor( coneActor2 )
ren.SetBackground(1.0, 0.55, 0.41)

mo1 = vtkMyCallback(ren)
ren.AddObserver(vtk.vtkCommand.AnyEvent,mo1)

# Finally we create the render window which will show up on the screen.
# We put our renderer into the render window using AddRenderer. We also
# set the size to be 300 pixels by 300.

renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren)

renWin.SetSize(640, 480)
renWin.SetWindowName('Cone')




# Adds a render window interactor to the cone example to
# enable user interaction (e.g. to rotate the scene)
iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)
iren.Initialize()
iren.Start()
