This page explains why the correlations for the convective heat transfer coefficient h_c listed on [Cooling column inputs](Cooling-column-inputs#convection) differ by a factor of about three at the same wind speed, and what the cooling column of [#9](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/9) takes from that.
At 3 m/s they give 5.5 to 17 W/m²/K.

The page was written on 2026-11-28 with AI assistance.
Quotes were checked against the sources listed at the end.
Numbers marked "computed here" were computed with [`cooling/surface.py` at 4f2f058](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/4f2f058f53901146d3ae26cc1de61368a24e4b74/cooling/surface.py) or by hand from the formulas quoted.

## In short

- **The correlations were measured on different things.**
  McAdams' 5.7 + 3.8 v goes back to a heated copper plate of about 0.5 m in a wind tunnel (Jürges 1924), Sharples & Charlesworth to a plate of 0.9 × 1.8 m on a garage roof outdoors, and Clear et al. to flat roofs of 2,400–2,900 m².
- **McAdams' coefficient probably contains radiation.**
  Radiation is worth about 4.8 W/m²/K here (computed here), more than a quarter of McAdams' 17.1 at 3 m/s; the column treats radiation as a separate term.
- **A longer surface has a smaller mean coefficient.**
  From a plate of 0.5 m to a layer of 100 m the turbulent flat-plate coefficient falls by a factor of 2.9.
- **The wind was measured at different places**: at the centre of a wind tunnel, 1.5 m above a ridge, 3 m above a roof, or at 10 m.
  In a town the wind 3 m above the ground is about 0.3 of the 10 m wind of an open airport (computed here, from the EnergyPlus wind profile).
- **Natural convection is not small.**
  Without wind a surface 5 K warmer than the air still loses about 3 W/m²/K; over a spill of 100 m at 3 m/s natural and forced convection are of the same order.
- **Compared like with like the spread shrinks.**
  With radiation taken out and the wind at about 3 m above the street (2 m/s, 5 K warmer than the air), the forms give 5.9 to 8.8 W/m²/K, a factor of 1.5.
- **The column** uses Clear et al. for a smooth surface over a fetch of 30 m (10–100 m), the bulk form as an alternative, and McAdams only as an upper bound with its radiation not counted twice.

## The correlations side by side

| Correlation | h_c at 3 m/s [W/m²/K] | Surface | Wind speed taken | Radiation inside h_c |
|---|---|---|---|---|
| McAdams, 5.7 + 3.8 v | 17.1 | Jürges (1924): heated copper plate of about 0.5 m square, vertical, flush with the wall of a wind tunnel | At the centre of the tunnel | Probably (section 1) |
| Watmuff et al. (1977), 3.0 v + 2.8 | 11.8 | Jürges' data, "radiatively corrected" | As Jürges | Removed, by a method not stated |
| Lunde (1980), 2.9 v + 4.5 | 13.2 | Not found | Not found | Not found |
| Sharples & Charlesworth (1998), 2.2 v + 8.3 (wind at 0°) … 1.3 v + 8.3 (180°) | 14.9 … 12.2 | Aluminium plate of 0.89 × 1.81 m on the 35° roof of a garage, outdoors (Charlesworth 1986) | 6 m above the ground, 1.5 m above the ridge | Not checked |
| Sartori (2006), fully turbulent, 5.74 v^0.8 L^−0.2 | 8.7 (L = 10 m), 5.5 (L = 100 m) | Flat-plate theory with the length L | Free stream | No |
| Bulk transfer, ρ c_p C_H M, C_H = 2·10⁻³ | 7.7 (M = 3 m/s at 10 m) | Surface layer of the atmosphere over a smooth surface | 10 m | No |
| Clear et al. (2001), smooth surface, fetch 30 m | 8.3 (5 K warmer than the air) | Flat roofs of 2,370 and 2,940 m², outdoors | 3 m above the roof | No; the sky radiation is a separate term of their fit |

- Sharples & Charlesworth (1998) was not read; the surface and the wind are those of the full-scale study in Charlesworth's thesis (1986, vol. 2, pp. 163–185), whose Table 5.1 (p. 215) has the same coefficients.
- The values of the first four rows and of Sartori are those on the inputs page; Clear et al. is computed here.

## 1. Some coefficients contain radiation

Jürges' plate was "maintained at 324.6 K while air at, initially, 293.6 K was blown over the plate", and for V∞ < 5 m/s the smooth plate gave h = 4.0 V∞ + 5.6 (Charlesworth 1986, vol. 1, p. 47).
At V∞ = 0 natural convection theory gives 4.0 W/m²/K for that plate, and Jürges' fits give 5.6–6.2: "These values are some 40-50% higher than that theoretically predicted. The reason for these discrepancies could be that Jurges took no account of radiative exchange between his heated metal plate and the walls of the wind tunnel" (p. 48).
Mirsadeghi et al. (2013, p. 3) state that "the measurements underlying the hc,ext also included radiative heat transfer".
The EnergyPlus Engineering Reference (2026, p. 107) reads the large constant of McAdams differently, as "the natural convection portion of a total convection coefficient".

Watmuff et al. (1977) "suggest that radiatively corrected form of Jurges' equation 3.1 would be h = 3.0 V∞ + 2.8", but "this correlation should be treated with caution because Watmuff does not make clear his method of evaluating the radiative component in Jurges' experiment" (Charlesworth 1986, vol. 1, p. 49).
Radiation does not depend on the wind, so taking it out should lower only the constant; Watmuff's slope (3.0) also differs from Jürges' (4.0).

The radiation that such a coefficient may contain, linearised as 4 ε σ T³ with ε = 0.95 at the mean of 11.2 and 6.2 °C, is 4.8 W/m²/K (computed here).
The column computes the long-wave exchange of the surface separately, so a coefficient with radiation inside would count it twice.

## 2. The longer the surface, the smaller the mean coefficient

Air that passes over a warm surface takes up heat, so the layer of warmed air thickens downstream and the temperature gradient at the surface weakens.
The local coefficient h(x) therefore falls with the distance x from the leading edge, and the mean over a surface of length L falls with L.

For a flat plate the textbook forms are (Lienhard & Lienhard 2024):

- laminar: Nu_L = 0.664 Re_L^1/2 Pr^1/3 (eq. 6.68, p. 309), so h ∝ v^0.5 L^−0.5;
- turbulent, for gases: local Nu_x = 0.0296 Re_x^0.8 Pr^0.6 (eq. 6.112, p. 326), whose mean over a plate that is turbulent from the leading edge is Nu_L = 0.037 Re_L^0.8 Pr^0.6 (eq. 6.120 without its laminar and transition parts, p. 334), so h ∝ v^0.8 L^−0.2.

Sartori's forms on the inputs page are these two with the properties of air put in.
Computed here with the air properties of Lienhard's Table A.6 at 280 K (p. 755): 0.664 k Pr^1/3 ν^−1/2 = 3.95 and 0.037 k Pr^0.6 ν^−0.8 = 5.76, against Sartori's 3.83 and 5.74.

The fully turbulent form at 3 m/s, computed here:

| L [m] | 0.5 | 1 | 2 | 10 | 30 | 100 |
|---|---|---|---|---|---|---|
| h_c [W/m²/K] | 15.9 | 13.8 | 12.0 | 8.7 | 7.0 | 5.5 |

From a plate of 0.5 m to a spill of 100 m the mean coefficient falls by a factor of 2.9, with nothing else changed.

The measurements behind the linear correlations are on plates of this small size: Jürges' plate of about 0.5 m, Rowley's of 0.3 × 0.3 m (Charlesworth 1986, vol. 1, p. 49), and the 0.9 × 1.8 m plate of Sharples & Charlesworth.
Parmelee & Huebscher measured both sizes in one set-up: h = 3.1 V∞ + 14.2 for a 0.3 × 0.3 m surface and 2.4 V∞ + 9.6 for 0.3 × 1.2 m, "i.e. the convection coefficient decreases the longer the heated surface" (Charlesworth 1986, vol. 1, p. 56).

## 3. Laminar or turbulent

Where the boundary layer turns turbulent depends on "the level of free-stream turbulence, the shape of the leading edge, the surface roughness, and the presence of acoustic or structural vibrations"; "Laminar flow can begin to break down when Re_x ≳ 30,000", while "For the conditions of a laboratory wind tunnel, transition often starts for Re_x between 2 × 10⁵ and 5 × 10⁵" (Lienhard & Lienhard 2024, p. 276).

- With Sartori's critical Reynolds number of 4·10⁵ (as used by Kaplani & Kaplanis 2014, p. 8), the laminar part ends at x_c = 1.9 m at 3 m/s (computed here, ν at 280 K).
  A plate of 1 m is then laminar all over, and Sartori's laminar form gives 6.6 W/m²/K instead of the 13.8 of the turbulent form: a factor of two from the regime alone.
- Outdoors the wind is gusty, and "most real systems undergo transition at a much lower Reynolds number" than a quiet wind tunnel (Lienhard & Lienhard 2024, p. 331).
  Test, Lessmann & Johary (1981) measured a plate of 1.22 × 0.81 m outdoors: "Quasi-local values of STRe were found to be 200 percent higher than wind tunnel values and 300 percent higher than analytical predictions. The disturbance intensity of the wind flow was in the range of 20 to 50 percent" (abstract).
- On the roofs of Clear et al. (2001, p. 19) the best fits for a roof warmer than the air "indicated that Re_x,c was below 1000": "for ∆T > 0 there is no laminar forced convection region", because natural convection already makes the air turbulent; "flat roofs of the size typical of most commercial buildings produced turbulence under almost all conditions" (p. 27).
- For the spill, tens of metres long and warmer than the air at first, the flow is turbulent over nearly all of its length.

## 4. The wind is measured at different places

The wind speed in each correlation is the one of its experiment: the centre of a wind tunnel (Jürges), 6 m above the ground and 1.5 m above the ridge of the garage (Charlesworth 1986, vol. 2, p. 185), 3 m above the roof (Clear et al. 2001, p. 5), or 10 m for the bulk form (Stull 2015, p. 68).
Mirsadeghi et al. (2013, p. 3): "These definitions, which are based on the positions of the wind speed sensor, have a large impact on the model results", and "there is no consensus on the definition of reference wind speed".
Charlesworth (1986, vol. 2, p. 240) re-expressed his fits with the 10 m wind and found that "different, absolute, relationships between the convective heat transfer coefficient and the wind speed, may be obtained merely by measuring the wind speed at different heights or locations".
One building simulation program puts the 10 m weather-file wind straight into the correlation of McAdams, which "leads to hc,ext values about 3 to 4 times higher than those calculated by ESP-r" (Mirsadeghi et al. 2013, p. 4).

EnergyPlus converts the 10 m wind of a weather station in open country to the height z of a surface with a power law, V_z = V_met (δ_met/z_met)^α_met (z/δ)^α (Engineering Reference, eq. 3.84, p. 97), with α = 0.14, δ = 270 m for flat open country and α = 0.33, δ = 460 m for towns and cities (Table 3.4).
Computed here with these values:

- 3 m above the ground in a town, the wind is 0.30 of the 10 m wind in open country.
- The January 1919 mean of 4.8 m/s at the Weather Bureau anemometer, 57 m above ground on a downtown building, becomes 1.8 m/s at 3 m on the town profile.
- The July normal at Boston Logan of about 5.5 m/s (12.0–12.5 mph at 12 and 13 LST) becomes 1.7 m/s at 3 m in town.

## 5. With little wind, natural convection takes over

The constant terms of the linear correlations (2.8 to 8.3 W/m²/K) are what they give at zero wind.
A warm horizontal surface facing up loses heat by natural convection even in calm air: Nu_L = 0.14 Ra_L^1/3 (1 + 0.0107 Pr)/(1 + 0.01 Pr) for Ra_L ≥ 10⁷, with the properties of a gas at T_ref = T_w − 0.83 (T_w − T_∞) (Lienhard & Lienhard 2024, eqs. 8.35–8.36, pp. 435–436); "the choice of length scale L is immaterial" (p. 436).
Clear et al. (2001, p. 18) found the flat-plate value Nu = 0.15 Ra^1/3 on their roofs ("C is 1.03 ± 0.03; this is consistent with 1.0, which is the flat-plate value").

Computed here with Lienhard's form and β = 1/T_∞:

| Case | Surface / air [°C] | h_n [W/m²/K] |
|---|---|---|
| 15 January, start | 11.2 / 6.2 | 3.0 |
| 15 January, near midnight (example) | 2.0 / −0.6 | 2.5 |
| 15 July, start | 31.4 / 26.4 | 2.9 |
| Any day, 1 K warmer than the air | 6 / 5 | 1.8 |

With 0.15 Ra^1/3, as in the column, the first case gives 3.2 W/m²/K.

Which of the two drives the flow is told by Gr_L/Re_L² (Lienhard & Lienhard 2024, eq. 8.45, pp. 440–441): "When Gr_L/Re_L² is on the order of one, we have a mixed convection process. Both buoyant and forced flow contribute to heat transfer."
Computed here for a surface 5 K warmer than air at 6.2 °C (Gr_L/Re_L² = g β ΔT L / v²):

| L | v = 1 m/s | 3 m/s | 5 m/s |
|---|---|---|---|
| 10 m | 1.8 | 0.20 | 0.07 |
| 100 m | 18 | 2.0 | 0.70 |

How to combine the two parts: "there is little guidance in the literature on how to combine natural and forced convection in this case" (Clear et al. 2001, p. 17).
They fitted two forms to their roofs, a plain sum and a sum in which natural convection is damped by η = ln(1 + Gr_x/Re_x²) / (1 + ln(1 + Gr_x/Re_x²)) as the wind grows (eq. 4b); "Equation 4b provided better fits for 13 of the 17 monthly data sets".
Their final expression for a roof warmer than the air is h_x = η (k/L_n) 0.15 Ra_Ln^1/3 + R_f (k/x) 0.0296 Re_x^4/5 Pr^1/3 (Table 8, eq. 8a), with a roughness multiplier R_f of 1.00 for glass and 1.67 for their roofs (Table 7).
Over lakes, Guseva et al. (2023, p. 10) found the bulk transfer coefficients "at low wind speeds (0–2 m s⁻¹)" to be "systematically higher (up to a factor of 2–3) than their neutral counterparts", while stability "did not significantly affect" them above 3 m/s (p. 9).

## 6. The meteorological form

Meteorology writes the same flux with a bulk coefficient: F_H = C_H M (T_sfc − T_air), "M is the mean wind speed at 10 m, T_air is the air temperature at a height of 10 m"; C_H "is unfortunately not constant, but varies with surface conditions and turbulence intensity. It has a dimensionless value in the range of 2x10⁻³ over smooth surfaces to 2x10⁻² over rough or forested surfaces" (Stull 2015, eqs. 3.34–3.35, p. 68).
As a heat transfer coefficient, h_c = ρ c_p C_H M; with ρ c_p = 1.27 × 1005 J/m³/K and M = 3 m/s this is 7.7 W/m²/K for C_H = 2·10⁻³ and 77 W/m²/K for 2·10⁻² (computed here).
The molasses is a smooth liquid, so the column takes the smooth end.

## Like with like

Convection only, for a surface at 11.2 °C under air at 6.2 °C, with the wind given at about 3 m above the street (computed here; the bulk form takes the 10 m wind from the town profile, 1.49 times the 3 m wind; McAdams without its radiation is 5.7 + 3.8 v − 4.8):

| Wind at 3 m [m/s] | Clear et al., fetch 10 / 30 / 100 m | Bulk, C_H = 2·10⁻³ | McAdams without radiation | Watmuff et al. |
|---|---|---|---|---|
| 1 | 5.1 / 4.8 / 4.6 | 3.8 | 4.7 | 5.8 |
| 2 | 7.4 / 6.5 / 5.9 | 7.6 | 8.5 | 8.8 |
| 3 | 9.8 / 8.3 / 7.2 | 11.4 | 12.3 | 11.8 |
| 4 | 12.2 / 10.0 / 8.5 | 15.1 | 16.1 | 14.8 |

- Watmuff's and McAdams' wind is the free stream of a small wind tunnel, taken here as the wind at 3 m.
- At 2 m/s the forms span 5.9 to 8.8 W/m²/K; most of the factor of three on the inputs page came from radiation inside McAdams, the size of the plates, and the height of the wind.

## What the column takes from this

- **Base:** Clear et al. (2001), Table 8, averaged over the fetch, with R_f = 1.00 (a smooth liquid), turbulent from the upwind edge while the surface is warmer than the air and laminar up to Re_x = 5·10⁵ when it is colder, and natural convection damped by η.
  The forced part is the same turbulent flat-plate form as Sartori's; the fetch is 30 m, varied from 10 to 100 m.
- **Alternative:** the bulk form with C_H = 2·10⁻³ and the 10 m wind from the town profile.
- **Upper bound:** McAdams.
  Its coefficient is taken to include the radiation to surroundings at air temperature, so the column adds only the part of the long-wave loss beyond that, ε (σ T_a⁴ − L↓), and no second ε σ T_s⁴ term.
- **Wind:** 2 m/s at about 3 m above the street, varied from 1 to 4 m/s, for both days (1.8 and 1.7 m/s above).
  No wind of 15 January 1919 was found; the Boston American forecast "moderate west winds".

## References

- Blocken, B., Defraeye, T., Derome, D., & Carmeliet, J. (2009). High-resolution CFD simulations for forced convective heat transfer coefficients at the facade of a low-rise building. *Building and Environment*, 44(12), 2396–2412. doi:10.1016/j.buildenv.2009.04.004 (author preprint, §1 read; not quoted here)
- Charlesworth, P. S. (1986). *A full-scale and model study of convective heat transfer from roof mounted flat-plate solar collectors.* PhD thesis, Department of Building Science, University of Sheffield. Vol. 1 and 2. <https://etheses.whiterose.ac.uk/5993/> (vol. 1 pp. 47–49, 56; vol. 2 pp. 163–185, 215, 240 read)
- Clear, R. D., Gartland, L., & Winkelmann, F. C. (2001). *An Empirical Correlation for the Outside Convective Air Film Coefficient for Horizontal Roofs.* LBNL-47275, Lawrence Berkeley National Laboratory (read in full; the journal version, *Energy and Buildings* 35(8), 797–811, 2003, was not read)
- Guseva, S., et al. (2023). Bulk transfer coefficients estimated from eddy-covariance measurements over lakes and reservoirs. *J. Geophys. Res. Atmos.*, 128, e2022JD037219. doi:10.1029/2022JD037219, CC BY (abstract and §3.1 read)
- Kaplani, E., & Kaplanis, S. (2014). Thermal modelling and experimental assessment of the dependence of PV module temperature on wind velocity and direction, module orientation and inclination. *Solar Energy*, 107, 443–460. Accepted manuscript (Table 1 and pp. 3–8 read; Sartori, McAdams, Watmuff, Lunde and Sharples & Charlesworth are cited through it)
- Lienhard, J. H. V, & Lienhard, J. H. IV (2024). *A Heat Transfer Textbook*, 6th ed. (version 6.00). <https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf> (pp. 276, 309, 326, 331, 334, 435–436, 440–441 and Table A.6 read)
- Mirsadeghi, M., Cóstola, D., Blocken, B., & Hensen, J. L. M. (2013). Review of external convective heat transfer coefficient models in building energy simulation programs: Implementation and uncertainty. *Applied Thermal Engineering*, 56(1–2), 134–151. doi:10.1016/j.applthermaleng.2013.03.003. Accepted manuscript: <https://lirias.kuleuven.be/retrieve/328113> (read in full)
- Stull, R. (2015). *Meteorology for Scientists and Engineers*, 3rd ed., Chapter 3, Heat. <https://www.eoas.ubc.ca/books/Practical_Meteorology/mse3/Ch03-Heat.pdf> (p. 68 read)
- Test, F. L., Lessmann, R. C., & Johary, A. (1981). Heat transfer during wind flow over rectangular bodies in the natural environment. *J. Heat Transfer*, 103(2), 262–267. doi:10.1115/1.3244451 (abstract only)
- U.S. Department of Energy (2026). *EnergyPlus Version 26.2.0 Documentation: Engineering Reference*, §3.5.4–3.5.5 (pp. 97–108 read; short quotations only)

Cited through others and not read: Jürges (1924), McAdams (1954), Watmuff, Charters & Proctor (1977), Lunde (1980), Rowley et al. (1930), Parmelee & Huebscher, Sartori (2006), Sharples & Charlesworth (1998), Palyvos (2008).
