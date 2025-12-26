from pyodide.ffi import to_js, create_proxy
from pyscript import window, document
from pyscript.js_modules import THREE

scene = THREE.Scene.new()
camera = THREE.PerspectiveCamera.new(75, window.innerWidth / window.innerHeight, 0.1, 1000)

renderer = THREE.WebGLRenderer.new()
renderer.setSize(window.innerWidth, window.innerHeight)
document.body.appendChild(renderer.domElement)

geometry = THREE.BoxGeometry.new(1, 1, 1)
material = THREE.MeshBasicMaterial.new(to_js({"color": 0x00ff00}))
cube = THREE.Mesh.new(geometry, material)
scene.add(cube)

camera.position.z = 5

def animate(time):
    cube.rotation.x += 0.01
    cube.rotation.y += 0.01
    renderer.render(scene, camera)
    window.requestAnimationFrame(animate_proxy)

animate_proxy = create_proxy(animate)
window.requestAnimationFrame(animate_proxy)