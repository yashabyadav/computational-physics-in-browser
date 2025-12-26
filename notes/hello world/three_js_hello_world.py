from pyodide.ffi import to_js, create_proxy# type: ignore ; pyodide is apparently a web port of CPython
from pyscript import when, window, document # type: ignore ; gotta look these up later.
from pyscript.js_modules import THREE # type: ignore ; defined in pyscript.json file
from js import Math, performance, Object # type: ignore ; don't know what js is yet, a python library?
import asyncio


"""From three.js hello world example(https://threejs.org/manual/#en/creating-a-scene):


const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera( 75, window.innerWidth / window.innerHeight, 0.1, 1000 );

const renderer = new THREE.WebGLRenderer();
renderer.setSize( window.innerWidth, window.innerHeight );
document.body.appendChild( renderer.domElement );


const geometry = new THREE.BoxGeometry( 1, 1, 1 );
const material = new THREE.MeshBasicMaterial( { color: 0x00ff00 } );
const cube = new THREE.Mesh( geometry, material );
scene.add( cube );

camera.position.z = 5;

function animate() {
  renderer.render( scene, camera );
}
renderer.setAnimationLoop( animate );
"""
# But the above code is using javascript types, and the example from the pyscript docs example on three.js doesn't use types.

scene = THREE.Scene.new()
camera = THREE.PerspectiveCamera.new(75, window.innerWidth / window.innerHeight,0.1,500)

renderer = THREE.WebGLRenderer.new()
renderer.setSize(window.innerWidth, window.innerHeight)
document.body.appendChild(renderer.domElement)

colorVar = THREE.Color.new(0x00ff00)

geometry = THREE.BoxGeometry.new(1,1,1)
material = THREE.MeshBasicMaterial.new({"color": colorVar, "side": THREE.DoubleSide})
cube = THREE.Mesh.new(geometry, material)
scene.add(cube)

camera.position.z = 5

def animate(time):
    cube.rotation.x += 0.01
    cube.rotation.y += 0.01
    renderer.render(scene, camera)
    window.requestAnimationFrame(animate)

window.requestAnimationFrame(animate)