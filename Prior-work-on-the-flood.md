This page surveys what has been published about the fluid mechanics of the Boston Molasses Flood of 15 January 1919: theory, experiments, rheology and numerical simulation.
It also covers the structural analysis of the tank where that sets the initial condition of the flow.

The survey was done on 2026-12-11.
On 2026-12-15 the real-tank runs of this project were set beside it; see [The runs of this project against the prior work](#the-runs-of-this-project-against-the-prior-work).
Each reference at the end says whether it was read in full, read in part, or only cited through another source.
"Not found" on this page means that the searches described under [How the survey was done](#how-the-survey-was-done) did not find it, not that it does not exist.

## In short

- **No peer-reviewed paper on the flow of the flood was found.** The central work is a 13-minute conference talk: Sharp, Kennedy & Rubinstein (2016). Most later articles on the physics draw on it, so they do not confirm it independently.
- **The slides of that talk are public and hold most of the numbers that the abstract and the press leave out**: the front-speed estimates (15.5 and 17 m/s), the measured viscosity against temperature, the power-law index (n ≈ 0.93) and the transition from inertia to viscosity (35–60 s).
- **One numerical simulation of the flood with visible results was found**: a self-published video by Steven N. Ward (UC Santa Cruz, 2017), with the topography and the buildings of 1919. It names neither its method nor its viscosity. No VOF, SPH or CFD study of the flood was found.
- **The 35 mph (15.6 m/s) is a historical estimate, not a computed or measured speed.** Sharp et al. show that a gravity current can reach it without an explosion. In the real-tank runs of this project the front spreading in every direction reaches it only at 20 Pa s and below, for 0.5–1.5 s in the first 3.5 s ([below](#the-runs-of-this-project-against-the-prior-work)).
- **The published numbers disagree.** The wave height ranges from 8 ft to 27 m, and two widely copied figures (11 mph and 27 m) are errors.
- **Our first three viscosities were higher than theirs; four thinner ones now cover their range.** Sharp et al. measured about 4 Pa s at 10 °C and used 6–30 Pa s at collapse. Our variants were 20, 55 and 200 Pa s, and since [PR #21](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/21) (2026-12-15) also 3.7, 6, 6.7 and 8.0 Pa s. See [What this means for this project](#what-this-means-for-this-project).

## Overview

| Work | Kind | Peer-reviewed | Method | Flow results |
|---|---|---|---|---|
| Sharp, Kennedy & Rubinstein (2016) | Conference talk, slides | No | Gravity-current theory, rheometry, spreading experiments | Front speed, transition time, radius against time, viscosity |
| Ward (2017) | Self-published video | No | Numerical simulation, method not named | Flooded area, speed and depth against time |
| Mayville (2015) | Talk abstract | No | Finite elements; says the flow was simulated too | None given |
| Mayville (2014) | Trade article | No | Finite elements and hand calculation of the tank | None (structure only) |
| Harvard students (by 2016) | Course project | No | Scale model with corn syrup | None given |
| Fishwick (2018) | Industry bulletin | Not stated | Review of Sharp et al. | None of its own |
| Rossow (2015) | Engineering course | No | Review | None of its own |
| Jabr (2013) | Magazine article | No | Explanation | None of its own |

## Sharp, Kennedy & Rubinstein (2016)

The talk was given at the APS Division of Fluid Dynamics meeting on 21 November 2016 (abstract L27.00008).
Sharp's CV links the slides and lists no paper on the flood.
Everything in this section is from the slides unless another source is named.
Values marked "read off" were measured by us on the plots.

### Front speed

The slides compare the historical 15.6 m/s with two estimates for an axisymmetric gravity current:

| Estimate | Formula on the slide | Result |
|---|---|---|
| von Kármán (1940) | $c = \sqrt{2 g' h}$ | ≈ 17.0 m/s |
| Huppert & Simpson (1980) | $c = \tfrac{1}{2}\,\pi^{-1/6}\,(g'^3 Q H^2)^{1/6} R^{-1/3}$ | ≈ 15.5 m/s |

Here g' is the reduced gravity, h the depth of the molasses, Q its volume, R its radius and H the height of the air layer.

Our remarks:

- Both are the speed at the start, when the current is as deep as the tank. With h = 15 m the first formula gives 17.2 m/s. They say nothing about how long that speed lasts.
- The value of H is not on the slide. With Q = 8,782 m³ and the radius of the tank, 15.5 m/s needs H ≈ 250 m.
- They show that 15.6 m/s is possible without an explosion. They do not show that the wave moved at that speed.

### From inertia to viscosity

The slides split the flood into an inertial phase (Huppert & Simpson 1980) and a viscous phase (Huppert 1982), with the change at

```math
t_\mathrm{trans} \sim \left(\frac{Q}{g'\nu}\right)^{1/3}
```

| Viscosity at collapse (their estimate) | Transition time |
|---|---|
| Low, 6 Pa s | 60 s |
| High, 30 Pa s | 35 s |

We recomputed both times with the formula as written (prefactor 1): 59–61 s and 35–36 s for densities of 1400–1500 kg/m³.
The slides give no Reynolds number.

Radius of the current (read off):

| Time | Model | Radius | Mean depth, as plotted |
|---|---|---|---|
| 35 s | Inertial (backup slide) | 118 m | — |
| ~35 s (start of the curve) | Viscous | 77 m | 0.52 m |
| 1 h | Viscous | 141 m | about 0.16 m |
| 2.8 h | Viscous | 160 m | about 0.12 m |

The slide does not say which viscosity the viscous curve uses.
It is consistent with 30 Pa s: with ρ = 1430 kg/m³, Huppert's formula then gives 79, 141 and 160 m at 35 s, 1 h and 2.8 h.

The depths on the slide are about 1.1 times the volume divided by the area of the circle, which is 0.47, 0.14 and 0.11 m.
A likely reason is an average along the radius instead of over the area, which for Huppert's profile is 1.12 times as large.

The two models do not meet: at 35 s, the inertial one is about 40 m ahead of the viscous one.
The slides do not comment on this.
Both assume a full circle on a flat bottom, without buildings, hill or harbour.

Fishwick (2018) reports three regimes (slumping, inertial, viscous) from the same study; the slides show two.

### Rheology

Kennedy measured blackstrap molasses with a cone-and-plate rheometer (TA Instruments DHR, 40 mm, 1°) from −15 to 20 °C at 0.1–500 s⁻¹.
The slides call it primarily viscous, humidity-dependent and shear-thinning with n ≈ 0.93.

Viscosity at 1.5 s⁻¹, Pa s (read off; the three runs cover different temperatures):

| Run | −15 °C | −12.5 °C | −10 °C | −7.5 °C | −5 °C | −2.5 °C | 0 °C | 5 °C | 10 °C |
|---|---|---|---|---|---|---|---|---|---|
| Exp 1 | | | 55 | | | | 10 | | |
| Exp 2 | | | | | 39 | | 15 | 6.9 | 3.7 |
| Exp 3 | 139 | 65 | 40 | 22 | 17 | 4.6 | 4.6 | | |

- At 0 °C the three runs differ by a factor of 3, as large as the effect of 10 °C.
- In Exp 3 the values at −2.5 and 0 °C are equal; the slides do not explain this.
- The abstract says "a viscosity roughly 4000 times greater" than water, about 4 Pa s. This matches Exp 2 at 10 °C.
- The solids content of the sample is not given.

### Spreading experiments

Three drops of molasses (106, 112 and 330 ml) at 4 °C were filmed from below.
The radius grew as t^0.108, t^0.075 and t^0.130, against t^0.125 in Huppert (1982).
The press describes corn syrup in a walk-in refrigerator instead; that is the students' scale model, not these experiments.

## Numerical simulations

| Simulation | What is public | What is missing |
|---|---|---|
| Ward (2017) | Video and clips with time, area, speed and depth | Method, viscosity, resolution, sensitivity; no paper in his publication list |
| Mayville (2015) | One sentence: finite elements were used to "simulate the tank collapse and flow of molasses against adjacent structures" | Everything else |
| Sharp (2016) | A wish: the mixing of warm and cold molasses in the tank is "a problem I'd like to simulate using computational fluid dynamics" | Not done by November 2016 |

### Ward (2017)

The video starts from a tank 15 m high and 27 m across with 8,600 m³ of molasses, on the topography of 1919 with about a dozen sheds and buildings.
It is the only work found that includes the buildings, Copps Hill and the loss into the harbour.

Values shown in the map clip on Ward's site (read off):

| Time | Mean speed | Mean depth | Area flooded |
|---|---|---|---|
| 3 s | 3.57 m/s | 5.42 m | 0.002 km² |
| 6 s | 2.95 m/s | 2.03 m | 0.004 km² |
| 11 s | 1.26 m/s | 1.12 m | 0.008 km² |
| 26 s | 0.66 m/s | 0.77 m | 0.011 km² |
| 52 s | 0.49 m/s | 0.57 m | 0.015 km² |
| 5 min 12 s | 0.17 m/s | 0.24 m | 0.020 km² |
| 10 min 12 s | 0.08 m/s | 0.28 m | 0.020 km² |

- The area of the table is the one the clip labels "Area Flooded". The clip shows a second, smaller area at the last two times, 0.013 and 0.006 km², and the mean depth goes with that one: their products, 3,120 and 1,680 m³, match the displayed volumes of 3,112 and 1,661 m³ to the rounding. This was read off by the [review of PR #23](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/23#discussion_r4929708901), not by us again.
- "Mean" for the speed and the depth is our reading.
- In the plotted cross-section the front covers about 16 m between 3 and 6 s, or 5–6 m/s. The colour scale of the map ends at 4 m/s, so the fastest speed elsewhere cannot be read.
- The flooded area stops growing after about 4 minutes. A circle of 0.020 km² has a radius of 80 m.
- The video states that "a time-dependent viscosity is not needed to explain the flood itself", and that cooling mattered for the rescue.

## Structure of the tank

Mayville (2014) blames the structure: steel too thin, high stress at a rivet hole above the manhole, and steel that was probably brittle at about 4 °C.
For the flow this means a tank that tore open from near the manhole.
How fast and how far it opened, which sets the first seconds of the flow, was not found in any source.

The initial condition for the flow: a tank 50 ft (15 m) high, 90 ft (27 m) across, holding 2.3 million US gallons at failure, or a depth of about 14.7 m.

## Where the numbers disagree

| Quantity | Values | Assessment |
|---|---|---|
| Front speed | 35 mph; 15.6 m/s; "more than 15 m/s"; 56 km/h | Same historical estimate, used both as a lower and an upper bound |
| Front speed, converted | "15 meters per second, about 11 miles per hour" (press release) | Error: 15 m/s is 34 mph |
| Wave height | 8–15 ft (Rossow); up to 15 ft (Popular Science); 25 ft = 7.6 m (abstract); about 10 m (Fishwick) | Not resolved |
| Wave height | 27 m (APS News 2017) | Error: higher than the tank; 27 m is the tank's diameter |
| Viscosity, 10 °C colder | × 3 from 10 to 0 °C (press release); "more than 10 times" (Popular Science 2026) | Probably different temperatures: the slides show × 3.9 from 10 to 0 °C and × 14 from −2.5 to −12.5 °C |
| Viscosity | 4000 × water (abstract); 5,000–10,000 × water (Jabr); 6–30 Pa s (slides) | Temperatures not given in the first two |
| Air temperature | about 5 °C (Live Science); about −16 °C (Fishwick) | Fishwick's value is wrong for the day, see [[Molasses properties\|Molasses-properties]] |
| Molasses above air | 5 °C (press release); "four or five degrees", no unit (Gizmodo) | An estimate in both, not a measurement |
| Volume | 2.0 million gal (catalogue entry of the auditor's report); 7.5 million l (Jabr); 8,600 m³ (Ward); 8,782 m³ (slides) | 8,600–8,800 m³ is the best supported |
| Extent | Wreckage within 200–250 ft (Boston Evening Globe, 15 January 1919, on the slides); a pool 4 ft deep out to 300 ft (Rossow) | The pool cannot be a full circle: that would hold 32,000 m³, almost four times the tank |

## Claims without a paper behind them

| Claim | Best source |
|---|---|
| A gravity current reaches 35 mph without an explosion | Slides 2016: formulas and results, inputs incomplete |
| 10 → 0 °C triples the viscosity | Press release 2016; the plot on the slides gives about × 4 |
| Shear thinning hardly matters | Slides 2016: n ≈ 0.93, a factor of 1.4 over 100 × in shear rate |
| The molasses was about 5 °C warmer than the air | Press release 2016: "likely" |
| Cooling after the collapse hindered the rescue | Press release 2016: no cooling rate. This project's 1D column tests it ([[Cooling column results\|Cooling-column-results]]) |
| In warmer weather the flood would have spread "farther, but also thinner" | Rubinstein in the New York Times, quoted by the Christian Science Monitor |
| The model agrees "reasonably well" with the accounts | APS News 2017: no error given |
| The flow against the buildings was simulated | Mayville 2015, abstract only |

## Theory the studies rely on

- **Huppert (1982)**, peer-reviewed: the viscous gravity current. For a fixed volume it holds only long after inertia and viscosity balance, so not for the collapse.
- **Huppert & Simpson (1980)**, peer-reviewed, and **von Kármán (1940)**, a lecture printed in a journal: the front of an inertial gravity current.
- **Bougouin & Lacaze (2022)**, peer-reviewed, simulations and experiments: between the inertial and the viscous slumping of a dam-break column there is a transient regime, for Re ≳ 10, in which the front overshoots and then slows down strongly. None of the studies of the flood uses it, and it addresses the gap at 35 s above.

## The runs of this project against the prior work

Added on 2026-12-15 from the real-tank runs of the repository, README [The real tank: front speed and prior work](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-front-speed-and-prior-work) ([PR #23](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/23)).
The wedge is the tank spreading in every direction on open, flat ground; the slice is the planar current from the same tank.
The speed is that of the farthest front so far over each written interval of 0.5 s, so it comes in steps of 1.02 m/s.

![Front speed against time over the first 12 s at depths of 0.25 m (top) and 0.1 m (bottom): the wedges peak at 14–17 m/s between 1.5 and 3.5 s and slow down after that; the slice reaches 20–21 m/s and stays above the 35 mph line at 15.6 m/s from 1 to 6 s, below Ritter's 24.2 m/s](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/tank/front-speed-tank.svg)

*Front speed of the seven wedges, from 3.7 Pa s (lightest) to 200 Pa s (darkest), and of the central slice (dashed), against the 35 mph, the two estimates of the slides (band) and Ritter's planar speed.
Copied from the README (`make readme-prior`, `post/prior_work.py`).*

- **The 35 mph is a peak of the first seconds.** The wedges peak at 14.2–17.3 m/s, of the size of the two estimates on the slides (15.5 and 17.0 m/s). They reach 15.6 m/s only at 20 Pa s and below, for 0.5–1.5 s between 2 and 3.5 s, when the front at a depth of 0.1 m is 23–49 m from the tank wall.
- **The slice holds it longer.** It stays above 15.6 m/s from 1 to 6 s, peaking at 20.3 and 21.3 m/s. A street of constant width would spread more like the slice, open ground like the wedge; the runs have neither the streets nor the buildings of 1919.
- **How long is not robust; the peak is.** With the cells halved along the ground and the written interval kept at 0.5 s, the peaks hold within 0.51 m/s, but the time above 15.6 m/s doubles at 3.7 Pa s. The time also depends on how the written intervals cut the motion, so this one check gives no bound on it.

![Radius of the front at a depth of 0.1 m against time on a log scale from 0.5 s to 3 h: the wedges rise to 74–139 m by 30 s and are at 95–127 m at 600 s; the inertial radius of the slides of 118 m at 35 s and their viscous radii of 77, 141 and 160 m at 35 s, 1 h and 2.8 h; Ward's equivalent radii of 25–80 m lie below every wedge at the times both cover](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/tank/radius-prior-work.svg)

*Radius of the front at a depth of 0.1 m of the seven wedges against the radii of the slides (triangle: inertial; circles: viscous) and the radius of a circle with Ward's flooded area (squares), all read off as in the tables above.
Copied from the README.*

- **Sharp et al.** At 35 s the wedges are 74.9–137.4 m from the axis, from 200 down to 3.7 Pa s. They span the viscous (77 m) and the inertial (118 m) radius of the slides; the four thin variants are beyond both.
- **Ward.** The radius of a circle with his flooded area, 25–80 m, is behind every wedge at the six times both cover, 3–312 s (at 312 s, 79.8 m against 89.7–127.8 m); his last time, 612 s, is after the runs end. His flow meets buildings, Copps Hill and the harbour, and its area need not be a circle around the tank, so the two are not like for like.
- **Later times.** The runs end at 600 s, and the fronts at 0.1 m of the thin runs stop following the layer early: from 3.7 to 6.7 Pa s they go back after 20–25 s, and at 8.0 Pa s the front stands at 127.3 m from 43 s on. So they say nothing about the viscous radii at 1 and 2.8 h.

## What is still open

1. **The speed of the front against time.** Sharp et al. give the start and the slow end; Ward gives averages. No source gives the front through the transition. The real-tank runs of this project give it for open, flat ground ([above](#the-runs-of-this-project-against-the-prior-work)), with nothing published to check it against.
2. **A comparison with the accounts that has numbers.** No source found gives an error.
3. **The molasses of 1919.** Its solids content and viscosity are unknown; the only rheometry for the flood is three runs that differ by a factor of 3.
4. **Cooling of the spilled layer.** It is asserted everywhere and calculated nowhere that we found, apart from this project.
5. **The opening of the tank.** The models found start from an instant release.
6. **A resolved two-phase simulation.** None was found, so the VOF runs of this project have no direct counterpart to compare with.
7. **Ward's area at 600 s.** The review of PR #23 saw an "Area Flooded" of 0.020 km² at 10 min 0 s of the clip, a time the runs cover. It is not in the comparison, because we have not read that frame ourselves ([thread](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/23#discussion_r4929708939)).

## What this means for this project

These are observations, not decisions.

- **Viscosity.** Our `low`, `central` and `high` (20, 55 and 200 Pa s at 10 °C) lie above the 3.7 Pa s that Sharp et al. measured at 10 °C. Only `low` lies inside their 6–30 Pa s. Our values come from sugar-industry correlations for 76–80 % dry substance, and their sample has an unknown solids content, so neither is the 1919 molasses.
  Since [PR #21](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/21) four thinner variants, run for the real tank, cover the gap: `jan-sharp-exp2` (3.7 Pa s, their Exp 2 at 10 °C), `jan-sharp-est` (6 Pa s, the low end of their range) and two July values, `jul-andrade` (6.7 Pa s) and `jul-bs78` (8.0 Pa s) (README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-thinner-molasses)).
- **Temperature dependence.** Exp 2 rises by a factor of 3.9 from 10 to 0 °C, which is B ≈ 1.06 × 10⁴ K. We use 8.5 × 10³ K, from the factor of 3 in the press release. Both are inside our range of 7 × 10³–1.2 × 10⁴ K.
- **Newtonian law.** n ≈ 0.93 supports it better than the n = 0.75–0.84 on [[Molasses properties|Molasses-properties]].
- **Transition.** Their formula gives 40, 28 and 19 s for `low`, `central` and `high`, and 70, 60, 57 and 54 s for the four thinner variants (3.7, 6, 6.7 and 8.0 Pa s; ρ = 1430 kg/m³, 8,700 m³), all well inside the 600 s runs.
- **Comparison data.** The radii of Sharp et al. fit the axisymmetric wedge. Ward's areas include buildings and the harbour, which the wedge does not. At 35 s the wedges span the two radii of Sharp et al., and they lie beyond Ward's equivalent radii at the six times both cover, 3–312 s ([above](#the-runs-of-this-project-against-the-prior-work)).

## How the survey was done

- An automated search from five angles extracted 84 claims from 20 sources, and tested the 25 most important ones against the sources. 24 held and one was dropped.
- Its summary missed Ward's simulation and did not know the slides. Both were then found and checked by hand.
- Title searches in OpenAlex, Crossref, DataCite and arXiv found only the 2016 abstract on the fluid mechanics. Semantic Scholar refused the query, and Google Scholar and the thesis databases (ProQuest) were not searched.
- Not read: the New York Times and New Scientist articles of 2016, the FYFD posts, the CBC interview, Marshall (1988), and the narrated part of Ward's video beyond its chapter titles.

## References

Studies of the flood:

- Sharp, N., Kennedy, J., & Rubinstein, S. (2016). *In a sea of sticky molasses: The physics of the Boston Molasses Flood.* 69th Annual Meeting of the APS Division of Fluid Dynamics, abstract L27.00008. [Abstract](https://web.archive.org/web/20210224012110/http://meetings.aps.org/Meeting/DFD16/Session/L27.8) (archived copy, read in full). [Slides](https://www.dropbox.com/s/soi8dqlzfmd1q0q/NSharp_APS2016_Molasses.pptx?dl=0), linked from [Sharp's CV](http://nicolesharp.com/about/cvresume/) (read in full; file last modified 7 December 2016)
- American Physical Society (2016). *Molasses Creates a Stick Situation [sic].* Press release, 21 November 2016. [PDF](https://higherlogicdownload.s3.amazonaws.com/APS/22d184d0-d6d2-4493-97da-847d341d3d82/UploadedImages/Documents/Molasses-Creates-a-Stick-Situation.pdf) (read in full)
- Ward, S. N. (2017). *Boston Molasses Flood.* Video, 13 January 2017, posted as "ingomar200", whose profile links to Ward's site. [YouTube](https://www.youtube.com/watch?v=KC8dnmILOBg) (chapter titles read). Clips on [Ward's site](https://ward.sites.ucsc.edu/) (map clip viewed)
- Mayville, R. A. (2015). *A New Structural and Metallurgical Review of the Great Boston Molasses Tank Failure of 1919.* ASM Boston chapter, talk abstract, October 2015. <https://www.asmboston.org/2015-10-ronald-a-mayville.html> (read in full)
- Mayville, R. A. (2014). The Great Boston Molasses Tank Failure of 1919. *Civil + Structural Engineer.* <https://zweiglist.com/the-great-boston-molasses-tank-failure-of-1919/> (read; the values of its Table 2 could not be read)

Reviews and reports:

- Fishwick, T. (2018). A sticky problem – new light shone on Boston's great molasses spillage. *Loss Prevention Bulletin*, 264, 24–28. IChemE. [PDF](https://www.icheme.org/media/7207/lpb264_pg24.pdf) (read in full)
- Rossow, M. P. (2015). *The Molasses Flood of 1919 and Other Ethical Failures in Engineering.* CED Engineering. [PDF](https://www.cedengineering.com/userfiles/The%20Molasses%20Flood%20of%201919-R1.pdf) (read in part)
- Jabr, F. (2013). The Science of the Great Molasses Flood. *Scientific American*, August 2013. <https://www.scientificamerican.com/article/molasses-flood-physics-science/> (read)
- APS News (2017). *January 15, 1919: Physics and the Boston Molasses Flood.* <https://www.aps.org/apsnews/2017/01/this-month-in-physics-history> (read)
- Futterman, A. (2026). In 1919, a deadly wave of molasses killed 21 people. *Popular Science*, 1 December 2026. <https://www.popsci.com/science/great-molasses-flood-boston/> (read in full)
- Live Science (2016). *Great Molasses Flood of 1919: Why This Deluge of Goo Was So Deadly.* [Copy at Fox News](https://www.foxnews.com/science/great-molasses-flood-of-1919-why-this-deluge-of-goo-was-so-deadly.print) (read)
- Gizmodo (2016). *Researchers Dig Into Boston's Mysterious 'Tsunami of Molasses'.* <https://gizmodo.com/researchers-dig-into-bostons-mysterious-tsunami-of-mola-1789400151> (read)
- Sohn, E. (2019). *Why the Great Molasses Flood Was So Deadly.* History.com. <https://www.history.com/articles/great-molasses-flood-science> (read; source for the students' scale model)
- Christian Science Monitor (2016). *Scientists finally decode the Great Molasses Flood of 1919.* <https://www.csmonitor.com/Science/2016/1129/Scientists-finally-decode-the-Great-Molasses-Flood-of-1919> (read)
- Ogden, H. W. *Auditor's report*, Massachusetts Superior Court. [Catalogue entry](https://books.google.com/books/about/Commonwealth_of_Massachusetts_Superior_C.html?id=VkqlHwAACAAJ) (only the catalogue entry read)
- Marshall, V. C. (1988). *Loss Prevention Bulletin*, 082, 27. (not read; cited by Fishwick)

Theory:

- von Kármán, T. (1940). The engineer grapples with nonlinear problems. *Bull. Amer. Math. Soc.*, 46, 615–683. doi:[10.1090/S0002-9904-1940-07266-0](https://doi.org/10.1090/S0002-9904-1940-07266-0) (not read; through the slides)
- Huppert, H. E., & Simpson, J. E. (1980). The slumping of gravity currents. *J. Fluid Mech.*, 99, 785–799. doi:[10.1017/S0022112080000894](https://doi.org/10.1017/S0022112080000894) (not read; through the slides)
- Huppert, H. E. (1982). The propagation of two-dimensional and axisymmetric viscous gravity currents over a rigid horizontal surface. *J. Fluid Mech.*, 121, 43–58. doi:[10.1017/S0022112082001797](https://doi.org/10.1017/S0022112082001797) (abstract read)
- Bougouin, A., & Lacaze, L. (2022). From inertial to viscous slumping: Numerical and experimental insights of a transient intermediate regime. *Phys. Rev. Fluids*, 7, 094803. doi:[10.1103/PhysRevFluids.7.094803](https://doi.org/10.1103/PhysRevFluids.7.094803) (abstract read)
