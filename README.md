# Physics simulations in the browser using `PyScript` and `Three.js`

I took a computational physics course in Spring 2025 where we use [Open Source Physics (OSP) EJS](https://www.compadre.org/osp/webdocs/tools.cfm?t=EJS) as a modelling tool to for physics simulations. I had fun solving problems and writing simulations in that course.

I mostly use Python for my work and hence the language I am stay in touch with on a daily basis and OSP-EJS library is Java, which I don't particularly enjoy writing code in.

I learned about [PyScript](https://pyscript.net/) which is a library that lets you run python in browser. I thought it would be a fun hobby project to do re-do some simulation problems from my compuational physics course using it.

For while, I have been meaning to try [three.js](https://threejs.org/). On their homepage they feature some projects which are essentially 3D games. I am blown away by how well they run in THE BROWSER! So I figured I can use three.js for visualizations and learn it in the process.

This repo is a means for me to keep track of my code but if you find anything useful, feel free to use it!

## To-do

- [ ] Finish the bouncing ball app.
    - So far I have been able to create a floor and falling ball.
    - [ ] Need to implement collision

- [ ] Review the classes of OSP-EJS from class slides and implement a similar reusable code structure for 
    - [ ] Display frame
    - [ ] Numerics (ODE solvers and stuff, maybe look for other repos rather than writing my own?)
    - [ ] Abstract calculation and simulations (maybe I can also find some repo that have provide GUIs for three.js programs)

- [ ] Then re-write the bouncing ball code using the Object oriented code.