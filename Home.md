Welcome to the boston-molasses-foam wiki!

These pages hold background and design notes that are too long for the README: the meaning of solver settings, the results of investigations, and the reasons behind choices.

## Pages

- [[Overview in Japanese|Overview-in-Japanese]]（日本語）: an introduction in Japanese for readers new to the project: the flood, what is computed and why in two models, the results so far (the real tank with seven viscosities, its front speed against the 35 mph, the distance at which a runner escapes, and clips of the collapse and of the spread from above included), the numerical pitfalls and what is still open
- [[Prior work on the flood|Prior-work-on-the-flood]]: what has been published on the fluid mechanics of the flood (theory, rheology, experiments, simulations), where the published numbers disagree, what has no paper behind it, what is still open, and the real-tank runs of this project against the 35 mph, the slides of Sharp et al. and Ward's simulation
- [[VOF interface capturing|VOF-interface-capturing]]: VOF, MULES, interface compression (`cAlpha`) and isoAdvector, and why the case uses `cAlpha 0.5`
- [[Molasses properties|Molasses-properties]]: literature values and sources for the Step 4 molasses properties (viscosity and its temperature dependence, density, specific heat, conductivity, surface tension), the values in `scripts/set_step.sh`, and the four thinner viscosity variants (3.7–8.0 Pa s), with a figure of the sources against the seven variants
- [[Spreading stage|Spreading-stage]]: Step 5, the spreading of the molasses after the wave stage, against Huppert's (1982) viscous current: three 600 s runs, a mesh check, and the air trapped under the current; the real tank as a radial wedge and a slice (#15), with the thinner variants, slices at three viscosities and a link to the escape distance of a runner (#16)
- [[Air under the molasses|Air-under-the-molasses]]: why a layer of air stays under the spreading molasses (#6), why neither a finer mesh nor a slip that depends on the liquid fraction removes it, and how much it may move the front; kept as a known limitation (#6, closed on 2026-12-13)
- [[Spreading after ten minutes|Spreading-after-ten-minutes]]: why the Step 5 runs stop at 600 s: the current then follows Huppert's t^{1/5} law with a shifted time origin; the fronts and depths it gives over 12 h, and how little the viscosity (the season, the cooling of the column) moves the front
- [[Cooling column inputs|Cooling-column-inputs]]: inputs of the 1D cooling column (#9) and their sources: the time and the weather of the flood (the clock of 1919 included), the summer comparison day, the terms of the surface energy balance, the surface of the molasses and the ground under it
- [[Why convection coefficients differ|Why-convection-coefficients-differ]]: why the correlations for the convective coefficient of a surface in the wind differ by a factor of three, and which forms the cooling column uses
- [[Cooling column results|Cooling-column-results]]: the 1D column runs of #9 for 15 January 1919 and 15 July: viscosity of layers of 2 cm to 1 m over 12 h, at the bottom and the surface, which inputs matter, and the numerical checks; heat maps of a 10 cm layer as an animation

## Decision records

Architecture decision records (ADRs) keep the options that were weighed and why one was chosen.

- [[ADR-0001: Cooling check with a 1D column|ADR-0001-Cooling-check-with-a-1D-column]]: check the cooling of the molasses over hours with a 1D column model, not with long coarse VOF runs (2026-11-28)
