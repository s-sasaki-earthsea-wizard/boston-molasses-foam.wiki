Why the VOF runs of Step 5 stop at 600 s: after ten minutes the 2D current only creeps, its front growing as t^{1/5}.
This page shows that the runs follow that law by 600 s, what it gives over the hours that the [[1D cooling column|Cooling-column-results]] covers, and what it leaves out.
The runs and Huppert's (1982) solution are those of [[Spreading stage|Spreading-stage]], where the solution is derived.

**Status (2026-11-29; links to the real tank and to #19 added on 2026-12-15, numbers unchanged).**
No new VOF run was made for this page.
The numbers come from the outputs at 120 and 600 s of the three Step 5 runs (`case-step5-low`, `case-step5-central`, `case-step5-high`, made at [commit ac3e70a](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/ac3e70a0687ee4d6bdbd127635ad7e41b7b22e82) as on [[Spreading stage|Spreading-stage]]), evaluated with `post.analytic` at [commit 44db6d2](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/44db6d28798b0148cf5f8c2baced7a0e80f45b37/post/analytic.py#L93-L146); they are a session calculation, not in the repository.
The viscosity ratios of the column come from [`docs/cooling/summary.json` of commit 7145e20](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7145e205cbc07cff7d7e797cec9b1e2dc4e96d58/docs/cooling/summary.json).
Values computed here are rounded once, from unrounded results; the growth exponents of the runs are quoted from [[Spreading stage|Spreading-stage]].
The page was written on 2026-11-29 with AI assistance.

## In short

- A long, thin viscous current of fixed area on a no-slip bottom spreads as x_N ∝ t^{1/5} and thins as h ∝ t^{−1/5} (Huppert 1982).
  Doubling the time lengthens it by 15 %, ten times the time by 58 %.
- By 600 s the three runs follow Huppert's solution with a shifted time origin.
  Fitted to the front at 120 s only, it gives the depth at the wall at 600 s within 0.4 % and the slow growth of the fronts over 300–600 s (exponents 0.06–0.13, simulated 0.06–0.14).
- Extrapolated with that solution, the nose of the current moves 73–94 m (27–37 %) further between 10 min and 1 h.
  It slows from 50–56 mm/s to 14–20 mm/s, and the depth at the wall falls from 0.49–0.86 m to 0.39–0.63 m.
  Within the model nothing new happens after ten minutes: the current creeps and thins, so the runs stop at 600 s.
- The front taken at 0.25 m depth, which the pages use to compare runs, cannot pass 391 m for this area at any viscosity, and then retreats as the current thins.
  Past about an hour, the nose x_N is the measure.
- The front depends on the viscosity only as ν^{−1/5}.
  The start viscosities of the two seasons differ by ×7.3 and change the front at a given time by ×1.49.
  The cooling of the column over 12 h, put in as a viscosity that changes in time, would shorten the front by about 3–7 % in January for layers of 20–50 cm; this is an estimate.

## Why one fifth

A long, thin current flows as a viscous film driven by the slope of its surface.
Its flux per unit width is q = −(g / 3ν) h³ ∂h/∂x, and for a current of depth h and length x the slope is about h/x.
The front moves at about the mean velocity q/h, and the area fixes the depth, h ≈ A/x:

```math
\frac{\mathrm{d}x}{\mathrm{d}t} \sim \frac{g\,h^3}{3\nu\,x} \sim \frac{g A^3}{3\nu\,x^4}
\quad\Rightarrow\quad
x^5 \sim \frac{g A^3\,t}{3\nu}
```

As the current lengthens, both the depth that carries the flux and the slope that drives it fall, so the front slows as x⁻⁴.
Huppert's similarity solution gives the constant, x_N = 1.411 (g A³ t / 3ν)^{1/5}, and the front speed dx_N/dt = x_N / (5t).

So the front grows by 2^{1/5} = 1.149 for each doubling of the time and by 10^{1/5} = 1.585 for ten times the time.
The viscosity enters the same way: in Huppert's solution the ends of the three viscosity variants, 20 and 200 Pa s, give fronts 1.585 times apart at any time.

## The runs follow the shifted solution

Huppert's solution describes a current that has forgotten how it started, and the runs have not yet: at 120 s the currents are 1.21–1.42 times longer than Huppert's current of the same age, carried ahead by the wave stage.
A shift of the time origin, x(t) = x_{0.25}(t + t₀), takes this up.
As on [[Spreading stage|Spreading-stage]], t₀ is fitted to the front at 120 s, the last column at least 0.25 m deep.

| | Low (20 Pa s) | Central (55 Pa s) | High (200 Pa s) |
|---|---|---|---|
| t₀ fitted at 120 s [s] | 714 | 362 | 202 |
| Front at 600 s: run; shifted; unshifted [m] | 328.8; 324.6; 285.3 | 265.8; 259.3; 237.8 | 200.8; 196.7; 186.0 |
| Depth at the wall at 600 s: run; shifted; unshifted [m] | 0.491; 0.491; 0.575 | 0.638; 0.640; 0.703 | 0.857; 0.859; 0.911 |
| Growth exponent of the front, 300–600 s: run; shifted; unshifted | 0.063; 0.060; 0.178 | 0.107; 0.099; 0.188 | 0.138; 0.132; 0.195 |

The depths of the runs are α-weighted column sums at x = 0.25 m, the first column, as in `post/metrics.py`.
The growth exponents are the slope of ln x against ln t over 300–600 s, fitted as in `post/metrics.py` (`growth_exponent`); those of the runs are from [[Spreading stage|Spreading-stage]].
[[Spreading stage|Spreading-stage]] gives t₀ = 715 and 361 s for the low and central runs; the fit here gives 714 and 362 s, and the predicted fronts agree to 0.1 m.

The shifted solution was fitted to one number per run, the front at 120 s.
It then gives the depth at the wall at 600 s within 0.12–0.33 %, where the unshifted solution is 6–17 % too deep.
It also gives most of the slow growth of the fronts over 300–600 s.
The nose of the shifted solution grows with the local exponent (1/5) t / (t + t₀), which is 0.09–0.15 at 10 min and 0.17–0.19 at 1 h, and approaches 1/5 only once t ≫ t₀.
The fronts of the runs are still 1.3–2.5 % ahead of the shifted prediction at 600 s, so they approach the similarity solution slightly faster than a pure shift of time.

## After ten minutes

The shifted solution, continued past the runs:

| t | Low: nose [m]; depth at the wall [m] | Central | High |
|---|---|---|---|
| 10 min | 348; 0.49 | 267; 0.64 | 199; 0.86 |
| 20 min | 376; 0.46 | 295; 0.58 | 223; 0.77 |
| 30 min | 397; 0.43 | 314; 0.54 | 239; 0.72 |
| 1 h | 442; 0.39 | 355; 0.48 | 272; 0.63 |
| 2 h | 499; 0.34 | 404; 0.42 | 311; 0.55 |
| 4 h | 568; 0.30 | 462; 0.37 | 356; 0.48 |
| 12 h | 703; 0.24 | 573; 0.30 | 442; 0.39 |

The nose is x_N, where Huppert's profile has zero depth.
The front at 0.25 m depth lies 2.5, 8.1 and 23.8 m behind it at 10 min (high, central, low), and further behind as the current thins.
The nose moves at 50–56 mm/s at 10 min, 14–20 mm/s at 1 h and 2–3 mm/s at 12 h.
From 10 min to 1 h it moves 94, 88 and 73 m (low, central, high), i.e. by 27, 33 and 37 %.

Longer VOF runs would show this creep and nothing else, at a cost:

- After 300 s the time step stays at `maxDeltaT` = 0.05 s, and over 300–600 s the runs took 5.1–5.6 s of CPU time per simulated second ([Spreading stage, Cost and run length](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/wiki/Spreading-stage#cost-and-run-length)).
  At that rate a run to 30 min would take about 3.5–3.7 h of CPU time, and to 1 h about 6.3–6.4 h, serial.
- The nose of the low current reaches the end of the 400 m domain at about 32 min, that of the central current at 1.9 h and that of the high current at 7.2 h, so longer runs would also need a longer domain.

**The front at 0.25 m stops at 391 m.**
Huppert's profile of area A is at least h₀ deep up to

```math
x_{h_0} = L\,\sqrt{\eta_N^2-\left(\frac{h_0\,L}{A\,(3/10)^{1/3}}\right)^{3}},
\qquad L = \left(\frac{g A^3 t}{3\nu}\right)^{1/5}
```

which grows with L only until L³ = (2/5) η_N² (A (3/10)^{1/3} / h₀)³, and is then at its largest, √(3/5) η_N L.
For A = 144 m² and h₀ = 0.25 m this is 390.7 m, whatever the viscosity; the depth at the wall is then 0.34 m.
The shifted low front reaches it at 2.1 h and the central one at 6.3 h, and both retreat afterwards while the nose advances; the high front is at 378 m at 12 h.
A front taken at a depth threshold compares runs only while the current is much deeper than the threshold.

## How much the viscosity matters

Because x_N ∝ ν^{−1/5}, the viscosity moves the front much less than it moves the flow.

- **The season.** With the start temperatures of the column (the air at 12:40 + 5 °C: 11.2 °C on 15 January 1919, 31.4 °C on 15 July) and B = 8.5·10³ K, the start viscosity is 7.26 times lower in July, and the front at a given time 1.49 times longer.
  Against the 55 Pa s at 10 °C of the VOF runs, the factor is 1.52.
  The real tank was run at the July value as the wedge variant `jul-andrade` (6.7 Pa s; README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-thinner-molasses)); a radial current depends on ν only as ν^{−1/8}.
- **Cooling over the evening.** If the viscosity changes in time but is the same everywhere, the lubrication equation keeps its form in the time τ = ∫₀ᵗ ν₀/ν(t′) dt′, so x_N = η_N (g A³ τ / 3ν₀)^{1/5}.
  Taking ν/ν₀ as the flow-weighted viscosity ratio of the column (base runs; the viscosity of a uniform layer that carries the same flux in a slow gravity-driven flow) from the collapse to 00:40 gives:

| Layer | 15 January: ratio at 00:40; front at 00:40 | 15 July |
|---|---|---|
| 20 cm | ×1.70; −7 % | ×1.17; −2 % |
| 50 cm | ×1.27; −3 % | ×1.15; −2 % |
| 1 m | ×1.14; −2 % | ×1.09; −1 % |

The front change is (τ/t)^{1/5} − 1 at t = 12 h, with τ from the ratios of `summary.json`, recorded every 10 min.
This is an estimate, not a result of either model.
The 2D current thins from 0.64 m at the wall at 10 min to 0.30 m at 12 h (central) and is thinner towards its front, where the layer cools faster (×2.55 for 10 cm and ×4.20 for 2 cm by 00:40 in January; [[Cooling column results|Cooling-column-results]]).
The column has no flow to stir its cold boundaries into the body, and its ratios are those of the base inputs.

Within these limits, the cooling of the evening changes how far the molasses spreads less than the season or the choice of the viscosity variant does.
What it changes is how stiff the molasses becomes at the bottom and at the surface, which matters for the rescue and the clean-up, the subject of the hypothesis in the APS press release ([[ADR-0001|ADR-0001-Cooling-check-with-a-1D-column]]).

## What the t^{1/5} law leaves out

- **A Newtonian current never stops.**
  What stops a real one, such as a yield stress, surface tension once the layer is millimetres thin (the capillary length of the molasses is about 2 mm, [`scripts/set_step.sh` L117](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/44db6d28798b0148cf5f8c2baced7a0e80f45b37/scripts/set_step.sh#L117)) or cooling, is in neither Huppert's solution nor the runs; whether cold molasses stays Newtonian over these hours is [#19](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/19).
- **The bottom is flat, horizontal and no-slip.**
  The air trapped under the current in the runs acts like a slip layer, estimated at 2–5 % on the front ([Spreading stage, Air under the current](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/wiki/Spreading-stage#air-under-the-current)) and at 5–8 % or less from test runs of the central variant at 60 s ([[Air under the molasses|Air-under-the-molasses]], [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6), closed on 2026-12-13 as a known limitation).
- **The slice is 2D.**
  It keeps the area per unit width.
  A current of fixed volume V that spreads radially grows as r_N = 0.894 (g V³ t / 3ν)^{1/8} and thins as t^{−1/4}, so it slows down sooner; the constant was derived here in the same way as the 2D one.
  The wedges of the real tank ([#15](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/15); README, [The real tank: results](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-results)) spread this way and are 7–8 % ahead of that current at 600 s; this page has not been extended to them.
  The real flood ran into streets, buildings and the harbour.
- **The volume is fixed.**
  Nothing leaves the current, which holds in the runs only while the front is inside the 400 m domain.
- **The VOF runs are isothermal in effect.**
  They lose no heat to the ground or by convection and radiation at the surface, so their viscosity stays at its start value (the liquid cells cool by at most 0.015 K within 600 s).

## References

- Huppert, H. E. (1982). The propagation of two-dimensional and axisymmetric viscous gravity currents over a rigid horizontal surface. *J. Fluid Mech.*, 121, 43–58. [Publisher page](https://cambridge.org/core/journals/journal-of-fluid-mechanics/article/propagation-of-twodimensional-and-axisymmetric-viscous-gravity-currents-over-a-rigid-horizontal-surface/84F12436224D90DC80344AEFC94427F8) (not read; title, journal and pages from the publisher's listing; the 2D and axisymmetric solutions on this page and on [[Spreading stage|Spreading-stage]] were derived independently)
