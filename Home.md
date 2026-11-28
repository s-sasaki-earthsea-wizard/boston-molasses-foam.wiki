Welcome to the boston-molasses-foam wiki!

These pages hold background and design notes that are too long for the README: the meaning of solver settings, the results of investigations, and the reasons behind choices.

## Pages

- [[VOF interface capturing|VOF-interface-capturing]]: VOF, MULES, interface compression (`cAlpha`) and isoAdvector, and why the case uses `cAlpha 0.5`
- [[Molasses properties|Molasses-properties]]: literature values and sources for the Step 4 molasses properties (viscosity and its temperature dependence, density, specific heat, conductivity, surface tension), and candidate values for `scripts/set_step.sh`
- [[Spreading stage|Spreading-stage]]: Step 5, the spreading of the molasses after the wave stage, against Huppert's (1982) viscous current: three 600 s runs, a mesh check, and the air trapped under the current
