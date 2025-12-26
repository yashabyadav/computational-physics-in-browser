import numpy as np
from pyodide.ffi import to_js,create_proxy #type: ignore
from pyscript import window, document #type: ignore
from pyscript.js_modules import THREE #type: ignore


# Set up scene, camera, and renderer
scene = THREE.Scene.new()
camera = THREE.PerspectiveCamera.new(75, window.innerWidth / window.innerHeight, 0.1, 1000)

renderer = THREE.WebGLRenderer.new()
renderer.setSize(window.innerWidth, window.innerHeight)
document.body.appendChild(renderer.domElement)

# Floor parameters
floor_width = 200
floor_height = 200
floor_geometry = THREE.PlaneGeometry.new(floor_width, floor_height)



floor_material = THREE.MeshBasicMaterial.new(to_js({"color": 0x808080, "side": THREE.DoubleSide}))

floor = THREE.Mesh.new(floor_geometry, floor_material)
floor.rotation.x = np.pi / 2
floor.position.y = -1 # Position the floor below the ball's initial position
scene.add(floor)

#camera.position.z = 50
camera.position.set(0, 30, 50)
camera.lookAt(0, 0, 0)

# Ball parameters
ball_radius = 2
ball_geometry_detail = 3
ball_position_initial = 50


ball_geometry = THREE.SphereGeometry.new(ball_radius, ball_geometry_detail, ball_geometry_detail)
ball_material = THREE.MeshBasicMaterial.new(to_js({"color": 0xff0000}))

ball = THREE.Mesh.new(ball_geometry, ball_material)
ball.position.y = ball_position_initial
scene.add(ball)


N_steps = 200
g = 9.81  # gravitational acceleration

step_counter = 0
delta_t = 0.05  # time step in seconds

def animate(javascript_time): # javascript engine of browsers expects a time argument
    global step_counter
    if step_counter < N_steps:
        t = step_counter * delta_t
        ball.position.y = ball_position_initial - 0.5 * g * t * t
        step_counter += 1
    
    renderer.render(scene, camera)
    window.requestAnimationFrame(animate_proxy)

animate_proxy = create_proxy(animate)
window.requestAnimationFrame(animate_proxy)