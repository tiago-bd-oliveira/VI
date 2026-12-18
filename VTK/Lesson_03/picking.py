# Glyph example + point picking: left-click (or press P) over the model to pick a point.
# The picked 3D coordinates are printed, shown as text next to the point,
# and marked with a small yellow sphere.
import vtk

sphereSource = vtk.vtkSphereSource()
sphereSource.SetThetaResolution(12)
sphereSource.SetPhiResolution(12)

sphereMapper = vtk.vtkPolyDataMapper()
sphereMapper.SetInputConnection(sphereSource.GetOutputPort())
sphereActor = vtk.vtkActor()
sphereActor.SetMapper(sphereMapper)
sphereActor.GetProperty().SetColor(0.2, 0.63, 0.79)

# The glyph (cone points along +X by default)
coneSource = vtk.vtkConeSource()
coneSource.SetResolution(6)

glyph = vtk.vtkGlyph3D()
glyph.SetInputConnection(sphereSource.GetOutputPort())   # where to put glyphs
glyph.SetSourceConnection(coneSource.GetOutputPort())    # what to put there
glyph.SetVectorModeToUseNormal()   # orient each cone along the point normal
glyph.SetScaleModeToDataScalingOff()  # ignore data, use a constant size
glyph.SetScaleFactor(0.25)         # cone size relative to its source (0.25x)

glyphMapper = vtk.vtkPolyDataMapper()
glyphMapper.SetInputConnection(glyph.GetOutputPort())
glyphActor = vtk.vtkActor()
glyphActor.SetMapper(glyphMapper)
glyphActor.GetProperty().SetColor(1.0, 0.39, 0.28)

# Marker sphere, hidden until something is picked
markerSource = vtk.vtkSphereSource()
markerSource.SetRadius(0.05)
markerMapper = vtk.vtkPolyDataMapper()
markerMapper.SetInputConnection(markerSource.GetOutputPort())
markerActor = vtk.vtkActor()
markerActor.SetMapper(markerMapper)
markerActor.GetProperty().SetColor(1, 1, 0)
markerActor.PickableOff()  # so the marker itself is never picked
markerActor.VisibilityOff()

# Text showing the coordinates of the picked point
textMapper = vtk.vtkTextMapper()
tprop = textMapper.GetTextProperty()
tprop.SetFontFamilyToCourier()
tprop.BoldOn()
tprop.SetFontSize(14)
tprop.SetJustificationToCentered()
tprop.SetVerticalJustificationToBottom()
tprop.SetColor(1, 1, 1)
textActor = vtk.vtkActor2D()
textActor.SetMapper(textMapper)
textActor.VisibilityOff()

ren = vtk.vtkRenderer()
ren.AddActor(textActor)
ren.AddActor(markerActor)
ren.AddActor(sphereActor)
ren.AddActor(glyphActor)
ren.SetBackground(0.1, 0.2, 0.4)

renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren)
renWin.SetSize(400, 400)

iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)
iren.SetInteractorStyle(vtk.vtkInteractorStyleTrackballCamera())

def on_end_pick(picker, event):
    if picker.GetPointId() < 0:  # nothing under the cursor
        markerActor.VisibilityOff()
        textActor.VisibilityOff()
        return
    x, y, z = picker.GetPickPosition()        # 3D world coordinates
    px, py, _ = picker.GetSelectionPoint()    # 2D pixel coordinates in the viewport
    print(f"Picked point {picker.GetPointId()}: ({x:.3f}, {y:.3f}, {z:.3f})")
    markerActor.SetPosition(x, y, z)
    markerActor.VisibilityOn()
    textMapper.SetInput(f"({x:.2f}, {y:.2f}, {z:.2f})")
    textActor.SetPosition(px, py + 10)        # just above the click
    textActor.VisibilityOn()


myPicker = vtk.vtkPointPicker()
myPicker.AddObserver(vtk.vtkCommand.EndPickEvent, on_end_pick)
iren.SetPicker(myPicker)


def on_left_click(obj, event):
    # Pick at the mouse position. The camera style still sees the event,
    # so click-and-drag keeps rotating the model.
    x, y = obj.GetEventPosition()
    myPicker.Pick(x, y, 0, ren)
    renWin.Render()


iren.AddObserver("LeftButtonPressEvent", on_left_click)

iren.Initialize()
renWin.Render()
iren.Start()
