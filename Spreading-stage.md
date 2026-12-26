This page records the evaluation of Step 5, the spreading of the molasses after the dam-break wave.
Step 4 stops at 20 s because the layer is then only one or two cells thick on its 0.5 m mesh (README, [Known limitations](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/README.md#known-limitations)); Step 5 continues on a longer domain with cells that are ten times thinner near the bottom.

**Status (2026-11-28; the section [The real tank (#15)](#the-real-tank-15) added on 2026-12-14, its thinner molasses on 2026-12-15, the clip of its collapse on 2026-12-16, its spread from above with two more slices on 2026-12-26).**
The three viscosity variants ran to 600 s on the Step 5 mesh, and the central variant ran to 120 s on a coarser mesh as a mesh check.
The runs are those of `make run-step5` at [commit ac3e70a](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/ac3e70a0687ee4d6bdbd127635ad7e41b7b22e82) on branch `feature/step5-spreading` ([PR #5](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/5)).
Numbers and figures come from `post/metrics.py` at [commit 7ff074b](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/7ff074b7567de22f2f024e62f7a9cef74bb2864f), after the review of PR #5 and the merge of the review fixes of #4, unless a section says otherwise; the case and the solver are the same at both commits.

The first version of this page (coarse mesh only) compared the simulated front with Huppert's nose x_N and read the film check without the air under the current; both are corrected below.
The review of PR #5 found that the film check's "wall shear" was a ratio of shear rates, not of stresses, and that the depth figure cut Huppert's profiles at the top; both are corrected too.

## In short

- The wave stage on the Step 5 mesh agrees with Step 4: the fronts run at 15.0, 12.3 and 9.1 m/s over 3–8 s (low, central, high), against 15.4, 12.9 and 8.7 m/s in Step 4.
- By 30 s the liquid is a nearly flat layer, 1.4–1.6 times longer than Huppert's (1982) viscous current of the same area.
  From about 60 s on, the body of the layer flows at Re < 2, and the current creeps.
- By 600 s the fronts are 8–15 % ahead of Huppert's front taken at the same depth (0.25 m), against 21–42 % at 120 s, and the depths at the wall are 6–15 % below his.
  The currents approach the similarity solution but have not reached it.
- Huppert's front with a shifted time origin, fitted at 120 s, predicts the fronts at 600 s within 2.5 %.
- During the wave stage the liquid traps air at the bottom: under the body of the current, the first cell holds 35–66 % air at 5 s and 26–56 % at 120 s.
  Through the α-weighted viscosity this layer is weak: in the viscous-film check its shear rate is above, and its stress below, that of a viscous film, as for a current that slips at the bottom.
  It is most likely numerical; its effect on the front is estimated at 2–5 % here, and later test runs of the central variant put it at 5–8 % or less ([[Air under the molasses|Air-under-the-molasses]]).
- On a mesh with every cell twice as large, the central front moves by 3–4 % at 30–120 s, and the depth at the wall does not change.
- A 600 s run takes 1.6–2.0 h of CPU time and writes 2.9 GB; after 300 s the time step stays at `maxDeltaT`.

## Setup

`scripts/set_step.sh 5` switches the domain, the mesh and the run length ([`scripts/set_step.sh` L170–L191](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/scripts/set_step.sh#L170-L191), [`case/system/blockMeshDict` L18–L35](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/case/system/blockMeshDict#L18-L35)).
The liquid properties are those of Step 4, with the same three viscosity variants.

| | Steps 1–4 | Step 5 | Step 5 mesh check (`MESH_REFINE=0.5`) |
|---|---|---|---|
| Domain x [m] | 0–180 | 0–400 | 0–400 |
| Δx [m] | 0.5 | 0.5 | 1 |
| Δy [m], y < 2.5 m | 0.5 | 0.05 (50 cells) | 0.1 (25 cells) |
| Δy [m], 2.5 m < y < 12 m | 0.5 | 0.052 → 0.49, +4.9 % per cell (48 cells) | 0.10 → 0.98, +10 % per cell (24 cells) |
| Δy [m], y > 12 m | 0.5 | 0.5 (16 cells) | 1 (8 cells) |
| Cells | 360 × 40 = 14,400 | 800 × 114 = 91,200 | 400 × 57 = 22,800 |
| endTime, writeInterval [s] | 20, 0.5 | 600, 1 | 120, 1 |

The top of the liquid column (12 m) lies on a cell face, so the initial liquid area is exactly 144 m² on both Step 5 meshes.
`MESH_REFINE` multiplies the cell numbers and keeps the shape of the grading, so the mesh check has every cell twice as wide and twice as tall.

```bash
make run-step5 CASE_DIR=case-step5-low     MOLASSES_MU=low
make run-step5 CASE_DIR=case-step5-central MOLASSES_MU=central
make run-step5 CASE_DIR=case-step5-high    MOLASSES_MU=high
make run-step5 CASE_DIR=case-step5-central-coarse MOLASSES_MU=central MESH_REFINE=0.5 END_TIME=120
make readme-step5     # fronts and depth profiles at 30, 120, 300 and 600 s
make metrics METRICS_DIRS="case-step5-low case-step5-central case-step5-high" \
    METRICS_ARGS="--arrival 100 200 300 --front-at 5 10 30 60 120 300 600 --huppert"
make metrics METRICS_DIRS="case-step5-central case-step5-central-coarse" \
    METRICS_ARGS="--front-at 30 60 120 --huppert --profiles mesh-check-profiles.svg --profile-times 10 30 120"
```

The front is defined as in Step 4: the last column whose liquid depth h = Σ α Δy is at least 0.25 m ([`post/metrics.py` L46](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/post/metrics.py#L49)).
On the graded meshes, Δy is the height of each cell.

## Reference: Huppert's viscous current

A thin current of a viscous liquid on a horizontal no-slip bottom, under a fluid of negligible density, follows the lubrication equation

```math
\frac{\partial h}{\partial t} = \frac{g}{3\nu}\,\frac{\partial}{\partial x}\!\left(h^3\,\frac{\partial h}{\partial x}\right),
\qquad \int_0^{x_N} h\,\mathrm{d}x = A
```

with no flux at the wall x = 0.
Huppert (1982) gives its similarity solution for a fixed area A per unit width.
With L(t) = (g A³ t / 3ν)^{1/5} and ξ = x / L, integrating once with the no-flux condition gives φ²φ' = −ξ/5, so

```math
x_N(t) = \eta_N\,L(t),
\qquad
h(x,t) = \frac{A}{L(t)}\left(\frac{3}{10}\right)^{1/3}\left(\eta_N^2-\xi^2\right)^{1/3}
```

The area condition fixes the constant:

```math
\eta_N = \left(\frac{(10/3)^{1/3}}{I}\right)^{3/5},
\qquad
I = \int_0^1 (1-s^2)^{1/3}\,\mathrm{d}s = \frac{\sqrt{\pi}\,\Gamma(4/3)}{2\,\Gamma(11/6)} = 0.8413,
\qquad \eta_N = 1.4112
```

The paper itself was not read for this page.
The solution above was derived here, and [`post/analytic.py` L74–L146](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/post/analytic.py#L74-L146) implements it.
As a check, the implemented profile integrates to 144.00 m² for A = 144 m² at 30, 120 and 600 s.

The solution assumes:

- a low Reynolds number and a long, thin current (h ≪ x_N), so that the velocity profile is a half-parabola and the pressure is hydrostatic;
- no slip at the bottom and no stress at the free surface;
- a constant viscosity and a constant area A.

It forgets the initial shape of the current, so it describes a dam break only once the current is much longer than the initial column.

**Comparing fronts at the same depth.**
x_N is where Huppert's profile has zero depth, while the simulated front is taken where the depth falls below h₀ = 0.25 m.
Huppert's profile is h₀ deep up to

```math
x_{h_0}(t) = L(t)\,\sqrt{\eta_N^2-\left(\frac{h_0\,L(t)}{A\,(3/10)^{1/3}}\right)^{3}}
```

which lies behind x_N, and more so as the current thins: at 600 s by 4.2, 2.3 and 1.0 % for the low, central and high viscosity.
All comparisons on this page use x_{0.25}, called Huppert's front below.

| t [s] | 30 | 120 | 300 | 600 |
|---|---|---|---|---|
| Low (ν = 0.0140 m²/s): x_N / x_{0.25} [m] | 163.6 / 162.5 | 215.9 / 212.5 | 259.3 / 252.2 | 297.9 / 285.3 |
| Central (ν = 0.0385 m²/s): x_N / x_{0.25} [m] | 133.6 / 133.1 | 176.3 / 174.8 | 211.8 / 208.7 | 243.3 / 237.8 |
| High (ν = 0.140 m²/s): x_N / x_{0.25} [m] | 103.2 / 103.1 | 136.2 / 135.7 | 163.6 / 162.5 | 187.9 / 186.0 |

## Runs on the Step 5 mesh

| | Low (20 Pa s) | Central (55 Pa s) | High (200 Pa s) |
|---|---|---|---|
| Time steps, CPU time (wall time) | 25,113, 7,158 s (7,399 s) | 21,772, 6,336 s (6,582 s) | 20,345, 5,845 s (6,075 s) |
| α bounds (log) | [−6.1·10⁻⁶, 1 + 8.4·10⁻⁵] | [−4.4·10⁻⁶, 1 + 6.4·10⁻⁵] | [−4.0·10⁻⁶, 1 + 1.7·10⁻⁴] |
| Front speed 3–8 s [m/s] (Step 4, 0.5 m mesh) | 15.0 (15.4) | 12.3 (12.9) | 9.1 (8.7) |
| Front at x = 100 / 200 / 300 m [s] | 6 / 16 / 105 | 7 / 28 / – | 9 / 587 / – |
| Front at t = 30 / 120 / 300 / 600 s [m] | 266.2 / 301.8 / 314.8 / 328.8 | 202.2 / 228.2 / 246.8 / 265.8 | 144.2 / 164.8 / 182.2 / 200.8 |
| Front / Huppert's front at the same times | 1.64 / 1.42 / 1.25 / 1.15 | 1.52 / 1.31 / 1.18 / 1.12 | 1.40 / 1.21 / 1.12 / 1.08 |
| Growth exponent d ln x / d ln t, 300–600 s; Huppert's front ([L325](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/post/metrics.py#L347)) | 0.063; 0.178 | 0.107; 0.188 | 0.138; 0.195 |
| Depth at the wall at 600 s; Huppert [m] | 0.49; 0.57 | 0.64; 0.70 | 0.86; 0.91 |
| Largest deviation of the liquid area (unclipped α) [m²] | 0.038 | 0.016 | 0.0075 |
| Max cooling of liquid cells (α > 0.99) [K] | 0.015 (μ +0.15 %) | 0.013 (μ +0.14 %) | 0.015 (μ +0.16 %) |
| Max first-cell wall shear [Pa] | 2.8·10³ | 4.5·10³ | 8.8·10³ |

The first 120 s of these runs are identical to those of separate 120 s runs with the same inputs: α, U, T and p_rgh at 30 and 120 s agree byte for byte.

![Front position against time over 600 s for the low, central and high molasses: after the wave stage the fronts creep, ahead of Huppert's viscous fronts at the same depth and approaching them](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/step5/fronts-600s.svg)

*Front position of the Step 5 runs against Ritter's frictionless front and Huppert's viscous front at a depth of 0.25 m (dotted, from 5 s).
The figure is `docs/media/fronts-step5.svg` of commit 7ff074b.*

![Depth profiles at 30, 120, 300 and 600 s: nearly flat layers at first; by 600 s the central and high profiles are close to Huppert's, the low one is still flatter and longer](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/step5/profiles-600s.svg)

*Depth profiles h(x) of the Step 5 runs against Huppert's profiles of the same area (dotted).
The figure is `docs/media/profiles-step5.svg` of commit 7ff074b.*

**The wave stage agrees with Step 4.**
The front speeds over 3–8 s lie within 0.6 m/s of those of Step 4 on its 0.5 m mesh, and the central one (12.3 m/s) lies between those of Step 4 central on its 0.5 m and 0.25 m meshes (12.9 and 12.1 m/s).

**After the wave stage the layer is flat and creeps.**
By 30 s the liquid covers 144–266 m at a nearly uniform depth of 0.55 (low), 0.75 (central) and 1.0–1.1 m (high).
Its surface slope is then small (0.6·10⁻³ at 30 s for the central molasses, measured on the coarse mesh in the first version of this page), and between 30 and 600 s the fronts move only 63, 64 and 57 m.

**The currents approach Huppert's solution.**
The front leads Huppert's front by 40–64 % at 30 s, by 21–42 % at 120 s and by 8–15 % at 600 s, and the profiles round off towards the similarity profile.
Between 300 and 600 s the fronts still grow more slowly than Huppert's front (exponents 0.06–0.14 against 0.18–0.20) while the lead from the wave stage decays.
The high and central profiles are close to Huppert's at 600 s; the low current, with the largest lead, is still flatter and longer, with its depth at the wall 15 % below his.

**A shifted time origin.**
If the current follows the similarity solution with a shifted time origin t₀, its front is x_{0.25}(t + t₀).
Fitting t₀ to the front at 120 s and predicting the later fronts:

| | Low | Central | High |
|---|---|---|---|
| t₀ fitted at 120 s [s] | 715 | 361 | 202 |
| Predicted front at 300 / 600 s [m] | 311.6 / 324.7 | 242.1 / 259.3 | 179.7 / 196.7 |
| Simulated front at 300 / 600 s [m] | 314.8 / 328.8 | 246.8 / 265.8 | 182.2 / 200.8 |

The prediction falls short by 1.2–2.4 % at 600 s, so the currents approach the similarity solution slightly faster than a pure shift of time.
The same fit predicts fronts of about 343, 283 and 219 m at 1200 s, inside the 400 m domain.
These numbers are a session calculation with `post.analytic.huppert_front` (not in the repository).

**Not explained yet.**
The front of the high-viscosity run retreats by 2.5 m around 19 s and steps forward by 2 m within one second at 53 s; behind it the depth profile has a stepped tail (about 180–220 m at 600 s).
The bodies of all three runs carry ripples of a few centimetres.
Neither has been investigated.

## Air under the current

During the wave stage the liquid overruns air at the bottom.
Under the body of the current (columns at least 0.25 m deep and at least 20 m from the wall and from the front), the first cell, 0.05 m tall, holds 35–66 % air at 5 s, and less once the air rises into the layer:

| t [s] | 5 | 10 | 30 | 60 | 120 | 300 | 600 |
|---|---|---|---|---|---|---|---|
| Low: first-cell α; air below the surface [cm] | 0.65; 1.8 | 0.67; 1.8 | 0.62; 2.0 | 0.62; 2.1 | 0.74; 1.6 | 0.95; 1.6 | 0.96; 1.5 |
| Central | 0.52; 2.5 | 0.53; 2.5 | 0.52; 2.5 | 0.53; 2.4 | 0.56; 2.3 | 0.84; 2.2 | 0.89; 1.9 |
| High | 0.34; 3.4 | 0.35; 3.4 | 0.38; 3.2 | 0.40; 3.2 | 0.44; 3.2 | 0.52; 3.0 | 0.63; 2.9 |

Medians over the body columns, from the `bed at` rows of `post/metrics.py` ([`FilmCheck` L78–L133](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/post/metrics.py#L81-L136)).
"Air below the surface" is Σ (1 − α) Δy over the cells below the top liquid cell (α ≥ 0.5), so it counts air anywhere inside the current.
The air in the first cell alone is Δy₁ (1 − α₁): 1.3, 2.2 and 2.8 cm at 120 s (low, central, high), against 1.6, 2.3 and 3.2 cm below the surface.

**It acts as a slip layer.**
The viscosity of a cell is α-weighted, μ = α μ_liquid + (1 − α) μ_air ([`updateViscosity.H` L36](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/solver/interThermalFoam/updateViscosity.H#L36)), so a first cell with α ≈ 0.5 has about half the viscosity of the liquid above it.
In the central run at 120 s and x ≈ 100 m, the first cell has α = 0.60 and moves 1.9 times faster than the half-parabola of the same depth and mean velocity; the next two cells move 1.4 and 1.2 times faster, and the liquid above follows the half-parabola within about 10 % (session script, not in the repository).
A layer of thickness Δy₁ with viscosity α μ is equivalent to a slip length b ≈ Δy₁ (1/α − 1): 1.8, 3.9 and 6.3 cm at 120 s.
A film with slip length b carries 1 + 3b/h times the flux of a no-slip film, here 1.11, 1.17 and 1.20; the film check below measures 0.99, 1.25 and 1.25.
It also shows the weak layer directly: at 120 s the first-cell shear rate is 1.30, 1.50 and 1.81 times that of a viscous film, but the first-cell stress, with the mixture viscosity, only 0.91, 0.79 and 0.80 times.
If the extra flux acted like a viscosity lower by that factor, Huppert's front (∝ ν^{−1/5}) would move 2–5 % further.
This is an estimate, not a measurement.
Test runs with a wetted ground (2026-12-11) put the 0.25 m front of the central run 5–8 % shorter at 60 s, part of it from molasses lost as spray: [[Air under the molasses|Air-under-the-molasses]].

**Later the air rises into the layer.**
At x ≈ 100 m in the low and central runs, the air sits in the first cell at 120 s, its centroid 2.5 cm above the bottom.
At 300 and 600 s it is spread over the depth as α ≈ 0.93–0.99, its centroid 0.24–0.29 m above the bottom (session script, not in the repository).
The bottom is then wetted again in the low and central runs (first-cell α 0.96 and 0.89 at 600 s), but not yet in the high run (0.63).

**It is most likely numerical.**

- Step 4 on square cells shows no such layer while the current is several cells deep: the first-cell α under the body is 1.00 at 5 and 10 s on both the 0.5 m and the 0.25 m mesh (central; `post/metrics.py --front-at 5 10 20` on the Step 4 reference runs).
- The air in the first cell depends on the cell size: 3.4 cm in a 0.1 m first cell and 2.2 cm in a 0.05 m one (central, 120 s; 3.5 and 2.3 cm below the surface; see the mesh check).
- On a no-slip bottom the first cell centre moves slowly, so the bottom row of flat cells (10:1) fills more slowly than the rows above as the front advances, and the liquid overruns the air in that row.
  This was a hypothesis in the first version of this page; it was confirmed on 2026-12-11 ([[Air under the molasses|Air-under-the-molasses]]).

Some air entrainment at a plunging front may be physical.
A 2 cm bubble rises through the central molasses at about 6 mm/s (Stokes), so entrained air could stay for minutes, but as bubbles, not as a continuous layer one cell thick.

## Is the body a viscous film?

A lubrication flow has a half-parabolic velocity profile, so its depth h and mean velocity ū fix the wall shear rate 3ū/h, the wall stress 3μū/h and the surface velocity 3ū/2.
The check compares the body columns with this profile and reports medians over them ([`film_check` L269–L322](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/post/metrics.py#L291-L344)).
The first-cell shear rate is u₁ / (Δy₁/2); the first-cell stress multiplies it by the mixture viscosity of that cell, α μ_liquid(T) + (1 − α) μ_air, as the solver does, and is compared with 3μ₀ū/h.
Both are first-cell estimates at the cell centre.
It also compares the simulated flux q = Σ α u Δy with the lubrication flux −g h³ ∂h/∂x / 3ν, with the slope fitted over ±10 m.

| Central, t [s] | 10 | 30 | 60 | 120 | 300 | 600 |
|---|---|---|---|---|---|---|
| Re = ū h / ν | 160 | 7.1 | 0.24 | 0.74 | 0.62 | 0.42 |
| Flux q against the lubrication flux | 14.0 | 8.3 | 1.22 | 1.25 | 1.18 | 1.05 |
| First-cell shear rate u₁ / (Δy₁/2) against 3ū/h | 1.62 | 1.32 | 1.53 | 1.50 | 1.28 | 1.13 |
| First-cell stress against 3μ₀ū/h | 0.87 | 0.70 | 0.80 | 0.79 | 0.80 | 0.85 |
| Surface velocity against 3ū/2 | 0.92 | 0.97 | 0.93 | 0.93 | 0.93 | 0.96 |
| First-cell α | 0.53 | 0.52 | 0.53 | 0.56 | 0.84 | 0.89 |

| At 120 s / 600 s | Low | Central | High |
|---|---|---|---|
| Re | 0.58 / 0.79 | 0.74 / 0.42 | 0.48 / 0.15 |
| Flux against the lubrication flux | 0.99 / 1.05 | 1.25 / 1.05 | 1.25 / 1.24 |
| First-cell shear rate against 3ū/h | 1.30 / 1.02 | 1.50 / 1.13 | 1.81 / 1.33 |
| First-cell stress against 3μ₀ū/h | 0.91 / 0.94 | 0.79 / 0.85 | 0.80 / 0.81 |
| Surface velocity against 3ū/2 | 0.93 / 0.98 | 0.93 / 0.96 | 0.93 / 0.94 |
| First-cell α | 0.74 / 0.96 | 0.56 / 0.89 | 0.44 / 0.63 |

At 10 and 30 s the flow is still decelerating from the wave stage: it carries up to 14 times the flux that its slope could drive viscously.
From 120 s on, the Reynolds number is below 1 and the flux is within 25 % of a viscous film in all three runs (at 60 s the low run still carries 1.95 times the lubrication flux, at Re = 1.7).
The remaining excess of flux and of first-cell shear rate follows the air at the bottom: both are largest where the first-cell α is lowest, while the first-cell stress stays below 1, as for a current that slips over a weak layer.
As the bottom is wetted again, all three approach 1 (low at 600 s: flux 1.05, shear rate 1.02, stress 0.94).
These ratios do not measure the effect of the layer on the front.

## Mesh check (central viscosity, 120 s)

| | Step 5 mesh | `MESH_REFINE=0.5` |
|---|---|---|
| Time steps, CPU time (wall time) for 120 s | 11,542, 2,511 s (5,316 s) | 5,043, 281 s (412 s) |
| Front speed 3–8 s [m/s] | 12.3 | 12.6 |
| Front at x = 100 / 200 m [s] | 7 / 28 | 7 / 24 |
| Front at t = 30 / 60 / 120 s [m] | 202.2 / 216.8 / 228.2 | 210.5 / 223.5 / 234.5 |
| Depth at the wall at 120 s [m] | 0.73 | 0.73 |
| First-cell α; air below the surface at 120 s [cm] | 0.56; 2.3 | 0.66; 3.5 |
| Air in the first cell at 120 s [cm] | 2.2 | 3.4 |
| Flux, first-cell shear rate and stress against a viscous film at 120 s | 1.25, 1.50, 0.79 | 1.17, 1.18, 0.78 |

The times and the CPU time of the Step 5 mesh are those of a separate 120 s run, identical to the first 120 s of the 600 s run.

![Depth profiles of the central molasses at 10, 30 and 120 s on the Step 5 mesh and on a mesh twice as coarse: the bodies agree, the coarse front runs a few metres ahead](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/step5/mesh-check-profiles.svg)

*Depth profiles of `case-step5-central` (solid) and `case-step5-central-coarse` (dashed) against Huppert's profile (dotted).
Made with the second `make metrics` command under [Setup](#setup) and `post/metrics.py` of commit 7ff074b.*

The coarse front runs 6–8 m (3–4 %) ahead at 30–120 s; the bodies and the depth at the wall agree.
The arrival at 200 m differs by 4 s only because the front is then slow.
The film-check ratios differ more, through the different air layers at the bottom.
This is small against the spread of the viscosity variants (165–302 m at 120 s), so the Step 5 mesh is adequate for the front and the depth; the air layer, which changes with the mesh, is not converged.

## Liquid area

The liquid area, integrated from the α the solver wrote, deviates from 144 m² by at most 0.038, 0.016 and 0.0075 m² (low, central, high), i.e. by at most 0.03 %.
Until the merge of #4, `post/metrics.py` integrated α clipped to [0, 1]; that gave 0.010 m² for the high run, because the clipping removes a net 0.0028 m² of overshoot (α > 1) by 600 s.
No written time has α > 10⁻³ in the outlet column, so `post/metrics.py` reports no outlet wetting time, and the volume check covers all written times.
In the low run, 0.0087 m² is lost by 50 s while the outlet column holds no liquid (α < 10⁻¹⁰⁰), the same with the unclipped and the clipped α (session script, not in the repository).
It presumably comes from the bounding of α in the solver, which was not traced.
From about 60 s on, traces of α ≈ 10⁻⁴ reach the outlet column and leave, about 0.015 m² by 120 s.
They belong to the numerical film that the air drags ahead of the front (README, [Reference runs](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7ff074b7567de22f2f024e62f7a9cef74bb2864f/README.md#reference-runs)).

## Cost and run length

| | Low | Central | High |
|---|---|---|---|
| CPU time to 120 s / 120–300 s / 300–600 s [s] | 4,302 / 1,319 / 1,536 | 3,442 / 1,235 / 1,659 | 2,932 / 1,222 / 1,691 |
| Time steps 120–300 s / 300–600 s | 4,664 / 6,001 | 4,230 / 6,001 | 4,253 / 6,001 |

Until about 300 s the time step is set by the air, not by the liquid.
In the central run at 60 and 120 s, air vortices left from the collapse reach 5.1 and 3.8 m/s near y ≈ 2.4 m, where the cells are 0.05 m tall; the Courant number of the liquid is only 0.03–0.07 (session script, not in the repository).
After 300 s the time step stays at `maxDeltaT` = 0.05 s, so 100 s more cost 2,000 steps and about 0.5·10³ s of CPU time; running to 1200 s would add about an hour per run.

The CPU time of the first 120 s was about a third higher in these runs than in separate 120 s runs of the day before (3,206, 2,511 and 2,230 s), with identical results; the cause was not investigated.
Each run writes 601 compressed time directories, 2.9 GB.

## The real tank (#15)

Steps 4 and 5 start from a block of 12 m × 12 m against a wall; the tank of 1919 was a cylinder 13.716 m in radius with 14.88 m of molasses.
[#15](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/15) ran Step 5 with these dimensions as a 5° wedge about the axis of the tank (radial spreading) and as a 2D slice, on a first cell of 0.05 m (the decision of [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6)).
Commands, table and figures: README, [The real tank: results](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-results).

- **Radial spreading wins far from the tank.** At 600 s the central wedge's front at 0.1 m is at 110 m, 0.32 times as far as in the slice (347 m); on the axis the layer is 0.31 m deep against 0.72 m at the wall of the slice.
- **The front at 0.25 m of a wedge is not a distance reached.** It goes back once the layer thins below 0.25 m behind it (low: from 98 m at 12.5 s, none left from 355.5 s on; central: from 85 m at 17 s), so the distance reached is the front at 0.1 m. That one is also the farthest column of its depth at each written time, not the farthest so far, and it goes back once in the four runs: in the high run from 63.2 m at 5.0 s to 59.7 m at 5.5 s, at 63.2 m again at 7.0 s. In every run its value at 600 s is the farthest it reached.
- **Huppert's axisymmetric current** of the same volume, r_N = 0.894 (g V³ t / 3ν)^(1/8), plays the part of the planar current here: the wedges leave the wave stage 22–33 % ahead of it at 0.1 m (30 s) and are 7–8 % ahead at 600 s, approaching it from above as the planar runs do.
- **Size of the tank.** On the same first cell, the front at 0.25 m of the slice is 1.27–1.29 times that of Step 5 central from 30 to 600 s; Huppert's planar front, x_N ∝ A^(3/5), gives 1.23 for the larger area (204.2 against 144 m²).
- **Air at the bottom.** As on the Step 5 mesh: first-cell α 0.49–0.78 under the body at 30 s; the low wedge is wetted by 120 s, the high one not by 600 s (α 0.56).

The mesh check of the wedge (central, Δx halved, 60 s) moves the front at 0.25 m by −2.6 to +1.7 % and the front at 0.1 m by −3.9 to −1.1 % between 3 and 60 s.
On a first cell of 2 mm the wedge rides on a film of air and a thin sheet reaches the outlet at 124.5 s, as in the 2D runs ([[Air under the molasses|Air-under-the-molasses]]).

The wedge is a tank that opens on all sides at once, without buildings or streets.

**Thinner molasses ([PR #21](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/21)).**
The wedge also ran for 600 s with the four [thinner variants](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/wiki/Molasses-properties#thinner-variants), 3.7–8.0 Pa s (README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-thinner-molasses)).

- **Farther early.** At 30 s their front at 0.1 m is at 126–139 m, against 108 m for the low wedge.
- **The fronts stop measuring the reach.** The layer thins below the thresholds: no column is 0.25 m deep after 9.5–10.5 s, and the axis is 0.13–0.17 m deep at 600 s. The front at 0.1 m then goes back (at 3.7 Pa s from 140.5 m at 20.5 s to 117.1 m at 600 s) while the edge of the layer moves on, so neither front gives the distance reached late in these runs.
- **Volume.** A dilute layer (α of the order of 10⁻³) runs ahead along the bottom and leaves through the outlet at 200 m; 0.99 % of the volume is gone by 600 s at 3.7 Pa s, and the outflow summed from the written liquid fluxes matches the loss.
- **Mesh.** With Δx halved for 60 s at 3.7 Pa s, the front at 0.25 m moves by −0.9 to +2.9 % (3–9.5 s) and the front at 0.1 m by −1.5 to +2.8 % (3–60 s).

![Front position at a depth of 0.1 m over 600 s for seven viscosities: the four thin runs reach 126–139 m by 30 s and then stay or go back, the low, central and high runs advance to 95–123 m](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/tank/fronts-tank-thin.svg)

![Depth profiles at 30, 120, 300 and 600 s: the thin runs are 0.13–0.17 m deep on the axis at 600 s and thin out to a long edge beyond 150 m](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/tank/profiles-tank-thin.svg)

*Fronts at 0.1 m and depth profiles of the seven wedges, from 3.7 Pa s (lightest) to 200 Pa s (darkest); x is the radius. Read the two together: the front at 0.1 m is not the edge of the layer, which keeps moving out after the front goes back. Copies of `docs/media/{fronts,profiles}-tank-thin.svg` at [8ca0404](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/tree/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/docs/media).*

The distance from the tank at which a runner just escapes these fronts is in the README, [The real tank: escape distance (#16)](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-escape-distance-16).

The first 10 s of the `central` and `jan-sharp-exp2` wedges are a clip in the README, [The real tank: the collapse (#13)](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/fbc221b65e87c040bf3e08f1a5572143ffc721d9/README.md#the-real-tank-the-collapse-13) ([PR #24](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/24)): side view at true scale, the liquid coloured by speed, with the speed of the front at 0.1 m against the 35 mph.
It is drawn from reruns of 0–30 s written every 0.02 s; at the times both write over 0–10 s, their fronts at 0.1 m are within one cell (3.7 Pa s) and two cells (55 Pa s) of the 600 s runs, with the same peak speeds.

**The spread from above, and slices at two more viscosities ([PR #26](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/26)).**
For a second clip the slice also ran for 600 s at 3.7 Pa s (`jan-sharp-exp2`) and 200 Pa s (`high`), on the same mesh as the central slice.
The clip shows the wedges as discs and the slices as strips at 3.7, 55 and 200 Pa s over 0–600 s, coloured by depth (README, [The real tank: the spread from above (#13)](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/d008eb24d42a2beb9583d30ab14b52ac9ba19a49/README.md#the-real-tank-the-spread-from-above-13)).
Its labels are Japanese, as it is made for the slides of the talk; it is shown in [[Overview in Japanese|Overview-in-Japanese]].
The runs compute the sections only: the discs and strips repeat h(r, t) around the axis and h(x, t) across.

| Farthest front at 0.1 m so far, by 30 / 600 s [m] | 3.7 Pa s | 55 Pa s | 200 Pa s |
|---|---|---|---|
| Wedge | 140 / 140 | 91 / 110 | 74 / 95 |
| Slice | > 400 / > 400 | 258 / 347 | 190 / 264 |

The values at 600 s are those of the README; those at 30 s come from the same runs with the same definition (session script, not in the repository).

- **The slice goes farther than the wedge at all three viscosities**, and it keeps going: from 30 to 600 s its front gains 89 m at 55 Pa s and 75 m at 200 Pa s, against 19 and 21 m for the wedge.
- **The slice at 3.7 Pa s outgrows its domain.** Its front reaches the end at 400 m at about 24 s, and 46 % of the liquid has left by 600 s, so from then on the layer is shallower than in a longer domain, and the run gives no distance reached. The other five runs of the clip lose at most 1 %.

## Open points

- The air at the bottom: its cause is known, and a wall condition tried against it is not a fix ([[Air under the molasses|Air-under-the-molasses]]). Not tried: a thin pre-wetting film, isoAdvector, flatter or squarer bottom cells.
  [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6) was closed on 2026-12-13 as a known limitation: the runs keep the no-slip ground and a first cell of 0.05 m.
- The jump of the high-viscosity front at 53 s, its stepped tail and the ripples in the bodies.
- The outlet-column threshold of `post/metrics.py` (α > 10⁻³, `outlet_wetting_time`) misses the traces that reach the outlet, and `post/metrics.py` does not measure the flux through the outlet; for the thin wedges it was summed from the written liquid fluxes in a session calculation (README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-thinner-molasses)).
- Cooling-driven thickening is not computed in the VOF runs: the liquid cells cool by at most 0.015 K within 600 s, and since 2026-12-13 the VOF runs leave out the heat exchange with the ground ([#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7), closed).
  The cooling over hours is the 1D column's ([[Cooling column results|Cooling-column-results]]); whether cold molasses stays Newtonian is [#19](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/19).
- Step 5 is a 2D slice; the wedge of [The real tank (#15)](#the-real-tank-15) spreads radially, but opens on all sides at once, without buildings or streets.

## References

- Huppert, H. E. (1982). The propagation of two-dimensional and axisymmetric viscous gravity currents over a rigid horizontal surface. *J. Fluid Mech.*, 121, 43–58. [Publisher page](https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/propagation-of-twodimensional-and-axisymmetric-viscous-gravity-currents-over-a-rigid-horizontal-surface/84F12436224D90DC80344AEFC94427F8) (not read; title, journal and pages from the publisher's listing; the solution on this page was derived independently)
