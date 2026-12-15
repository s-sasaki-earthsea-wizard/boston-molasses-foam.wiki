- **Status:** Accepted
- **Date:** 2026-11-28
- **Decided by:** Syota Sasaki; drafted with AI assistance
- **Updated:** 2026-12-15, see [Update of 2026-12-15](#update-of-2026-12-15); the sections above are the record of 2026-11-28
- **Issues:** [#9](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/9) (the column model), [#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7) (tasks before computing the cooling), [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6) (air trapped under the current)

## Decision

The cooling of the molasses over hours is checked with a separate 1D vertical column model, not with long VOF runs on a coarse mesh.
The column also serves as the reference for verifying the heat exchange of the VOF solver.

## Context

The project is interested in flows whose viscosity changes with temperature; the dam break is the example.
A talk planned for late December 2026 or early January 2027 covers the dam break, and its comparison of winter and summer needs the cooling under the air of each season.

The APS press release on Sharp, Kennedy & Rubinstein (2016) says:

> Once the tank split and the molasses spilled over the waterfront, though, it would have cooled more rapidly, especially in the dropping temperatures after the sunset. The viscosity of the molasses would have then increase dramatically with this cooling, complicating attempts to rescue victims and to begin recovery and clean-up.

It is a hypothesis about the hours of rescue and clean-up, not about the wave or the spread.
Checking it means asking how much the molasses thickens, at which depth and after how many hours, not how far the front runs.

What the VOF case does now:

- In the Step 5 runs (600 s, first cell 0.05 m) the liquid cells cool by at most 0.015 K and the viscosity changes by at most 0.16 % ([#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7)).
- The free surface loses no heat by convection or radiation; the bottom is adiabatic (README, [Known limitations](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/0d10f0a7dd9f6e358a2f782ad5eee2e2d59e5a0a/README.md#known-limitations)).
- The first cell under the body of the current holds 26–56 % air at 120 s ([#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6)), right where the ground would cool the liquid.
- The conductivity is the phase-fraction average and is interpolated linearly to the faces ([`TEqn.H` L26](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/0d10f0a7dd9f6e358a2f782ad5eee2e2d59e5a0a/solver/interThermalFoam/TEqn.H#L26), [`fvSchemes` L39](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/0d10f0a7dd9f6e358a2f782ad5eee2e2d59e5a0a/case/system/fvSchemes#L39)).
  On a face between a molasses cell and an air cell this gives 0.167 W/m/K, while two resistances in series give 0.045 W/m/K.
  The 1D conduction check of #7 has not been run yet.
- The Step 5 central run costs about 5 h of CPU time per simulated hour after 300 s, serial.

Scale estimates (not results of any model):

- Thermal diffusivity of the molasses a = k / (ρ Cp) = 1.06·10⁻⁷ m²/s; conduction time across a layer H²/a = 1.1 h for 2 cm, 6.6 h for 5 cm, 26 h for 10 cm and 27 days for 0.5 m.
- Effusivity √(k ρ Cp): 953 J m⁻² K⁻¹ s⁻¹ᐟ² for the molasses, 5.6 for the air, a ratio of about 170.
  Conduction into still air hardly cools the surface; the surface loses heat by convection and radiation.
- A ground at 0 °C with an assumed effusivity of 1,200–2,500 J m⁻² K⁻¹ s⁻¹ᐟ² (asphalt to stone) brings the molasses at the contact to 2.8–4.4 °C at once, i.e. about twice the viscosity, at the bottom, where the shear is largest.

So the cooling acts in layers of millimetres to centimetres at the surface and the ground, over hours.

## Options considered

### 1. Long VOF runs on a coarse mesh with large time steps

- For: reuses the solver and keeps the 2D flow.
- Against: cells of 0.1–0.5 m smear the layers in which the cooling happens; the surface heat loss and the ground are not modelled; the air under the current sits on the ground.
  The result would mostly show the numerics of the solver, and a check with the same solver is not independent.

### 2. Resolved VOF

A mesh graded to about 1 mm at the ground, a heat-transfer coefficient in the interface cells, and hours of simulated time in parallel.

- For: flow and cooling in one model.
- Against: the free surface moves through the mesh, so a millimetre surface layer is not resolved without adaptive refinement; the surface flux model and its verification come first; at least several hours of CPU per simulated hour.
  Not feasible before the talk.

### 3. 1D vertical column (chosen)

A molasses layer at rest on a conducting ground, resolved to about 1 mm at both boundaries, with convection, long-wave and short-wave radiation at the surface.

- For: resolves both boundary layers for seconds of CPU per case, so the inputs not known for 1919 (wind, cloud, ground, layer thickness) can be swept as ranges.
  Separate code and discretisation; analytic solutions exist for its tests.
  It doubles as the reference for the VOF heat-exchange check (stationary flat layer, same boundary conditions).
- Against: no flow, so no advection, no thinning of the layer and no cold surface liquid rolled under at the front.
  The properties (B, k, ρ, Cp) are the same as in the VOF, so the check is independent in its numerics, not in its inputs.

### 4. Depth-averaged spreading model with cooling

A lubrication model of the current whose fluidity follows the temperature in each column.

- For: would show whether cooling slows the spread over hours.
- Against: more work, and it needs the vertical temperature structure that option 3 provides.
  It can follow option 3.

## Consequences

- The column model is built under [#9](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/9) and becomes the reference of the VOF heat-exchange check of [#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7).
- The talk compares winter and summer in two parts: the first minutes through the initial viscosity (VOF runs with the liquid and the air at the scenario temperature) and the following hours through the cooling (column).
- The results answer how viscous the molasses becomes, where and when, for a range of layer thicknesses and weather; they do not give the flooded area.
- The sweep over the layer thickness stands in for the thinning that the column leaves out.
- If the column shows little thickening within the hours of the rescue for plausible thicknesses, that is the result; the check is not meant to confirm the claim.
- The ground cooling of the talk comes from the column, so [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6) stays a documented limitation until after the talk.
- A surface heat flux in the VOF solver (option 2) waits until after the talk.

## Update of 2026-12-15

- The talk was moved to 2027-01-23.
- The heat exchange in the VOF runs, at the ground and at the free surface, was dropped on 2026-12-13 ([#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7#issuecomment-7674432569), closed); the cooling comes from the column only.
- The column served as the reference of the rest layer on granite ([PR #14](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/14)): on the same cells the VOF solver agrees with it to 7·10⁻⁶ K from 60 s on (README, [Heat exchange with the ground: a layer at rest](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#heat-exchange-with-the-ground-a-layer-at-rest)).
  The conduction check across the free surface (Context, the conductivity of a face between molasses and air) was not run.
- [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6) was closed on 2026-12-13 as a known limitation ([[Air under the molasses|Air-under-the-molasses]]).
- The first minutes of July are the wedge variants `jul-andrade` (6.7 Pa s) and `jul-bs78` (8.0 Pa s), which change only μ₀ and keep the January temperatures ([PR #21](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/21)); no VOF run at the July temperatures was made.
- The slides of Sharp et al. were read on 2026-12-11 ([[Prior work on the flood|Prior-work-on-the-flood]]).

## References

- American Physical Society (2016). *Molasses Creates a Stick Situation: Physics Meets History in Study of the Boston Molasses Flood of 1919.* Press release, 21 November 2016 (read in full).
- Sharp, N., Kennedy, J., & Rubinstein, S. (2016). *In a sea of sticky molasses: The physics of the Boston Molasses Flood.* 69th Annual Meeting of the APS Division of Fluid Dynamics, Portland, OR, abstract L27.00008. <https://meetings-archive.aps.org/dfd/2016/l27/8> (cited through the press release; see [[Molasses properties|Molasses-properties]])
