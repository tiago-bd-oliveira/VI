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

# We Create an instance of vtkConeSource and set some of its
# properties. The instance of vtkConeSource "cone" is part of a
# visualization pipeline (it is a source process object); it produces data
# (output type is vtkPolyData) which other filters may process.

coneSource = vtk.vtkConeSource(resolution=50)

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

coneActor = vtk.vtkActor()

coneActor.SetMapper(coneMapper)

# Create the Renderer and assign actors to it. A renderer is like a
# viewport. It is part or all of a window on the screen and it is
# responsible for drawing the actors it has.  We also set the background
# color here.
ren = vtk.vtkRenderer()
ren.AddActor( coneActor )

# Finally we create the render window which will show up on the screen.
# We put our renderer into the render window using AddRenderer. We also
# set the size to be 300 pixels by 300.

renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren)

renWin.SetWindowName('Cone')

# (color, position) of each light; all point towards the origin
LIGHTS = [
    ((1, 0, 0), (-5, 0, 0)),  # red
    ((0, 1, 0), (0, 0, -5)),  # green
    ((0, 0, 1), (5, 0, 0)),   # blue
    ((1, 1, 0), (0, 0, 5)),   # yellow
]


def add_light(color, position):
    """Add a light and an unlit sphere (radius 0.5) marking its position."""
    light = vtk.vtkLight()
    light.SetColor(*color)
    light.SetPosition(*position)
    light.SetFocalPoint(0, 0, 0)
    ren.AddLight(light)

    sphere = vtk.vtkSphereSource(radius=0.5, center=position)
    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(sphere.GetOutputPort())
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    prop = actor.GetProperty()
    prop.SetColor(*color)
    prop.LightingOff()  # unaffected by the other lights
    ren.AddActor(actor)


for color, position in LIGHTS:
    add_light(color, position)

iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)
iren.Initialize()
iren.Start()
