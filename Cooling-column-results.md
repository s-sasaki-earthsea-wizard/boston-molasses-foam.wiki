Results of the 1D cooling column of [#9](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/9): a layer of molasses at rest on the street, from the collapse at 12:40 EST for 12 h, on 15 January 1919 and on 15 July.
The inputs and their sources are on [[Cooling column inputs|Cooling-column-inputs]]; the choice of the convection forms, on [[Why convection coefficients differ|Why-convection-coefficients-differ]]; why a 1D column, in [[ADR-0001|ADR-0001-Cooling-check-with-a-1D-column]].

All numbers and figures on this page, except the [heat maps](#heat-maps-of-the-12-h), come from `make cooling-runs` at [`3671e3f`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/tree/3671e3f7c17df51885d283c09a930b6393f13bc6/cooling), committed in [`7145e20`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/7145e205cbc07cff7d7e797cec9b1e2dc4e96d58/docs/cooling/summary.json) (`docs/cooling/summary.json` and `docs/media/cooling-*.svg`), rounded from the unrounded results.
The figures here are copies of those files.
What changed since the first version of this page is under [Revisions](#revisions).

## In short

- **The street stiffens the bottom of the molasses at once, and that is what sets January apart.** The molasses at the granite takes 4.1 °C on contact in January, so its viscosity doubles (×2.15); in July the bottom stiffens by ×1.62.
- **The clear sky stiffens the surface after sunset, in both seasons.** On a thick layer the surface viscosity doubles 43 min after sunset in January and 2 h 44 min after sunset in July.
- **Only thin layers thicken as a whole during the evening of 15 January.** The flow-weighted viscosity of a 2 cm layer doubles at 16:27, of 5 cm at 17:33, of 10 cm at 20:39; layers of 20 cm and more reach ×1.70 at most within 12 h.
  In the July base runs no layer doubles within 12 h, but a 2 cm layer does with a ground of 21 °C instead of 24 °C (at 23:20) or with a street of concrete or of granite only: whether thin layers double in July depends on the ground assumed.
- **In absolute terms the two days differ by more than a factor of ten.** The central molasses of Steps 4–5 starts at 48 Pa s in January and 6.7 Pa s in July; a 5 cm layer reaches about 170 and 12 Pa s by 00:40.
- **The ground is the uncertain input that matters.** Over the range of the January ground temperature (−0.5 to 5 °C) the flow-weighted viscosity of 10 cm at 18:40 spans ×1.40–×1.87 (base ×1.72); in January the convection forms, McAdams as an upper bound included, move it by less than 1 %.
  In July the wind, the cloud and the convection forms move it by 3–8 %.
- The APS hypothesis (cooling after sunset thickened the molasses, ADR-0001) holds in this model for the surface and for layers of a few centimetres, but not for the body of layers of 20 cm and more within the evening.

## Runs

| | |
|---|---|
| Days | 15 January 1919 (air readings of the day, sun of that date); 15 July (hourly normals 1991–2020 of Boston Logan, sun of 15 July) |
| Start | 12:40 EST; molasses uniform at the air at 12:40 + 5 °C: 11.2 °C (January), 31.4 °C (July) |
| Duration | 12 h (to 00:40), time step 30 s, output every 10 min |
| Layer thickness H | 2, 5, 10, 20, 50 cm, 1 m |
| Ground | 0.15 m granite on concrete to 2 m, insulated below; uniform 1 °C (January), 24 °C (July) |
| Surface, base | Clear et al. (2001) convection over a 30 m fetch, wind 2 m/s at 3 m; clear sky, Swinbank; clear-sky sun, Haurwitz; emissivity 0.95; albedo 0.07 |
| Paths | both exchanges (base); surface only (bottom insulated); ground only (surface insulated) |
| One at a time | wind 1 and 4 m/s; fetch 10 and 100 m; bulk convection; McAdams with the sky deficit (upper bound); sky after Idso & Jackson and after Prata; cloud 0.65; emissivity 0.93 and 0.98; albedo 0.04 and 0.10; ground at the ends of its range (January −0.5 and 5 °C, July 21 and 26 °C); ground of granite only and of concrete only |

That makes 2 days × 6 thicknesses × (1 base + 2 paths + 17 changes) = 240 runs.

The viscosity is reported relative to its value at the start, μ(T)/μ(T_start) = exp(B (1/T − 1/T_start)) with B = 8.5·10³ K, so it does not depend on μ₀.
Multiplied by the viscosity at the start it gives Pa s:

| μ₀ of Steps 4–5 (at 10 °C) | 15 January, 11.2 °C | 15 July, 31.4 °C |
|---|---|---|
| low, 20 Pa s | 17.6 Pa s | 2.43 Pa s |
| central, 55 Pa s | 48.5 Pa s | 6.67 Pa s |
| high, 200 Pa s | 176 Pa s | 24.3 Pa s |

The real tank was run at July values as two wedge variants that change only μ₀ and keep the January temperatures: `jul-andrade`, 6.7 Pa s, the central μ₀ carried to 31.4 °C as in this table, and `jul-bs78`, 8.0 Pa s, Broadfoot & Steindl at 31.4 °C (README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8ca04041452fd1d0114eaa7df8f3d462a8ab761c/README.md#the-real-tank-thinner-molasses)).

Four measures of the layer:

- **surface**: at the free surface;
- **contact**: at the bottom of the molasses, on the street;
- **mean**: the mean of μ over the depth;
- **flow-weighted**: the viscosity of a uniform layer that carries the same flux in a slow gravity-driven flow, H³ / (3 ∫₀ᴴ (H − z)² / μ dz) with z up from the street. The shear stress of such a flow grows linearly with the depth, so the weight (H − z)² puts 7/8 of it on the lower half.

## Heat maps of the 12 h

![Animation of a 10 cm layer from 12:40 to 00:40, 15 January 1919 (left) and 15 July (right): maps of viscosity and temperature against time and height, and the heat into the molasses. In January the bottom is thicker from the start and the top passes its starting viscosity at 15:47, before sunset; in July the afternoon sun thins the surface to about a tenth, and the top is back at its starting viscosity 20 min before sunset](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/cooling/cooling-heatmap.gif)

The base run of a 10 cm layer, 25 simulated minutes per second (`make readme-cooling-gif` at [`59ff29e`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/tree/59ff29e9273425fa4080a9cb090e3747e4db5aee/cooling), merged with [#18](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/18)).
"Whole layer" is the flow-weighted viscosity; the temperature maps add the top 10 cm of the ground.
The heat into the molasses comes from the sun, from the air and the sky (convection and net long-wave), and from the ground, whose curve starts below the axis.

How to read it:

- **The colours compare each day with its own start.** The same colour does not mean the same viscosity: the molasses starts at 48 Pa s in January and 6.7 Pa s in July (central μ₀).
- **January does not lose heat faster than July; it gains less before the night.** The net loss at the surface is larger in July, at sunset (138 against 99 W/m²) and at 00:40 (64 against 51 W/m²; [Surface heat balance](#surface-heat-balance)), because the surface is warmer.
  What sets January apart is the weak sun, the early sunset (16:35 against 19:20) and the cold street, which thickens the bottom on contact.
- The same heat maps for another layer: `make cooling-anim COOLING_ANIM_ARGS='--thickness 0.02'`; an mp4 for slides comes with it.

## Viscosity over the first 12 h

![Flow-weighted viscosity (top) and surface viscosity (bottom) relative to the start, for layers of 2 cm to 1 m, from 12:40 to 00:40 on 15 January 1919 (left) and 15 July (right); the January thin layers pass ×2 around sunset, the surfaces of both days pass ×2 after sunset](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/cooling/cooling-viscosity.svg)

Flow-weighted viscosity of the base runs:

| H | 15 Jan, 15:40 | 18:40 | 00:40 | doubled at | 15 Jul, 15:40 | 18:40 | 00:40 | doubled at |
|---|---|---|---|---|---|---|---|---|
| 2 cm | ×1.60 | ×2.78 | ×4.20 | 16:27 | ×0.44 | ×0.83 | ×1.92 | — |
| 5 cm | ×1.47 | ×2.30 | ×3.48 | 17:33 | ×0.58 | ×0.80 | ×1.74 | — |
| 10 cm | ×1.41 | ×1.72 | ×2.55 | 20:39 | ×0.89 | ×0.85 | ×1.38 | — |
| 20 cm | ×1.31 | ×1.42 | ×1.70 | — | ×1.12 | ×1.09 | ×1.17 | — |
| 50 cm | ×1.14 | ×1.19 | ×1.27 | — | ×1.09 | ×1.11 | ×1.15 | — |
| 1 m | ×1.07 | ×1.10 | ×1.14 | — | ×1.05 | ×1.06 | ×1.09 | — |

- Within the 10 minutes of the VOF runs, the flow-weighted viscosity of a layer at rest rises to ×1.50 (2 cm), ×1.31 (5 cm) and ×1.16 (10 cm) in January.
  The VOF runs cannot show this (adiabatic street, no air-side convection or radiation, thermal boundary layers far thinner than the cells), and the column does not show whether a flowing layer cools as fast.
- In January the thin layers rise at once (the street) and again from mid-afternoon, when the sun no longer covers the losses at the top (from 15:30 for 2 cm, 14:47 for 10 cm); the curves of 2 and 5 cm steepen around sunset (16:35).
- In July the thin layers first thin out: the afternoon sun warms the surface of a 2 cm layer to 53.7 °C, so its flow-weighted viscosity falls to ×0.44 at 15:40 before it rises after sunset (19:20).
- In the July base runs no layer doubles within 12 h, but 2 cm comes close (×1.92 at 00:40).
  It doubles with a ground of 21 °C instead of 24 °C (at 23:20, ×2.20 at 00:40), with a street of concrete only (00:07, ×2.09) or of granite only (00:29, ×2.02), and 5 cm with a ground of 21 °C (00:29, ×2.02); a wind of 4 m/s brings 2 cm to just below ×2 (×1.998 at 00:40).
  Whether thin layers double in July depends on the ground assumed.
- The thicker the layer, the less of it the street and the sky reach in 12 h: the conduction length √(κ t / ρc_p) of the molasses is 6.8 cm after 12 h.

## Bottom and surface

![Viscosity against height in a 20 cm layer at 1, 3, 6 and 12 h after the collapse: the bottom at about ×2 from the start in January and ×1.6 in July; the top below ×1 in the afternoon sun and above ×2 after sunset; the middle unchanged for hours](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/cooling/cooling-profiles.svg)

For layers of 50 cm and more, where the two ends do not feel each other within 12 h:

| | 15 January 1919 | 15 July |
|---|---|---|
| Bottom, on contact with the street | 4.1 °C, ×2.15 | 26.3 °C, ×1.62 |
| Bottom at 00:40 | ×2.08 | ×1.58 |
| Surface, warmest in the afternoon sun | 19.0 °C | 58.2 °C |
| Surface viscosity doubled at | 17:17 (sunset 16:35) | 22:04 (sunset 19:20) |
| Surface at 00:40 | −3.2 °C, ×4.95 | 21.4 °C, ×2.57 |

- **Contact.** Two semi-infinite bodies brought into contact take a constant temperature between theirs, weighted by their effusivities e = √(kρc_p): (953 × 11.2 + 2177 × 1) / (953 + 2177) = 4.1 °C for the molasses on granite in January. The column gives 4.11 °C at 10 min and 4.4 °C (×2.08) at 00:40, as the warmth reaches the concrete under the granite, whose effusivity is lower (the conduction length of granite after 12 h is 0.26 m).
- **Surface.** Under a clear sky the surface loses about 70–100 W/m² by long-wave radiation at night, more than the air gives back by convection, and falls below the air (−3.2 °C against −0.6 °C at 00:40 in January).
- The surface also doubles after sunset in July; what makes January different is the bottom, and that the start is seven times more viscous.

The paths, flow-weighted at 00:40:

| H | 15 Jan, both | surface only | ground only | 15 Jul, both | surface only | ground only |
|---|---|---|---|---|---|---|
| 2 cm | ×4.20 | ×9.52 | ×2.74 | ×1.92 | ×4.46 | ×1.88 |
| 5 cm | ×3.48 | ×3.96 | ×2.35 | ×1.74 | ×1.39 | ×1.71 |
| 10 cm | ×2.55 | ×1.59 | ×1.88 | ×1.38 | ×0.75 | ×1.49 |

The street is the larger part from 5 cm (July) and 10 cm (January) up.
With an insulated bottom a 2 cm layer cools further (to −9.0 °C in January), because the street, at 1 °C and with a large heat capacity, also warms the layer at night.

## Which input matters

![Flow-weighted and surface viscosity of a 10 cm layer at 18:40 for each changed input, against the base case: the ground temperature moves the flow-weighted value most, the cloud the surface value](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/cooling/cooling-sensitivity.svg)

10 cm layer, one input changed at a time:

| Change | 15 Jan, flow-weighted 18:40 | surface 18:40 | flow-weighted 00:40 | surface 00:40 | 15 Jul, flow-weighted 18:40 | surface 18:40 | flow-weighted 00:40 | surface 00:40 |
|---|---|---|---|---|---|---|---|---|
| base | ×1.72 | ×2.91 | ×2.55 | ×5.90 | ×0.85 | ×0.79 | ×1.38 | ×2.89 |
| wind 1 m/s | ×1.70 | ×2.91 | ×2.56 | ×6.37 | ×0.81 | ×0.71 | ×1.34 | ×2.85 |
| wind 4 m/s | ×1.77 | ×2.88 | ×2.53 | ×5.36 | ×0.91 | ×0.95 | ×1.45 | ×2.92 |
| fetch 10 m | ×1.74 | ×2.93 | ×2.55 | ×5.90 | ×0.86 | ×0.82 | ×1.40 | ×2.92 |
| fetch 100 m | ×1.72 | ×2.91 | ×2.55 | ×6.04 | ×0.84 | ×0.77 | ×1.37 | ×2.88 |
| bulk convection | ×1.73 | ×2.86 | ×2.52 | ×5.51 | ×0.82 | ×0.77 | ×1.37 | ×2.85 |
| McAdams (upper bound) | ×1.74 | ×2.85 | ×2.52 | ×5.37 | ×0.81 | ×0.77 | ×1.36 | ×2.83 |
| sky Idso & Jackson | ×1.71 | ×2.75 | ×2.49 | ×5.31 | ×0.84 | ×0.78 | ×1.38 | ×2.86 |
| sky Prata | ×1.71 | ×2.77 | ×2.50 | ×5.49 | ×0.85 | ×0.79 | ×1.38 | ×2.76 |
| cloud 0.65 | ×1.66 | ×2.10 | ×2.28 | ×3.83 | ×0.90 | ×0.78 | ×1.36 | ×2.27 |
| emissivity 0.93 | ×1.72 | ×2.87 | ×2.53 | ×5.82 | ×0.84 | ×0.78 | ×1.38 | ×2.86 |
| emissivity 0.98 | ×1.73 | ×2.97 | ×2.56 | ×6.03 | ×0.85 | ×0.81 | ×1.39 | ×2.95 |
| albedo 0.04 | ×1.71 | ×2.89 | ×2.54 | ×5.89 | ×0.83 | ×0.77 | ×1.37 | ×2.87 |
| albedo 0.10 | ×1.74 | ×2.93 | ×2.55 | ×5.92 | ×0.86 | ×0.82 | ×1.40 | ×2.91 |
| ground cold | ×1.87 | ×2.96 | ×2.79 | ×6.06 | ×0.96 | ×0.81 | ×1.61 | ×3.01 |
| ground warm | ×1.40 | ×2.79 | ×2.00 | ×5.51 | ×0.78 | ×0.78 | ×1.25 | ×2.82 |
| ground all granite | ×1.74 | ×2.91 | ×2.61 | ×5.93 | ×0.85 | ×0.79 | ×1.42 | ×2.91 |
| ground all concrete | ×1.64 | ×2.88 | ×2.47 | ×5.82 | ×0.81 | ×0.79 | ×1.32 | ×2.85 |

- The ground temperature moves the January flow-weighted value at 18:40 by +8 % and −19 %, a concrete street by −5 %; every other input by 4 % or less.
- In July the ground moves it by +13 % and −8 %, a concrete street by −5 %, and the surface inputs more than in January: a wind of 4 m/s by +7.5 % (1 m/s: −4.3 %), a cloud cover of 0.65 by +6.7 %, McAdams by −4.5 %, the bulk form by −3.1 %.
  At the surface the wind matters most in July (4 m/s: +19 %, 1 m/s: −10 %).
- The convection forms hardly matter for the flow-weighted value, because it weights the bottom; for the surface at 00:40 they span ×5.37–×5.90 in January. Of the three forms McAdams gives the *least* thickening at night: its larger coefficient ties the surface more closely to the air, which is warmer than the surface under a clear sky.
- A cloud cover of 0.65 is the largest change at the surface (×2.10 instead of ×2.91 at 18:40 in January), as clouds return long-wave radiation.

## Surface heat balance

![Convection, net long-wave and absorbed sun at the surface of a 10 cm layer, and their sum, from 12:40 to 00:40: the sun dominates until 14:47 in January and 16:43 in July, then the long-wave loss](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/cooling/cooling-surface-terms.svg)

Fluxes out of the surface of a 10 cm layer [W/m²]; the absorbed sun is a gain:

| | absorbed sun | net long-wave | convection | net loss | surface | air |
|---|---|---|---|---|---|---|
| 15 Jan, 12:50 | 377 | 139 | 73 | −166 | 16.4 °C | 6.3 °C |
| 15 Jan, sunset 16:35 | 0 | 93 | 6 | 99 | 6.2 °C | 5.2 °C |
| 15 Jan, 00:40 | 0 | 73 | −22 | 51 | −4.7 °C | −0.6 °C |
| 15 Jul, 12:50 | 875 | 203 | 161 | −510 | 47.4 °C | 26.5 °C |
| 15 Jul, sunset 19:20 | 0 | 104 | 34 | 138 | 29.3 °C | 23.9 °C |
| 15 Jul, 00:40 | 0 | 69 | −6 | 64 | 20.2 °C | 21.4 °C |

- Until mid-afternoon the clear-sky sun, absorbed by a nearly black surface, exceeds the losses, and the top of the molasses warms: the net loss of a 10 cm layer turns positive at 14:47 in January and at 16:43 in July.
- After sunset the long-wave loss to the clear sky dominates; by midnight the surface is colder than the air and convection brings heat in.

## Numerical checks

- Heat budget: in every run, over all outputs, the change of heat content differs from the heat that came in through the faces by at most 1.0·10⁻¹⁰ of the largest change of the heat content of the molasses ([`dca35b9`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/dca35b92e78dee48b008df61580161cb56602099)).
- Time step, cells and output interval, over the 12 base runs, the four viscosity measures and every 10-min output; the differences are relative to the finer run:

| Change | Ratios, all outputs | Ratios, from 1 h on | Doubling times |
|---|---|---|---|
| time step 15 s instead of 30 s | 0.48 % | 0.12 % | 0.16 min |
| time step 10 s instead of 30 s | 0.64 % | 0.16 % | 0.21 min |
| cells of half the size (0.25 mm to 10 mm) | 0.033 % | 0.019 % | 0.06 min |
| outputs every 30 s instead of 10 min | — | — | 0.28 min |

  The largest differences of the time step are at the surface in the first 10 minutes, where the temperature changes fastest; the doubling times are interpolated between outputs, which errs more than the time step.
- Reproducibility: the summary and the figures are byte-identical between a run with 16 jobs and one with 1 job.
- The record at t = 0 of the column holds the boundary values at t = 0+: the contact temperature of two semi-infinite bodies on each interface and, at a face with a finite coefficient, the flux at the initial temperature ([`ccc03bc`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/ccc03bcb9376b29a4da0519b576ee64dd2155ca3)).
  Before, it gave the temperature of the two cells next to the interface (1.97 °C for 5 cm in January against 4.11 °C) and no flux; the runs replaced the contact value, so the results here did not change.
- The runs first stopped at 20:43 on 15 January (5 cm): the surface temperature cycled between two values, because the mean of the forced convection was a quadrature of a step at the laminar-turbulent transition, and it jumped by 3 % whenever the transition crossed a node. The forced part is now in closed form, and the mean is continuous ([`4e147b6`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/4e147b6f54eac497583ac3044b409c407888afc5)).

## Limits

- The molasses is at rest: no flow, no mixing, no thinning of the layer; a flowing layer would stir its cold boundaries into its body.
- The ground and the molasses start uniform; the air follows the readings of 15 January and the normals of 15 July; the sky is clear and the wind steady in the base runs.
- B fits the factor 3 between 0 and 10 °C of the press release, and every run leaves that range: the January ratios are taken to a start of 11.2 °C, above it already.
  Below 0 °C (January surfaces, down to −5.1 °C in the base runs) the press release reports a steeper rise for the molasses it measured; if that holds for this molasses, the January ratios there are underestimated, but the column gives no bound on them.
  The July base runs extrapolate B to 19.6–58.2 °C.
  The summary flags each run below and above the range (`below_fit_range`, `above_fit_range`).
- The surface is a flat liquid; a crust, frost or the foam of the flood is not modelled.
- The molasses is Newtonian at every temperature; whether it stays so at the temperatures and stresses of these hours is open ([#19](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/19)).
- The thicknesses stand for parts of the spread: the wedges of the real tank are 0.13–0.44 m deep on the axis at 600 s and thinner towards their edge (README, [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8ca04041452fd1d0114eaa7df8f3d462a8ab761c/README.md#the-real-tank-thinner-molasses)).
- The tank's molasses at 5 °C above the air is an assumption (see [Cooling column inputs, Temperature of the molasses in the tank](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/wiki/Cooling-column-inputs#temperature-of-the-molasses-in-the-tank)).

## Revisions

- 2026-12-15: links to the July wedge variants, #19 and the depths of the real tank added; nothing recomputed.
- 2026-12-11: the [heat maps](#heat-maps-of-the-12-h) of [#12](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/12) added; nothing else changed.
- 2026-11-29, after the review of [#11](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/11): outputs of `3671e3f`, with the same viscosity ratios and doubling times as `f01febf`.
  The first version rounded some values of `summary.json`, given to three digits, a second time; they are now rounded from the unrounded results: ×1.72 and ×2.55 for 10 cm in January (was ×1.73, ×2.54), ×1.62 for the July contact (×1.61), 43 min after sunset (42 min), ×4.46 in the table of the paths (×4.47), and in the sensitivity table, beside the base row, eight cells of July and the January albedo 0.10 at 00:40 (×2.55, was ×2.56).
  Added: the July doubling with other grounds, the July sensitivity, the first 10 minutes, the numerical checks over all base runs, the new measure of the heat budget, the record at t = 0+ and the fit range of B.
