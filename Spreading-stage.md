This page records the evaluation of Step 5, the spreading of the molasses after the dam-break wave.
Step 4 stops at 20 s because the layer is then only one or two cells thick on its 0.5 m mesh (README, [Known limitations](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/09a244df8266d2ed2f375fbd9afbd2c6faeaf003/README.md#known-limitations)); Step 5 continues on a longer domain with cells that are ten times thinner near the bottom.

**Status (2026-11-27): interim.**
Only the mesh check on a coarse mesh (`MESH_REFINE=0.5`, central viscosity) has finished.
The three runs on the Step 5 mesh (low, central, high) are still running, and this page will be updated with them.
Whether Step 5 should run longer than 120 s, for example 600 s, will be decided after those runs.

The runs use the inputs of [commit 7fa8048](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/7fa80480e92b645449df701c7fea7a8415c8c53f) on branch `feature/step5-spreading`.
Numbers and figures come from `post/metrics.py` at [commit 8e4e671](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/8e4e6713f0ca8e7d267d3c0a95ec42bc2273ad40), unless a section says otherwise.

## In short

- On the coarse check mesh, the front of the central molasses (55 Pa s) passes 100 m at 7 s and 200 m at 24 s.
- By about 30 s the liquid has become a nearly flat layer about 0.7 m deep and 210 m long, which then creeps: the front is at 224 m at 60 s and at 235 m at 120 s.
- Huppert's (1982) similarity solution for a viscous current of the same area puts the front at 154 m at 60 s and at 176 m at 120 s.
  The simulated front is ahead by about a third, and it grows like t^0.07 instead of t^0.2 between 60 and 120 s.
- This is not a contradiction.
  From about 60 s on, the body of the layer is a viscous film: Re ≈ 0.4–0.8, and the flux is within 15–20 % of lubrication theory.
  The inertial stage has left the current much longer than the similarity solution, and the current approaches that solution only slowly.
- A shifted time origin fitted at 60 s gives an estimate: the simulated front would still be about 9 % ahead of the similarity front at 600 s and about 5 % ahead at 1200 s.
- From about 57 s on, traces of liquid (α < 10⁻³) reach the outlet 400 m away, and 0.028 m² (0.02 %) leaves by 70 s, while the front is at about 220 m.
  This is the numerical film dragged ahead by the air that Step 4 already showed.

## Setup

`scripts/set_step.sh 5` switches the domain, the mesh and the run length ([`scripts/set_step.sh` L177–L187](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7fa80480e92b645449df701c7fea7a8415c8c53f/scripts/set_step.sh#L177-L187), [`case/system/blockMeshDict` L18–L35](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7fa80480e92b645449df701c7fea7a8415c8c53f/case/system/blockMeshDict#L18-L35)).
The liquid properties are those of Step 4, with the same three viscosity variants.

| | Steps 1–4 | Step 5 | Step 5 coarse check (`MESH_REFINE=0.5`) |
|---|---|---|---|
| Domain x [m] | 0–180 | 0–400 | 0–400 |
| Δx [m] | 0.5 | 0.5 | 1 |
| Δy [m], y < 2.5 m | 0.5 | 0.05 (50 cells) | 0.1 (25 cells) |
| Δy [m], 2.5 m < y < 12 m | 0.5 | 0.052 → 0.49, +4.9 % per cell (48 cells) | 0.10 → 0.98, +10 % per cell (24 cells) |
| Δy [m], y > 12 m | 0.5 | 0.5 (16 cells) | 1 (8 cells) |
| Cells | 360 × 40 = 14,400 | 800 × 114 = 91,200 | 400 × 57 = 22,800 |
| endTime, writeInterval [s] | 20, 0.5 | 120, 1 | 120, 1 |

The top of the liquid column (12 m) lies on a cell face, so the initial liquid area is exactly 144 m² on both Step 5 meshes.
`MESH_REFINE` multiplies the cell numbers and keeps the shape of the grading, so the coarse check has every cell twice as wide and twice as tall.

```bash
make run-step5 CASE_DIR=case-step5-central MOLASSES_MU=central
make run-step5 CASE_DIR=case-step5-central-coarse MOLASSES_MU=central MESH_REFINE=0.5
make metrics METRICS_DIRS=case-step5-central-coarse METRICS_ARGS="--arrival 100 200 300 \
    --front-at 30 60 120 --huppert --plot coarse-fronts.svg \
    --profiles coarse-profiles.svg --profile-times 10 30 60 120"
```

The front is defined as in Step 4: the last column whose liquid depth h = Σ α Δy is at least 0.25 m ([`post/metrics.py` L39](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8e4e6713f0ca8e7d267d3c0a95ec42bc2273ad40/post/metrics.py#L39)).
On the graded meshes, Δy is the height of each cell.

## Reference: Huppert's viscous current

A thin current of a viscous liquid on a horizontal no-slip bottom, under a fluid of negligible density, follows the lubrication equation

```math
\frac{\partial h}{\partial t} = \frac{g}{3\nu}\,\frac{\partial}{\partial x}\!\left(h^3\,\frac{\partial h}{\partial x}\right),
\qquad \int_0^{x_N} h\,\mathrm{d}x = A
```

with no flux at the wall x = 0.
Huppert (1982) gives its similarity solution for a fixed area A per unit width.
With ξ = x / (g A³ t / 3ν)^{1/5}, integrating once with the no-flux condition gives φ²φ' = −ξ/5, so

```math
x_N(t) = \eta_N \left(\frac{g A^3 t}{3\nu}\right)^{1/5},
\qquad
h(x,t) = \left(\frac{3\nu A^2}{g\,t}\right)^{1/5}\left(\frac{3}{10}\right)^{1/3}\left(\eta_N^2-\xi^2\right)^{1/3}
```

The area condition fixes the constant:

```math
\eta_N = \left(\frac{(10/3)^{1/3}}{I}\right)^{3/5},
\qquad
I = \int_0^1 (1-s^2)^{1/3}\,\mathrm{d}s = \frac{\sqrt{\pi}\,\Gamma(4/3)}{2\,\Gamma(11/6)} = 0.8413,
\qquad \eta_N = 1.4112
```

The paper itself was not read for this page.
The solution above was derived here, and [`post/analytic.py` L74–L128](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8e4e6713f0ca8e7d267d3c0a95ec42bc2273ad40/post/analytic.py#L74-L128) implements it.
As a check, the implemented profile integrates to 144.000 m² for A = 144 m² at 30, 60 and 120 s.

The solution assumes:

- a low Reynolds number and a long, thin current (h ≪ x_N), so that the velocity profile is a half-parabola and the pressure is hydrostatic;
- no slip at the bottom and no stress at the free surface;
- a constant viscosity and a constant area A.

It forgets the initial shape of the current, so it describes a dam break only once the current is much longer than the initial column.
For the central molasses (ν = 0.0385 m²/s) and A = 144 m², x_N = 134, 154 and 176 m at 30, 60 and 120 s, and the depth at the wall at 120 s is 0.97 m.

## Coarse mesh check (central viscosity)

| | Step 5 central, coarse check |
|---|---|
| Time steps, CPU time (wall time) | 5,043, 281 s (412 s) |
| α bounds (log) | [−4.2·10⁻⁶, 1 + 1.2·10⁻⁵] |
| T bounds (log) [K] | [277.15, 283.15] |
| Front speed 3–8 s [m/s] | 12.6 (Step 4 central: 12.9 on 0.5 m, 12.1 on 0.25 m) |
| Front at x = 100 / 200 / 300 m [s] | 7 / 24 / – |
| Front at t = 30 / 60 / 120 s [m] | 210.5 / 223.5 / 234.5 |
| Huppert x_N at the same times [m] | 133.6 / 153.5 / 176.3 |
| Growth exponent d ln x / d ln t, 60–120 s ([L154](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8e4e6713f0ca8e7d267d3c0a95ec42bc2273ad40/post/metrics.py#L154)) | 0.067 (Huppert: 0.2) |
| Depth at the wall at 120 s [m] | 0.73 (Huppert: 0.97) |
| Liquid area at 0 / 120 s [m²] | 144.000 / 143.972 |
| Max cooling of liquid cells (α > 0.99) [K] | 8.8·10⁻³ (μ +0.09 %) |
| Max first-cell wall shear [Pa] | 4.5·10³ |

![Front position against time for the central molasses on the coarse Step 5 mesh: behind Ritter's front from the start, past 200 m at 24 s, then creeping to 235 m at 120 s, well ahead of Huppert's viscous front](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/step5/coarse-fronts.svg)

*Front position of `case-step5-central-coarse` against Ritter's frictionless front and Huppert's viscous front (dotted, from 5 s).*

![Depth profiles at 10, 30, 60 and 120 s: a nearly flat layer about 0.7 m deep from 30 s on, longer and flatter than Huppert's profile](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/step5/coarse-profiles.svg)

*Depth profiles h(x) of `case-step5-central-coarse` against Huppert's profile of the same area (dotted).
The ripples in the middle of the layer at 120 s are about four cells long (4 m) and up to 5 cm high.*

**The wave stage agrees with Step 4.**
The front speed over 3–8 s (12.6 m/s) lies between those of Step 4 central on its 0.5 m and 0.25 m meshes (12.9 and 12.1 m/s).
The front reaches 100 m at 7 s, against 6.5 and 7.0 s in Step 4.

**After the wave stage the layer is flat and creeps.**
By about 30 s the liquid covers 210 m at a nearly uniform 0.7 m.
The surface slope over the body of the layer is then 0.6·10⁻³, rising to 1.3·10⁻³ at 120 s, so the driving pressure gradient is small, and the front moves only 24 m in the next 90 s.
The depth at the wall falls from 0.76 m at 30 s to 0.73 m at 120 s.

**Huppert's solution is not reached by 120 s.**
The current is ahead of x_N by 57 % at 30 s and by 33 % at 120 s, and its profile is flatter than the similarity profile.
The low growth exponent (0.067) belongs to this approach, not to a different flow regime: the next section shows that the layer is already a viscous film.

**Liquid traces leave through the outlet.**
The liquid area stays within 0.002 m² of 144 m² until 50 s and falls by 0.028 m² between 50 and 70 s.
Liquid reaches the outlet column at about 57 s, but no written time step shows more than α = 5.7·10⁻⁴ there.
That is below the outflow threshold of `post/metrics.py` (α > 10⁻³), so its table counts the loss as a deviation before outflow.
The front is at about 220 m then: the traces belong to the numerical film that the air drags ahead of the front (README, [Reference runs](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/09a244df8266d2ed2f375fbd9afbd2c6faeaf003/README.md#reference-runs)).

## Is the layer a viscous film?

A lubrication flow has a half-parabolic velocity profile, so its depth h and mean velocity ū fix the wall shear τ = 3μū/h and the surface velocity 3ū/2.
The check below compares the simulated columns with this profile.
It uses the columns with h ≥ 0.25 m that are at least 20 m from the wall and from the front, and reports medians over them.
The last row compares the simulated flux q = Σ α u Δy with the lubrication flux g h³ |∂h/∂x| / 3ν, with the slope fitted over ±10 m.

These numbers come from a session script that is not in the repository (`check_step5.py`, kept with the session notes); `post/metrics.py` does not print them.

| t [s] | 10 | 30 | 60 | 120 |
|---|---|---|---|---|
| Median depth h [m] | 1.14 | 0.70 | 0.68 | 0.65 |
| Cells over the depth | 12 | 7.5 | 7 | 7 |
| Re = ū h / ν | 166 | 7.3 | 0.39 | 0.81 |
| First-cell shear μ u₁ / (Δy₁/2) against 3μū/h | 1.31 | 1.02 | 1.20 | 1.19 |
| Surface velocity against 3ū/2 | 0.91 | 0.94 | 0.91 | 0.91 |
| Flux q against lubrication flux | 13.2 | 12.9 | 1.15 | 1.16 |

At 10 and 30 s the flow is still decelerating from the wave stage: it carries about 13 times the flux that its slope could drive viscously.
From 60 s on, the flux, the wall shear and the surface velocity are within about 20 % of a viscous film, with only seven cells over the depth.
The Step 5 mesh has thirteen cells of 0.05 m over a depth of 0.65 m.

## What this suggests for the run length

If the current follows the similarity solution with a shifted time origin t₀,

```math
x_f(t) \approx \eta_N \left(\frac{g A^3 (t + t_0)}{3\nu}\right)^{1/5},
\qquad
\frac{x_f}{x_N} = \left(\frac{t + t_0}{t}\right)^{1/5},
\qquad
\frac{\mathrm{d}\ln x_f}{\mathrm{d}\ln t} = \frac{1}{5}\,\frac{t}{t+t_0}
```

the front at 60 s (223.5 m) gives t₀ ≈ 330 s.
This predicts 230 m at 120 s, against 234.5 m simulated.

| t [s] | 120 | 600 | 1200 |
|---|---|---|---|
| x_f / x_N | 1.30 | 1.09 | 1.05 |
| x_f [m] | 230 | 266 | 293 |
| Local growth exponent | 0.05 | 0.13 | 0.16 |

This is an estimate for the coarse mesh and the central viscosity only, and it assumes the similarity shape, which the profiles at 120 s do not have yet.
It suggests that a 600 s run would show the front approaching Huppert's solution, but not reaching it.
It would stay within the 400 m domain for the central viscosity.
The coarse check took 281 s of CPU time for 120 s; the cost on the Step 5 mesh will be added with those runs.

## Open points

- Runs on the Step 5 mesh (low, central, high): in progress; then the comparison of central with this coarse check.
- Decision on the run length (120 s or longer) after those runs.
- The viscous-film check is not part of `post/metrics.py` yet.
- The outflow threshold of `post/metrics.py` misses the liquid traces that reach the outlet.

## References

- Huppert, H. E. (1982). The propagation of two-dimensional and axisymmetric viscous gravity currents over a rigid horizontal surface. *J. Fluid Mech.*, 121, 43–58. [Publisher page](https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/propagation-of-twodimensional-and-axisymmetric-viscous-gravity-currents-over-a-rigid-horizontal-surface/84F12436224D90DC80344AEFC94427F8) (not read; title, journal and pages from the publisher's listing; the solution on this page was derived independently)
