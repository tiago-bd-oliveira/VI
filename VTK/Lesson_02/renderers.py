# Two renderers in the same window, each with its own viewport and background.
# The left sphere uses Gouraud shading, the right one uses flat shading.
import vtk

sphereSource = vtk.vtkSphereSource()
sphereSource.SetThetaResolution(12)
sphereSource.SetPhiResolution(12)

# One mapper per actor: VTK builds the shader (flat vs smooth) per mapper,
# so a shared mapper makes both actors render with the same shading.
sphereMapper1 = vtk.vtkPolyDataMapper()
sphereMapper1.SetInputConnection(sphereSource.GetOutputPort())
sphereMapper2 = vtk.vtkPolyDataMapper()
sphereMapper2.SetInputConnection(sphereSource.GetOutputPort())

# One property per actor, otherwise the shading mode would be shared
property1 = vtk.vtkProperty()
property1.SetColor(0.2, 0.63, 0.79)
property1.SetDiffuse(0.7)
property1.SetSpecular(0.4)
property1.SetSpecularPower(20)
property1.SetInterpolationToGouraud()

property2 = vtk.vtkProperty()
property2.DeepCopy(property1)
property2.SetInterpolationToFlat()  # try SetInterpolationToPhong too

sphereActor1 = vtk.vtkActor()
sphereActor1.SetMapper(sphereMapper1)
sphereActor1.SetProperty(property1)

sphereActor2 = vtk.vtkActor()
sphereActor2.SetMapper(sphereMapper2)
sphereActor2.SetProperty(property2)

# Left renderer: left half of the window
ren1 = vtk.vtkRenderer()
ren1.AddActor(sphereActor1)
ren1.SetBackground(0.1, 0.2, 0.4)
ren1.SetViewport(0.0, 0.0, 0.5, 1.0)

# Right renderer: right half of the window
ren2 = vtk.vtkRenderer()
ren2.AddActor(sphereActor2)
ren2.SetBackground(0.2, 0.3, 0.4)
ren2.SetViewport(0.5, 0.0, 1.0, 1.0)

renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren1)
renWin.AddRenderer(ren2)
renWin.SetSize(300, 600)
renWin.SetWindowName('Two renderers')


iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)
iren.Initialize()
iren.Start()
