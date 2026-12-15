This page collects literature values for the liquid properties of Step 4 (molasses) and records where each number comes from.
It was written to replace the placeholder values of plausible magnitude that `scripts/set_step.sh` used for Step 4.
The values in the last section were applied to [`scripts/set_step.sh`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/ed1fc7dfc4d02d08e120491a110c1a723413210b/scripts/set_step.sh#L78-L108) on 2026-11-27 (branch `feature/molasses-properties`, [commit ed1fc7d](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/ed1fc7dfc4d02d08e120491a110c1a723413210b)).
The runs of Steps 4 and 5 and of the real tank in the [README](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#molasses-property-sources) use them.

The survey was done on 2026-11-27.
On 2026-12-11 the slides of Sharp, Kennedy & Rubinstein (2016) were found and their measurements added; the values for Step 4 were not changed.
On 2026-12-15 four thinner viscosity variants (3.7–8.0 Pa s) were added for Steps 4 and 5 and the real tank; see [Thinner variants](#thinner-variants).
On the same day a figure of the sources against the seven variants was added there ([PR #23](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/23)).
Each reference at the end says whether it was read in full, read in part, or only cited through another source.
Tabulated values were computed from the formulas on this page.

## In short

- **No source describes the 1919 molasses itself.** It was cane blackstrap (final) molasses, stored for distillation into industrial alcohol. Its dry substance, purity and viscosity were not published. All values below are for cane final molasses in general.
- **Viscosity is the dominant uncertainty.** Correlations and measurements for final molasses give roughly 10–70 Pa s at 20 °C and 20–200 Pa s at 10 °C, depending mainly on the dry substance. The former placeholder `mu0 = 5 Pa s` (at 20 °C) was at or below the low end. The one measurement made for the flood is lower still: about 3.7 Pa s at 10 °C (Sharp et al.). Four thinner variants, 3.7–8.0 Pa s, cover this end since 2026-12-15 ([Thinner variants](#thinner-variants)).
- **The temperature dependence is better constrained.** Sharp, Kennedy & Rubinstein (2016) report that cooling blackstrap molasses from 10 to 0 °C triples its viscosity. In the solver's Andrade law this is B ≈ 8.5 × 10³ K, about 15 % below the former placeholder `B = 1.0e4 K`. Their plotted measurements give B ≈ 1.06 × 10⁴ K over the same 10 degrees.
- **Density, specific heat and conductivity are known to about 10 %.** Sugar-industry correlations give ρ ≈ 1430 kg/m³, Cp ≈ 2.0–2.1 kJ/kg/K and κ ≈ 0.30–0.32 W/m/K at 80 % solids and 0–20 °C. The former placeholders for Cp (2300) and κ (0.35) were 10–15 % too high.
- **Surface tension does not matter on this mesh.** The capillary length is about 2 mm, far below the 0.5 m cells.
- **The former initial molasses temperature of 20 °C was probably too warm.** Sharp et al. state that the molasses was about 5 °C warmer than the air, and the air reached 6 °C that day. That points to about 10 °C.

## What the solver needs

The liquid is phase 1 (`water` in `constant/transportProperties`) in all steps.
`scripts/set_step.sh` sets the values per step, including the initial liquid temperature (`liquidT` in `system/setFieldsDict`).
The table lists the former placeholders, which this survey replaced.
The viscosity follows the Andrade (Arrhenius) law of `interThermalFoam`:

```math
\mu(T) = \mu_0 \exp\!\left[B\left(\frac{1}{T} - \frac{1}{T_0}\right)\right],
\qquad B = \frac{E_a}{R}
```

| Entry | Former placeholder | Role | Effect on Step 4 |
|---|---|---|---|
| `MOLASSES_MU0_LOW`, `_CENTRAL`, `_HIGH` (formerly `MOLASSES_MU0`) | 5.0 Pa s | μ at T0 | Dominant: sets the Reynolds number of the column and of the thin layer |
| `MOLASSES_B` | 1.0e4 K | Temperature sensitivity of μ | Sets how much cooling thickens the liquid |
| `MOLASSES_T0` (formerly `T_REF`, shared by all steps) | 293.15 K | Reference temperature of `mu0` | Only a convention: `mu0` must be the viscosity at this temperature |
| `MOLASSES_RHO` | 1400 kg/m³ | Density | Enters through ν = μ/ρ and ρCp; the inviscid collapse does not depend on it |
| `MOLASSES_CP` | 2300 J/kg/K | Specific heat | Heat capacity ρCp of the liquid |
| `MOLASSES_KAPPA` | 0.35 W/m/K | Thermal conductivity | Conduction into the liquid |
| `MOLASSES_SIGMA` | 0.075 N/m | Surface tension | Negligible at Δ = 0.5 m |
| `MOLASSES_TINIT` (`liquidT`) | 293.15 K | Initial liquid temperature | Together with T0 and B, sets the viscosity at the start |

## The Boston molasses

These statements frame the property choice.
They are not properties themselves.

- **What it was.** Blackstrap molasses, distilled into industrial alcohol for munitions (Fishwick 2018, which relies on Puleo's book *Dark Tide*).
- **How much.** "more than 8.7 million liters" (APS press release 2016). Wikipedia gives 2.3 million US gallons (8,700 m³).
- **The wave.** "The initial wave was 7.6 meters tall [...] moving more than 15 meters per second" (APS press release 2016). The same sentence converts this to "about 11 miles per hour", which is wrong: 15 m/s is about 34 mph. Wikipedia gives 35 mph.
- **The molasses temperature.** "At the time of the collapse, molasses stored in the tank was likely warmer than the surrounding air by about 5 degrees Celsius. A fresh shipment of molasses had arrived from the Caribbean to top off the tank only two days prior, and it hadn't fully cooled to Boston winter temperatures." (APS press release 2016).
- **The air temperature.** Daily values of the "Boston Area" threaded record (NOAA Regional Climate Centers, ACIS):

| Date (1919) | Max | Min | Mean |
|---|---|---|---|
| 12 Jan | 24 °F (−4.4 °C) | 2 °F (−16.7 °C) | 13.0 °F (−10.6 °C) |
| 13 Jan | 40 °F (4.4 °C) | 16 °F (−8.9 °C) | 28.0 °F (−2.2 °C) |
| 14 Jan | 46 °F (7.8 °C) | 35 °F (1.7 °C) | 40.5 °F (4.7 °C) |
| 15 Jan (flood, 12:40 pm) | 43 °F (6.1 °C) | 29 °F (−1.7 °C) | 36.0 °F (2.2 °C) |
| 16 Jan | 47 °F (8.3 °C) | 28 °F (−2.2 °C) | 37.5 °F (3.1 °C) |

The record has no hourly values, so the temperature at 12:40 pm is not known; it lay between the minimum and the maximum of the day.
Fishwick (2018) states "the temperatures existing at the Boston Flood (about -16⁰C)".
This matches the minimum of 12 January, three days earlier, not the day of the flood.
The case uses air at 277.15 K (4 °C), which fits the day.
With "about 5 degrees Celsius" warmer molasses, the liquid would start near 10 °C, not at the former 20 °C.

## Sugar-industry terms

The correlations below come from cane sugar engineering, which describes molasses by its composition.

| Term | Meaning |
|---|---|
| Final molasses (C molasses, blackstrap) | The mother liquor left after the last crystallisation stage |
| Dry substance (DS) | Mass fraction of solids, % |
| Brix (Bx) | Solids content read with a refractometer or hydrometer calibrated on pure sucrose solutions, %. For molasses it is an apparent value and differs from DS |
| True purity (P) | Sucrose as a percentage of DS |
| Apparent purity | Pol (polarimetric sucrose) as a percentage of Brix |

Each correlation below states whether it uses DS or Brix.
For molasses, viscosity is so sensitive to solids that this distinction matters (see the 30 °C check below).

## Viscosity

### Newtonian or not

Molasses is slightly shear-thinning:

- Shah (2017) measured South African final molasses at 30 °C with a pipeline viscometer and found power-law indices n = 0.75–0.83 (Table 3-6).
- The Broadfoot & Steindl correlation below contains a factor γ̇^−0.16, i.e. n = 0.84.
- Rackemann (2005) summarises molasses as "sometimes [...] considered Newtonian [...] or approaching Newtonian especially at high shear rates [...] but usually is considered slightly pseudo plastic", and notes that entrained air makes molasses deviate from Newtonian behaviour.
- The APS press release (2016) states that at "the temperatures relevant to the Boston Molasses Flood, this effect is extremely small. It turns out that temperature has a much greater effect." The slides of the talk give n ≈ 0.93.

The solver is Newtonian, so μ has to be taken at a representative shear rate.
The collapse has U/h of order 1–10 s⁻¹ in the bulk (U ≈ 15–20 m/s, h ≈ 2–12 m), and more near the bed.
The tables below use γ̇ = 10 s⁻¹.
Between 1 and 100 s⁻¹ the factor γ̇^−0.16 changes μ by a factor of 2.1.

### Temperature dependence: Sharp, Kennedy & Rubinstein (2016)

Jordan Kennedy (Harvard) measured blackstrap molasses for this study of the flood.
The APS press release states:

> Cooling molasses from 10 to 0 degrees Celsius increases its viscosity by a factor of 3, and as the molasses cools further, the increase in viscosity becomes more extreme.

Fitted to the Andrade law, a factor of 3 between 283.15 K and 273.15 K gives

```math
B = \frac{\ln 3}{1/273.15 - 1/283.15} \approx 8.5 \times 10^{3}\ \mathrm{K}
\qquad (E_a \approx 71\ \mathrm{kJ/mol})
```

No paper was found, but the [slides of the talk](https://www.dropbox.com/s/soi8dqlzfmd1q0q/NSharp_APS2016_Molasses.pptx?dl=0) plot the measurements.
The table lists the run that covers 10 °C (Exp 2, at 1.5 s⁻¹), read off the plot by us:

| | −5 °C | 0 °C | 5 °C | 10 °C |
|---|---|---|---|---|
| μ [Pa s] | 39 | 15 | 6.9 | 3.7 |

- **Temperature.** The viscosity rises by a factor of 3.9 from 10 to 0 °C, or B ≈ 1.06 × 10⁴ K. Over the 5-degree steps from 10 to −5 °C, B is about 1.0, 1.1 and 1.4 × 10⁴ K, so a single B fitted at 0–10 °C underestimates the thickening below freezing.
- **Scatter.** The three runs on the slides differ by a factor of 3 at 0 °C (4.6, 10 and 15 Pa s).
- **Level.** 3.7 Pa s is about a fifth of the lowest value used for Step 4. The slides estimate 6–30 Pa s for the molasses at the collapse.
- **Sample.** Its solids content is not given, and the Broadfoot & Steindl correlation below cannot supply it: 3.7 Pa s at 10 °C and 1.5 s⁻¹ would mean DS ≈ 71 % (at P = 40 %), where the correlation gives a factor of only 2.0 between 10 and 0 °C.

The rest of the slides is described on [[Prior work on the flood|Prior-work-on-the-flood]].

### Broadfoot & Steindl (1980) correlation

This correlation gives the viscosity of cane molasses from dry substance, purity, temperature and shear rate.
It is printed in the same form by Rackemann (2005, eq. 2.10) and Shah (2017, eqs. 2-54 and 2-58):

```math
\mu = A_R\, P^{-1.3}\, \dot\gamma^{-0.16}
\exp\!\left(\frac{3.7\,DS^*}{113.5 - DS^*}\right),
\qquad DS^* = DS - 0.19\,(T - 50)
```

μ in Pa s, DS and P in %, T in °C, γ̇ in s⁻¹.
A_R = 0.111 without entrained air.
With γ̇ = 1 s⁻¹ it gives the power-law consistency K (Shah eq. 2-58).

The original paper was not obtained, so its fitting range was not checked.
Rackemann describes it as valid "over typical operating ranges in factory situations"; factory molasses is handled well above 20 °C, so every value below is an extrapolation.

Viscosity in Pa s at γ̇ = 10 s⁻¹ and P = 40 %:

| DS [%] | 0 °C | 5 °C | 10 °C | 15 °C | 20 °C | μ(0)/μ(10) | μ(10)/μ(20) | B, 0–10 °C [K] | B, 10–20 °C [K] |
|---|---|---|---|---|---|---|---|---|---|
| 76 | 51 | 31 | 20 | 13 | 8.5 | 2.6 | 2.3 | 7.4e3 | 7.0e3 |
| 78 | 162 | 92 | 54 | 33 | 21 | 3.0 | 2.6 | 8.5e3 | 8.0e3 |
| 80 | 624 | 320 | 173 | 97 | 57 | 3.6 | 3.0 | 9.9e3 | 9.2e3 |
| 82 | 3061 | 1389 | 671 | 343 | 184 | 4.6 | 3.7 | 1.2e4 | 1.1e4 |

- **Solids dominate.** Each 2 % of DS multiplies μ by 2.5–5.
- **Purity matters less.** P = 35 % instead of 40 % raises μ by 19 %.
- **B depends on DS.** It rises with DS, and is slightly larger at 0–10 °C than at 10–20 °C.
- **Agreement with Sharp et al.** At DS = 78 %, the correlation reproduces their factor of 3 between 10 and 0 °C.

### Rouillard & Koenig (1980) correlation

Shah (2017, eq. 2-52) gives this correlation with T in K, S/NS the sucrose to non-sucrose ratio and RS/Ash the reducing sugar to ash ratio:

```math
\mu = \frac{1.03\times10^{-17}\left(\dfrac{DS}{100 - DS}\right)^{5.82}}
{\left(\dfrac{T - 273.15}{T^{2}}\right)^{4.45}
\exp\!\left[0.187\left(\dfrac{S}{NS}\right)^{3} + 0.689\,\dfrac{RS}{\mathrm{Ash}}\right]}
```

Its temperature factor diverges at 0 °C. It predicts μ(10 °C)/μ(20 °C) = 16 and μ(5 °C)/μ(20 °C) = 300, far above the factor of about 3 per 10 K that Sharp et al. report and Broadfoot & Steindl give.
It cannot be extrapolated to the temperatures of the flood, and it is not used here.
The unit of μ is not stated in Shah (2017), and the original paper was not obtained.

### Check against measurements at 30 °C: Shah (2017)

Shah measured final molasses from Maidstone mill at 30 °C (Tables 3-4 and 3-6):

| Sample | Brix [%] | Apparent purity [%] | n | K [Pa sⁿ] | B&S K, DS = Brix | B&S K, DS = Brix − 3 |
|---|---|---|---|---|---|---|
| 20161108am | 73.85 | 40.66 | 0.75 | 4.75 | 2.7 | 1.1 |
| 20161108pm | 80.65 | 34.79 | 0.83 | 9.82 | 52 | 13 |
| 20161109am | 80.80 | 34.93 | 0.77 | 17.90 | 55 | 14 |
| 20161109pm | 81.00 | 34.84 | 0.80 | 12.97 | 61 | 15 |
| 20161110 | 81.95 | 35.06 | 0.78 | 29.56 | 101 | 23 |

The last two columns insert Brix for DS and apparent purity for true purity.
They are a sensitivity check, not a calibration; the Brix–DS conversion of these samples is unknown.

- **Brix in place of DS.** The correlation overpredicts the four samples near 81 Brix by a factor of 3–6.
- **DS 3 units below Brix.** It falls within a factor of 1.4 of them.
- **Where it fails.** The 74 Brix sample does not fit either way.
- **Lesson.** The absolute level from the correlation is only as good as the DS that goes into it.

Moved to 10 °C with B = 8.5 × 10³ K (factor 7.2) and to γ̇ = 10 s⁻¹ (factor 10^(n−1)), the four samples near 81 Brix give 48–129 Pa s at 10 °C.

### Viscosity for the solver

| Source | μ at 10 °C [Pa s] | μ at 20 °C [Pa s] |
|---|---|---|
| Broadfoot & Steindl, DS 76–80 %, P 35–40 %, γ̇ = 10 s⁻¹ | 20–206 | 8.5–68 |
| Broadfoot & Steindl, DS 78 %, P 40 %, γ̇ = 10 s⁻¹ (matches Sharp et al.'s factor of 3) | 54 | 21 |
| Shah (2017), ~81 Brix, moved from 30 °C with B = 8.5e3 K | 48–129 | — |
| Sharp et al. (2016), slides, Exp 2, 1.5 s⁻¹ (found on 2026-12-11) | 3.7 | — |
| Former placeholder (μ0 = 5 Pa s at 20 °C, B = 1.0e4 K) | 17 | 5 |

A central estimate is μ ≈ 55 Pa s at 10 °C, equivalent to μ0 ≈ 20 Pa s at T0 = 20 °C with B = 8.5 × 10³ K.
The uncertainty is about a factor of 3 either way, because the solids content of the 1919 molasses is unknown.
This estimate predates the slides of Sharp et al., whose sample is far thinner; which of the two is closer to the 1919 molasses is not known.

## Density

Rouillard (1985) correlated the density of pure sucrose solutions; Rackemann (2005, eq. 2.2) applies it to molasses ("The density of molasses solutions can be evaluated using equation 2.2"):

```math
\rho = 938.8 + 6.298\,Bx - 0.8365\,T
\qquad [\mathrm{kg/m^3},\ Bx\ \text{in}\ \%,\ T\ \text{in}\ ^\circ\mathrm{C}]
```

| Brix [%] | 0 °C | 10 °C | 20 °C |
|---|---|---|---|
| 75 | 1411 | 1403 | 1394 |
| 79.5 | 1440 | 1431 | 1423 |
| 85 | 1474 | 1466 | 1457 |

Wikipedia gives "about 1.4 metric tons per cubic meter".
The thermal expansion, −0.84 kg/m³/K, is about 0.06 %/K; the solver's constant density is consistent with that.

## Specific heat

Rackemann (2005, eq. 2.4) gives the correlation of Janovskii & Archangelskii (1928), modified by Rouillard (1985) for molasses, as cp = a + b·T with a = 4186.8 − DS (0.0297 − 4.6 × 10⁻⁵ P) and b = 7.5 × 10⁻⁵ DS, in J/kg/K.
As printed, the formula is not dimensionally consistent: it gives about 4185 J/kg/K at any DS, which is water.
The coefficients are read here as kJ/kg/K:

```math
c_p = 4.1868 - DS\,(0.0297 - 4.6\times10^{-5}\,P) + 7.5\times10^{-5}\,DS\,T
\qquad [\mathrm{kJ/(kg\,K)}]
```

This reading is ours, and it was not checked against the original.
It agrees with an independent estimate within about 10 %.
Hugot (1972; Rackemann eq. 2.5) gives cp = 4186.8 (1 − 0.006 Bx) J/kg/K for a massecuite without crystals, i.e. 2177 J/kg/K at Bx 80.

| DS, P [%] | 0 °C | 10 °C | 20 °C |
|---|---|---|---|
| 78, 35 | 1996 | 2054 | 2113 |
| 80, 40 | 1958 | 2018 | 2078 |
| 85, 40 | 1819 | 1882 | 1946 |

## Thermal conductivity

Watson (1986) fitted data of Lyle (1950) for sugar solutions (Rackemann 2005, eq. 2.14):

```math
\kappa = 0.574 + 1.699\times10^{-3}\,T - 6.308\times10^{-6}\,T^{2} - 3.528\times10^{-3}\,Bx
\qquad [\mathrm{W/(m\,K)},\ T\ \text{in}\ ^\circ\mathrm{C}]
```

Bosworth (1941), as presented by Rouillard (1985), gives κ = A·DS + B for massecuite.
Here A = T (5.466 × 10⁻⁸ T − 1.176 × 10⁻⁵) − 3.024 × 10⁻³ and B = T (1.196 × 10⁻³ − 7.847 × 10⁻⁶ T) + 0.563 (Rackemann eqs. 2.15–2.17).

| Bx or DS [%] | Correlation | 0 °C | 10 °C | 20 °C |
|---|---|---|---|---|
| 78 | Watson | 0.299 | 0.315 | 0.330 |
| 78 | Bosworth | 0.327 | 0.330 | 0.331 |
| 80 | Watson | 0.292 | 0.308 | 0.323 |
| 80 | Bosworth | 0.321 | 0.323 | 0.325 |
| 85 | Watson | 0.274 | 0.290 | 0.306 |
| 85 | Bosworth | 0.306 | 0.308 | 0.309 |

Rackemann does not state the validity ranges of either correlation.

## Surface tension

Watson (1986) fitted data of Berger (1975) for sugar solutions (Rackemann 2005, eq. 2.18; the thesis prints the unit as N.m-2, which should be N/m):

```math
\sigma = 0.07575 - 1.4518\times10^{-4}\,T - 2.3922\times10^{-7}\,T^{2} + 1.10\times10^{-4}\,Bx
\qquad [\mathrm{N/m}]
```

It gives 0.081–0.085 N/m for Bx 78–85 at 0–20 °C.
Rackemann also cites Miller & Pike (1993): "Measurements of the surface tension of cane molasses are generally lower than the surface tension of distilled water", because the impurities include surface-active agents.
The two statements disagree, and no measurement on undiluted molasses was found.

It does not matter for this case.
The capillary length √(σ/ρg) is about 2.4 mm, and the Weber number ρU²L/σ of the flow is of order 10⁷ for L = 1 m.

## Derived numbers

At Bx 80, P 40 % and 20 °C:

| Quantity | Value |
|---|---|
| Thermal diffusivity κ/(ρCp) | 1.1 × 10⁻⁷ m²/s |
| Conductive penetration depth √(κt/ρCp) after 60 s | 2.5 mm |
| Prandtl number μCp/κ, μ = 10–60 Pa s | 6 × 10⁴ – 4 × 10⁵ |
| Kinematic viscosity μ/ρ, μ = 10–60 Pa s | 7 × 10⁻³ – 4 × 10⁻² m²/s |

With ρ = 1430 kg/m³ and U = 20 m/s, the Reynolds number ρUh/μ is:

- about 1.7 × 10⁴ (μ = 20 Pa s) and 6 × 10³ (μ = 55 Pa s) for the 12 m column, so the collapse stays inertia-dominated;
- about 700 and 260 for a 0.5 m layer, so the thin-layer stage is viscous.

## Values for Step 4

These values are in [`scripts/set_step.sh`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/ed1fc7dfc4d02d08e120491a110c1a723413210b/scripts/set_step.sh#L78-L108) since commit ed1fc7d.
The water steps (1–3) keep T0 = initial T = 293.15 K.

| Entry | Former placeholder | Value | Plausible range | Basis |
|---|---|---|---|---|
| Initial liquid T | 293.15 K | 283.15 K | — | Air plus ~5 °C (Sharp et al.); air max 6.1 °C on the day |
| T0 (`MOLASSES_T0`) | 293.15 K | 283.15 K | — | Equal to the initial temperature, so `mu0` is the viscosity at the start |
| μ0 at T0 = 283.15 K | 5.0 Pa s at 293.15 K | low 20, central 55, high 200 Pa s | 20–200 Pa s | Broadfoot & Steindl at γ̇ = 10 s⁻¹ and DS 76 / 78 / 80 %; Shah (2017) |
| `MOLASSES_B` | 1.0e4 K | 8.5e3 K | 7e3–1.2e4 K | Sharp et al.; Broadfoot & Steindl at DS 76–82 % |
| `MOLASSES_RHO` | 1400 kg/m³ | 1430 kg/m³ | 1400–1470 kg/m³ | Rouillard, Bx 75–85 at 10 °C |
| `MOLASSES_CP` | 2300 J/kg/K | 2050 J/kg/K | 1950–2200 J/kg/K | Janovskii & Archangelskii / Rouillard; Hugot |
| `MOLASSES_KAPPA` | 0.35 W/m/K | 0.31 W/m/K | 0.29–0.33 W/m/K | Watson; Bosworth |
| `MOLASSES_SIGMA` | 0.075 N/m | 0.075 N/m | below 0.072 to 0.085 N/m | No effect at this mesh |

Because μ0 is uncertain by a factor of about 3, Step 4 has three variants, selected with `MOLASSES_MU=low|central|high` (default `central`).
B and the other properties are the same in all three; B hardly matters until cooling is resolved.
At 20 °C the three variants correspond to about 7, 20 and 70 Pa s.

### Thinner variants

The three variants leave out the thin end of the measurements: Sharp et al.'s 3.7 Pa s and the lower part of their 6–30 Pa s.
Four thinner variants cover it since [PR #21](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/21) (merged on 2026-12-15).
Steps 4 and 5 and the real tank accept them; Steps 1–3 refuse them.
They are named `<month>-<source>` and answer two questions: how thin the January molasses could have been, and how thin it would be on a hot day.
The July values are taken at 31.4 °C, the start of the summer day of the cooling column: the air at 12:40 (26.4 °C, hourly normals of Boston Logan) plus 5 °C ([[Cooling column inputs|Cooling-column-inputs]]).

| Variant | μ0 [Pa s] | Basis |
|---|---|---|
| `jan-sharp-exp2` | 3.7 | Sharp et al. (2016), slides, Exp 2 at 10 °C and 1.5 s⁻¹, read off the plot (about 3.2 Pa s at 10 s⁻¹ with n = 0.93) |
| `jan-sharp-est` | 6 | Sharp et al. (2016), slides, the low end of their 6–30 Pa s for the molasses at the collapse; the slides do not give the basis of this range |
| `jul-bs78` | 8.0 | Broadfoot & Steindl at 31.4 °C with the inputs of `central` (DS 78 %, P 40 %, 10 s⁻¹); within Shah's (2017) measurements at 30 °C, 6.6–17.8 Pa s at 10 s⁻¹ near 81 Brix |
| `jul-andrade` | 6.7 | `central` (55 Pa s at 10 °C) moved to 31.4 °C with B = 8.5 × 10³ K; an extrapolation, since B is fitted at 0–10 °C (B from 7 × 10³ to 1.2 × 10⁴ K gives 9.7 to 2.8 Pa s) |

Only μ0 changes.
The July variants keep the January temperatures (liquid at 10 °C, air at 4 °C), so μ0 stays the viscosity at the start in every variant.
That suffices here: in the 600 s real-tank runs the thin variants cool by at most 0.008 K, so the starting viscosity sets the flow.
The values are in [`scripts/set_step.sh`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/scripts/set_step.sh#L142-L156) (comments) and [L164–L170](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/scripts/set_step.sh#L164-L170); `tests/test_viscosity_variants.py` checks the two July values against the Andrade law and the Broadfoot & Steindl correlation; the correlation is [`broadfoot_steindl_viscosity`](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/cooling/properties.py#L94) in `cooling/properties.py`, and a test reproduces the [table above](#broadfoot--steindl-1980-correlation) with it.
The runs and their results are in the README: [The real tank: thinner molasses](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-thinner-molasses) and [The real tank: escape distance (#16)](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#the-real-tank-escape-distance-16).

![Viscosity against temperature on a log scale: the three rheometer runs of Sharp et al. fall from 139 Pa s at −15 °C to 3.7 Pa s at 10 °C; the Broadfoot & Steindl curves for 76, 78 and 80 % dry substance pass through 20, 54 and 173 Pa s at 10 °C; Shah's four samples near 81 Brix lie at 6.6–17.8 Pa s at 30 °C; the estimate of Sharp et al. at the collapse, 6–30 Pa s, stands beside the axis, since it has no temperature; the seven variants of the runs lie at 10 °C between 3.7 and 200 Pa s](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/properties/viscosity-sources.svg)

*The sources of this page against temperature (left) and the seven variants the runs start from, all at 10 °C (right).
The open circles at 31.4 °C are the sources of the two July variants, which the runs apply at 10 °C.
Sharp et al. at 1.5 s⁻¹, read off their slides; their estimate at the collapse has no temperature, so it stands beside the temperature axis. The correlation and Shah's samples at 10 s⁻¹.
Copied from the README (`make readme-viscosity`, `cooling/viscosity_sources.py`).*

## Open points

- **Composition of the 1919 molasses.** No dry substance or purity was found for the Boston molasses. Trade statements such as a 79.5 Brix price basis were found only in secondary sources and were not verified.
- **Sharp et al. (2016) data.** Read off the plots of the slides; no table, no solids content and no paper were found. The three variants of Step 4 start at 20 Pa s and miss the lower part of their 6–30 Pa s; the [thinner variants](#thinner-variants) cover it since 2026-12-15.
- **Original papers not read.** Broadfoot & Steindl (1980), Rouillard & Koenig (1980), Rouillard (1985), Watson (1986), Hugot (1972) and Janovskii & Archangelskii (1928) were not obtained. Their formulas come from Rackemann (2005) and Shah (2017).
- **Inconsistent citations.** The two theses give different volumes for the same papers: Rackemann gives 7 and Shah 17 for Broadfoot & Steindl (1980), and Rackemann gives 24 and Shah 54 for Rouillard & Koenig (1980).
- **Other molasses data not used.**
  - Bhamidipati et al. (2011) measured blackstrap molasses with an ARES rheometer, but the paper is closed access and was not read.
  - Bofo et al. (2016) cover only 20–70 °Brix, below blackstrap.
- **Shear thinning.** The measurements at 30 °C show n ≈ 0.8, while Sharp et al. give n ≈ 0.93 and the APS press release calls the effect "extremely small" at flood temperatures. Entrained air could explain part of the difference; this is not resolved, and whether it matters over the hours after the flood is [#19](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/19).
- **Below 0 °C.** One Arrhenius constant underestimates the thickening, as Sharp et al. point out. This matters only for runs long enough to cool the liquid below freezing.
  The 1D cooling column is such a run: its January surfaces reach −5.1 °C in the base runs, so its viscosity ratios there are underestimated (README, [Cooling over hours](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/b74bdf4f373dc362bf5b451a4ec9930e65a1df23/README.md#cooling-over-hours-1d-column)).

## References

Event and temperature dependence:

- Sharp, N., Kennedy, J., & Rubinstein, S. (2016). *In a sea of sticky molasses: The physics of the Boston Molasses Flood.* 69th Annual Meeting of the APS Division of Fluid Dynamics, Portland, OR, abstract L27.00008. [Abstract](https://web.archive.org/web/20210224012110/http://meetings.aps.org/Meeting/DFD16/Session/L27.8) (archived copy, read in full; the current page <https://meetings-archive.aps.org/dfd/2016/l27/8> truncates it). [Slides](https://www.dropbox.com/s/soi8dqlzfmd1q0q/NSharp_APS2016_Molasses.pptx?dl=0), linked from [Sharp's CV](http://nicolesharp.com/about/cvresume/) (read in full)
- American Physical Society (2016). *Molasses Creates a Stick Situation [sic]: Physics Meets History in Study of the Boston Molasses Flood of 1919.* Press release, 21 November 2016. [PDF](https://higherlogicdownload.s3.amazonaws.com/APS/22d184d0-d6d2-4493-97da-847d341d3d82/UploadedImages/Documents/Molasses-Creates-a-Stick-Situation.pdf) (read in full)
- Fishwick, T. (2018). A sticky problem – new light shone on Boston's great molasses spillage. *Loss Prevention Bulletin*, 264, 24–28. IChemE. [PDF](https://www.icheme.org/media/7207/lpb264_pg24.pdf) (read in full)
- NOAA Regional Climate Centers, Applied Climate Information System (ACIS). Daily maximum, minimum and mean temperature of the threaded record "Boston Area" (`BOSthr`), 10–17 January 1919, queried on 2026-11-27 from <https://data.rcc-acis.org/StnData>. Threaded records (ThreadEx) are maintained by the Northeast Regional Climate Center. No terms-of-use or citation page could be read on rcc-acis.org.
- Wikipedia contributors. *Great Molasses Flood.* Revision 1386271640. <https://en.wikipedia.org/w/index.php?title=Great_Molasses_Flood&oldid=1386271640> (secondary; used for the volume in gallons, the density and the wave speed in mph)

Molasses properties:

- Rackemann, D. W. (2005). *Evaluation of circulation and heat transfer in calandria tubes of crystallisation vacuum pans.* Masters (Research) thesis, James Cook University. <https://researchonline.jcu.edu.au/1322/> (section 2.4 read)
- Shah, S. (2017). *An investigation into the viscosity of C-massecuite using a pipeline viscometer.* MSc Eng thesis, University of KwaZulu-Natal. <http://hdl.handle.net/10413/18480> (sections 2.9 and 3.9 read)
- Broadfoot, R., & Steindl, R. J. (1980). Solubility–crystallisation characteristics of Queensland molasses. *Proc. Int. Soc. Sugar Cane Technol.*, 17, 2557–2581. (not read; cited through Rackemann and Shah)
- Rouillard, E. E. A., & Koenig, M. F. S. (1980). The viscosity of molasses and massecuite. *Proc. S. Afr. Sugar Technol. Ass.*, 54, 89–92. (not read; cited through Shah)
- Rouillard, E. E. A. (1985). *A study of boiling parameters under conditions of laminar non-Newtonian flow with particular reference to massecuite boiling.* PhD thesis, University of Natal. (not read; density, specific heat and the Bosworth conductivity, through Rackemann)
- Janovskii, V. V., & Archangelskii, P. A. (1928). *Sachar. Prom.*, 2, 614. (not read; through Rackemann)
- Hugot, E. (1972). *Handbook of Cane Sugar Engineering* (2nd ed.). Elsevier. (not read; through Rackemann)
- Watson, L. J. (1986). *Heat transfer performance in evaporators – Part 1. Theory and mechanisms.* SRI Technical Report No. 191. (not read; conductivity and surface tension, through Rackemann)
- Miller, K. F., & Pike, D. M. (1993). Surface active properties of cane molasses. *Proc. Aust. Soc. Sugar Cane Technol.*, 15, 208–213. (not read; through Rackemann)
- Bofo, D. C. S., Cabral, R. A. F., Andrietta, S. R., & Telis-Romero, J. (2016). Rheological behavior of molasses for application in industry. *Environ. Prog. Sustain. Energy*, 35, 1545–1552. doi:10.1002/ep.12378 (abstract read)
- Bhamidipati, K. L., Didari, S., Bedell, P., & Harris, T. A. L. (2011). Wetting phenomena during processing of high-viscosity shear-thinning fluid. *J. Non-Newtonian Fluid Mech.*, 166, 723–733. doi:10.1016/j.jnnfm.2011.03.009 (closed access; not read)
