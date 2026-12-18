# Textured cube built from six vtkPlaneSource planes, one image per face.
import os
import vtk

IMG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")


def make_face(rotation: tuple[tuple[int, int, int], int], image: str):
    """Return an actor: a unit plane textured with `image`, rotated by
    `rotation` = (axis, angle) and pushed 0.5 out along its own normal."""
    plane = vtk.vtkPlaneSource()  # unit square in XY, centred on origin, normal +Z

    # vtkTransform is pre-multiply: the LAST call is applied to the points
    # FIRST. So: translate the plane out along Z, then rotate it into place.
    transform = vtk.vtkTransform()
    axis, angle = rotation
    if angle:
        transform.RotateWXYZ(angle, *axis)
    transform.Translate(0, 0, 0.5)

    tf = vtk.vtkTransformPolyDataFilter()
    tf.SetTransform(transform)
    tf.SetInputConnection(plane.GetOutputPort())

    reader = vtk.vtkJPEGReader()
    reader.SetFileName(os.path.join(IMG_DIR, image))
    texture = vtk.vtkTexture()
    texture.SetInputConnection(reader.GetOutputPort())

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(tf.GetOutputPort())

    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.SetTexture(texture)
    return actor


X, Y = (1, 0, 0), (0, 1, 0)
faces = [
    ((Y, 0),   "Im1.jpg"),  # +Z (front)
    ((Y, 180), "Im2.jpg"),  # -Z (back)
    ((Y, 90),  "Im3.jpg"),  # +X (right)
    ((Y, -90), "Im4.jpg"),  # -X (left)
    ((X, -90), "Im5.jpg"),  # +Y (top)
    ((X, 90),  "Im6.jpg"),  # -Y (bottom)
]

ren = vtk.vtkRenderer()
for rot, img in faces:
    ren.AddActor(make_face(rot, img))
ren.SetBackground(0, 0, 0)
ren.ResetCamera()
ren.GetActiveCamera().Azimuth(35)
ren.GetActiveCamera().Elevation(25)

renWin = vtk.vtkRenderWindow()
renWin.AddRenderer(ren)
renWin.SetSize(400, 400)

iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow(renWin)
iren.SetInteractorStyle(vtk.vtkInteractorStyleTrackballCamera())
iren.Initialize()
renWin.Render()
iren.Start()
