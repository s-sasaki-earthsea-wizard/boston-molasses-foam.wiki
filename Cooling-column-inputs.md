This page collects the inputs of the 1D cooling column of [#9](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/9) and where each one comes from: the time and the weather of the flood, the summer comparison day, the terms of the surface energy balance, the surface of the molasses, and the ground.
Why the column exists is recorded in [[ADR-0001|ADR-0001-Cooling-check-with-a-1D-column]].
This page records the survey; the values the column uses, decided in #9, are listed under [Values adopted for the column](#values-adopted-for-the-column).
The results of the runs are on [[Cooling column results|Cooling-column-results]].

The survey was done on 2026-11-28 with AI assistance.
Every number on this page was compared again with its source (scan, PDF text or data file) before it was written here; numbers computed here are marked as such.
Each reference at the end says whether it was read in full, read in part, or only cited through another source.

## In short

- **The tank collapsed in Eastern Standard Time.** In 1918 and 1919 daylight saving time ran from the last Sunday in March to the last Sunday in October (Standard Time Act 1918), and the newspapers of the day print the sunset in standard time.
- **"12:40" is not in the newspapers of the day.** The *Boston Daily Globe* of 16 January says "shortly after noon yesterday", the *Boston American* extra of 15 January "shortly after 1 o'clock"; 12:40 p.m. is the first alarm at fire headquarters in a 1965 account that gives no source.
- **The air cooled by about 7 °C from the afternoon to midnight.** A downtown thermometer read 44 °F (6.7 °C) at 3 p.m., 39 °F (3.9 °C) at 6 p.m., 34 °F (1.1 °C) at 9 p.m. and 31 °F (−0.6 °C) at midnight; the sun set at 16:35 EST.
- **Wind, clouds and humidity on the day were not found**, only monthly values: in January 1919 the wind averaged 10.7 mph at an anemometer 188 ft above ground, mostly from the west, and the mean cloudiness was 6.5 tenths.
- **The summer day uses the 1991–2020 hourly normals of Boston Logan** for 15 July: 79.3 °F at 12 LST and 79.8 °F at 13 LST, so about 26.4 °C at 12:40 EST.
- **The convective coefficient is the least certain surface term.** At a wind of 3 m/s the correlations below give 5.5–17 W/m²/K, some of them include radiation, and they refer the wind to different heights.
- **No measured emissivity or albedo of molasses was found.** Water emits 0.985 in the 8–14 µm band at nadir; a smooth liquid with the refractive index of 80 % sucrose solution reflects 3.9 % of the sun at normal incidence.
- **Commercial Street was paved with granite blocks on a concrete base**, relaid with grout joints between September 1918 and 2 January 1919, when the work stopped for the winter.
- **Granite conducts heat well**: its effusivity, about 2,200 J m⁻² K⁻¹ s⁻¹ᐟ², is more than twice that of the molasses (953).
- **The ground was probably near 0 °C at the surface.** At a modern site 105 km from Boston the daily soil temperature at 5 cm in mid-January has a median of 0.8 °C (5–95 %: −0.4 to 5.1 °C).

## Values adopted for the column

The first rows were decided in #9 on 2026-11-28; the rows marked "run condition" were set for the runs afterwards, within those decisions.
Where a range is given, the sensitivity runs vary the value over it, one input at a time.

| Input | Adopted | Basis |
|---|---|---|
| Molasses at the start, 15 January | 11.2 °C, fixed | The rule of the summer day, air at 12:40 + 5 °C: the air is 6.2 °C, interpolated between the Globe readings at noon (43 °F) and 3 p.m. (44 °F) |
| Molasses at the start, 15 July | 31.4 °C | Air at 12:40 LST from the hourly normals (26.4 °C) + 5 °C |
| Convection | Flat-plate forms with the length of the spill along the wind; McAdams only as an upper bound, never together with a second radiation term | [Why convection coefficients differ](Why-convection-coefficients-differ) |
| Long-wave radiation from the sky | Swinbank; Idso & Jackson, and Prata with the humidity of the day (70 % in January, dew point 61.4 °F in July), as checks | The first two need no humidity, which is not known for 15 January 1919 |
| Emissivity of the molasses | 0.95, varied from 0.93 to 0.98 | Water: 0.985 at nadir, lower at grazing angles |
| Solar albedo of the molasses | 0.07, varied from 0.04 to 0.10 | Fresnel reflectance of 80 % sucrose solution: 0.039 at normal incidence, 0.115 for the sun of 12:40 on 15 January |
| Ground | Granite blocks over concrete; uniform at the start: 1 °C in January, varied from −0.5 to 5 °C, and 24 °C in July, varied from 21 to 26 °C | Paving of Commercial Street in 1918; soil at 5 cm at Kingston, RI, in mid-January and mid-July |
| Convection form (run condition) | Clear et al. (2001) for a smooth surface over a fetch of 30 m, varied from 10 to 100 m; the bulk form (C_H = 2·10⁻³) as an alternative; McAdams as the upper bound | [Why convection coefficients differ](Why-convection-coefficients-differ#what-the-column-takes-from-this) |
| Wind (run condition) | 2 m/s at about 3 m above the street, varied from 1 to 4 m/s, both days | The January 1919 mean and the July normal both give about 1.8 m/s at 3 m on the town wind profile |
| Clouds (run condition) | Clear sky; 0.65 (the mean cloudiness of January 1919) as the alternative, both days, for the sky radiation and the sun | No observation of the day was found |
| Layers of the ground (run condition) | 0.15 m of granite over concrete, to 2 m below the surface, insulated there; all granite and all concrete as alternatives | The depth of the blocks is not known; heat reaches about 0.26 m into granite in 12 h |
| Air over the hours (run condition) | 15 January: the Globe readings, linear between them and held at 31 °F after midnight; 15 July: the hourly normals, linear | |

- The VOF runs of Steps 4 and 5 started the molasses at 10 °C; the column does not use that value.
  The July variants of the real tank, `jul-andrade` and `jul-bs78`, take μ₀ at 31.4 °C, the July start of the column, but keep the January temperatures ([[Molasses properties|Molasses-properties]]).

## Time of the collapse

| Source | Time | Kind |
|---|---|---|
| *Boston American*, 15 Jan 1919, Final Edition Extra, p. 1 | "The catastrophe occurred shortly after 1 o'clock when a large number of workmen employed in the City Yard were eating their lunch." | Newspaper of the day |
| *Boston American*, 15 Jan 1919, p. 2, col. 8 | "According to fire department officials, a large amount of [illegible] generated in the big receptacle, and at 1:10 exploded." | Newspaper of the day |
| *Boston Daily Globe*, 16 Jan 1919, p. 1 | "...stalking through North End Park and Commercial st shortly after noon yesterday." | Newspaper of the next morning |
| Mason, *Yankee*, January 1965 | "Up at fire headquarters, the first alarm came in at 12:40 p.m." | Later account; no source given |
| APS press release, 21 Nov 2016 | "shortly after 12:40 pm local time" | Later account |

The finding of the inquest is quoted in *Engineering News-Record* (see [Temperature of the molasses in the tank](#temperature-of-the-molasses-in-the-tank)); no record of the fire alarm, the full inquest report or the auditor's report of the later lawsuit was found online.

### Clock

- Standard Time Act of 19 March 1918, Sec. 3: "at two o'clock antemeridian of the last Sunday in March of each year the standard time of each zone shall be advanced one hour, and at two o'clock antemeridian of the last Sunday in October in each year the standard time of each zone shall, by the retarding of one hour, be returned to the mean astronomical time of the degree of longitude governing said zone".
  On 15 January 1919 Boston was therefore on Eastern Standard Time, UTC−5 (the first zone, 75° W).
- The Act of 20 August 1919 repealed Sec. 3 "effective on the last Sunday of October, 1919", so July 1919 was on daylight saving time.
  The summer comparison day of #9 uses standard time all the same.
- The *Boston American* of 15 January prints "Sun rises, 7:11; sets, 4:37."
  Computed here with the NOAA solar equations: sunrise 07:11 and sunset 16:35 EST; in the local mean time of Boston the same sunset would be 16:51.
  The newspapers print standard time.

## Weather of 15–16 January 1919

### Daily values

| Day (Jan 1919) | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|
| Maximum [°F] | 24 | 40 | 46 | 43 | 47 | 50 |
| Minimum [°F] | 2 | 16 | 35 | 29 | 28 | 35 |
| Precipitation [in] | 0.00 | 0.00 | T | 0.00 | 0.00 | T |
| Snow depth [in] | T | 0 | 0 | 0 | 0 | 0 |

From the ACIS threaded record "Boston Area" (T = trace).
The row "Boston" of *Climatological Data, New England Section*, January 1919, p. 6, gives the same maxima and minima for 12–17 January; on the 15th 43/29 °F (6.1/−1.7 °C), on the 16th 47/28 °F (8.3/−2.2 °C).

### Readings through the day of the flood

The *Boston Daily Globe* of 16 January, p. 1, "The Weather": "The Temperature Yesterday at Thompson's Spa".

| Time | 3 a.m. | 6 a.m. | 9 a.m. | Noon | 3 p.m. | 6 p.m. | 9 p.m. | Midnight |
|---|---|---|---|---|---|---|---|---|
| [°F] | 42 | 41 | 41 | 43 | 44 | 39 | 34 | 31 |
| [°C] | 5.6 | 5.0 | 5.0 | 6.1 | 6.7 | 3.9 | 1.1 | −0.6 |

- Thompson's Spa was a downtown restaurant; this is not an observation of the Weather Bureau, and the scan does not say where the thermometer hung.
  The 6 p.m. value is faint in the scan and reads 39.
- The *Boston American* of 15 January, printed the same afternoon, gives "Temperature at noon, 40." and "minimum, 39 at 11 a.m."; its thermometer is not named either.
- The lowest Globe reading of the 15th is 31 °F at midnight, while *Climatological Data* gives 29 °F as the minimum of the 15th; the thermometers differ, and *Climatological Data* does not state the day boundary for temperature (its footnote gives midnight to midnight for precipitation only).
- The Weather Bureau thermometer stood 115 ft above ground (*Monthly Weather Review*, Table I).

### Wind, clouds and humidity

No observation of the 15th was found.
The U.S. Weather Bureau daily weather maps of January to June 1919 are missing from the NOAA Central Library scans (a sheet reads "Observations Following this page are missing from the book 19190101-19190630").

Monthly values for Boston, January 1919 (*Monthly Weather Review* 47(1), Table I):

| Quantity | Value |
|---|---|
| Instrument heights above ground | barometer 125 ft, thermometer 115 ft, anemometer 188 ft |
| Mean temperature; departure from normal | 33.2 °F; +6.2 °F |
| Mean relative humidity | 70 % |
| Total wind movement; prevailing direction | 7,984 miles (10.7 mph, 4.8 m/s on average, computed here); west |
| Maximum wind | 40 mph from the northwest, on the 24th |
| Clear, partly cloudy, cloudy days | 6, 11, 14 |
| Average cloudiness | 6.5 tenths |
| Snowfall; snow on the ground at the end of the month | 4.1 in; 0.4 in |

The forecast printed by the *Boston American* on 15 January: "Boston and vicinity—Fair and colder tonight; Thursday fair; moderate west winds."

## Temperature of the molasses in the tank

No measurement of the temperature of the molasses on 15 January 1919 was found.
The rule "air + 5 °C" of the column follows the APS press release of 2016, quoted on [[Molasses properties|Molasses-properties]]: "At the time of the collapse, molasses stored in the tank was likely warmer than the surrounding air by about 5 degrees Celsius. A fresh shipment of molasses had arrived from the Caribbean to top off the tank only two days prior, and it hadn't fully cooled to Boston winter temperatures."
The release gives no source for this estimate.

*Engineering News-Record* of 13 February 1919, p. 353, reports the filling and the inquest:

> The tank was full, having been filled, for the first time in its history, two days before. It was 90 ft. in diameter by about 50 ft. high, and contained 48 ft. 10 in. of molasses when it burst. [...]
> No evidence was found to show that explosion or external violence brought about the failure, though the molasses in the tank was in a process of fermentation at the time.

The court found "that this tank was wholly insufficient in point of structural strength to handle its load" (same item).
None of the records of 1919 that were read gives the temperature of the molasses or says that the new molasses was warm.
The start at air + 5 °C therefore stays an assumption, shared by the runs of 15 January and 15 July.

## Summer comparison day, 15 July

#9 sets the summer day as: collapse at 12:40 Eastern Standard Time on 15 July, air from the climate normals of Boston, molasses 5 °C warmer than the air at 12:40.
The normals are the U.S. Climate Normals 1991–2020 for Boston Logan International Airport (USW00014739, 42.3606 N, 71.0106 W, 3.7 m).
The hourly normals are "provided in local standard time" (NCEI documentation), the same clock as the scenario.

Hourly normal temperature on 15 July [°F]:

| LST | 00 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [°F] | 70.6 | 70.0 | 69.5 | 69.0 | 68.5 | 68.4 | 69.8 | 71.9 | 74.1 | 76.0 | 77.5 | 78.6 |

| LST | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [°F] | 79.3 | 79.8 | 79.8 | 79.5 | 79.1 | 78.2 | 77.0 | 75.5 | 74.1 | 73.1 | 72.2 | 71.4 |

- Interpolated to 12:40 LST: 79.6 °F, 26.4 °C, so the molasses starts at 31.4 °C (computed here).
- Daily normals of 15 July: maximum 82.4, minimum 66.3, mean 74.4 °F.
- At 12 and 13 LST: dew point 61.5 and 61.3 °F; mean wind 12.0 and 12.5 mph; clouds clear / few / scattered / broken / overcast 5.2 / 17.7 / 33.4 / 22.8 / 20.9 % and 2.5 / 14.3 / 30.9 / 30.7 / 21.5 %.
  The cloud normals are missing (−9999) at 14, 15, 17, 18, 20 and 21 LST; no sunshine normals were found.
- Computed here: sunrise 04:20 and sunset 19:20 EST.
- Logan lies on the harbour, the 1919 station was downtown; the two records are not homogeneous.

## Surface energy balance

The column takes the heat lost by the surface as

q_out = h_c (T_s − T_a) + ε σ T_s⁴ − ε L↓ − (1 − α) S↓

with the convective coefficient h_c, the emissivity ε and albedo α of the molasses, the downward long-wave radiation L↓ and the global short-wave radiation S↓.

### Convection

| Correlation | h_c [W/m²/K], v in m/s | Notes | Source |
|---|---|---|---|
| McAdams (1954) | 3.8 v + 5.7 | "the effects of free convection and radiation may be included" (Duffie & Beckman 1980) | Kaplani & Kaplanis, Table 1, eq. 10 |
| Watmuff et al. (1977) | 3.0 v + 2.8 | | same, eq. 11 |
| Lunde (1980) | 2.9 v + 4.5 | | same, eq. 12 |
| Sharples & Charlesworth (1998) | 2.2 v + 8.3 (windward, 0°) … 1.3 v + 8.3 (leeward, 180°) | five wind directions, for a sloped roof | same, eqs. 13a–e |
| Sartori (2006), fully turbulent | 5.74 v^0.8 L^−0.2 | L = length of the surface in the wind direction [m] | same, eq. 16b |
| Bulk transfer | ρ c_p C_H M (T_sfc − T_air) | M and T_air at 10 m; C_H "in the range of 2x10⁻³ over smooth surfaces to 2x10⁻² over rough or forested surfaces", "not constant" | Stull, eqs. 3.34–3.35 |

Values at three wind speeds, computed here from the formulas above (bulk transfer with ρ c_p = 1.27 × 1005 J/m³/K and C_H = 2·10⁻³):

| Correlation | v = 1 m/s | 3 m/s | 5 m/s |
|---|---|---|---|
| McAdams | 9.5 | 17.1 | 24.7 |
| Watmuff et al. | 5.8 | 11.8 | 17.8 |
| Lunde | 7.4 | 13.2 | 19.0 |
| Sharples & Charlesworth, 0° / 180° | 10.5 / 9.6 | 14.9 / 12.2 | 19.3 / 14.8 |
| Sartori, L = 10 m / 100 m | 3.6 / 2.3 | 8.7 / 5.5 | 13.1 / 8.3 |
| Bulk transfer, C_H = 2·10⁻³ | 2.6 | 7.7 | 12.8 |

- The correlations were measured on plates and roofs of a few metres or less; the molasses covered tens of metres, beyond all of them.
  Sartori's form and the bulk form are the only ones that carry a length or a reference height.
- The wind is referred to different heights: 10 m (bulk), the local wind near the surface (others); the 1919 anemometer stood 188 ft (57 m) above ground on a downtown building.
- A coefficient that already contains radiation (McAdams) must not be combined with a separate radiation term.
- In calm air the free convection of a heated horizontal plate facing up gives Nu_L = 0.14 Ra_L^1/3 (1 + 0.0107 Pr)/(1 + 0.01 Pr) for Ra_L ≥ 10⁷ and 0.024 ≤ Pr ≤ 2000, independent of the length L; for a gas, the properties are taken at T_ref = T_w − 0.83 (T_w − T_∞) (Lienhard & Lienhard 2024, eqs. 8.35–8.36).

### Long-wave radiation from the sky

Clear-sky emissivity ε_clr, with L↓ = ε_clr σ T⁴ (screen-level air temperature T [K], vapour pressure e [kPa]), and the root-mean-square deviation against clear-sky measurements at all sites of Flerchinger et al. (2009, 2,157 days):

| Algorithm | Formula | RMSD [W/m²] |
|---|---|---|
| Swinbank (1963) | L_clr = 5.31·10⁻¹³ T⁶ | 31.3 |
| Idso & Jackson (1969) | ε_clr = 1 − 0.261 exp(−0.00077 (T − 273.16)²) | 31.0 |
| Brutsaert (1975) | ε_clr = 1.723 (e/T)^1/7 | 27.2 |
| Prata (1996) | ε_clr = 1 − (1 + w) exp(−(1.2 + 3w)^1/2), w = 465 e/T (see below) | 22.9 |

Cloud corrections with the cloud fraction c (Flerchinger et al. 2009, Table 2):

| Algorithm | Formula |
|---|---|
| Brutsaert (1982) | ε = (1 + 0.22 c) ε_clr |
| Unsworth & Monteith (1975) | ε = (1 − 0.84 c) ε_clr + 0.84 c |
| Crawford & Duchon (1999) | ε = (1 − s) + s ε_clr, with s from measured solar radiation |

- Flerchinger et al. print w = 4650 e/T with e in kPa and w in cm (Table 1, notes a and c); that coefficient gives w in mm.
  With 4650, air at 280 K and e = 0.69 kPa give an emissivity of 0.97, against 0.73–0.75 from Swinbank and Idso & Jackson; with 465 (w in cm) Prata gives 0.75 (computed here). Prata's paper itself was not read.
- Only Swinbank and Idso & Jackson need no humidity; for January 1919 only the monthly mean relative humidity (70 %) is known.
- Flerchinger et al. found that the Brutsaert algorithm underpredicted the clear-sky radiation at nearly all sites.
- Crawford & Duchon need measured solar radiation, which does not exist for 1919.

### Short-wave radiation

- Sun position: the NOAA "General Solar Position Calculations" (fractional year γ, equation of time, declination, hour angle; zenith 90.833° at sunrise and sunset).
  Computed here for Boston:

  | Day | Solar noon [EST] | Highest elevation | Elevation at 12:40 / 14:30 / 15:30 EST |
  |---|---|---|---|
  | 15 Jan 1919 | 11:53 | 26.4° | 25.4° / 16.8° / 9.1° |
  | 15 July | 11:50 | 69.3° | 66.8° / 50.8° / 40.0° |

- Clear-sky global horizontal irradiance, Haurwitz (1945): GHI = 1098 cos z exp(−0.057/cos z) [W/m²], with the zenith angle z (Reno et al. 2012, eq. 18, who find a 6.6 % RMSE for it).
- Clouds, Kasten & Czeplak (1980): S_t = S_clr (1 − b1 c^b2), with b1 = 0.75 and b2 = 3.4 from ten years of data at Hamburg (as given by Flerchinger et al. 2009, eq. 5).

## Surface of the molasses

No measured long-wave emissivity or solar albedo of molasses, sugar solutions or syrups was found.
The closest documented values:

- **Emissivity of water** (Niclòs et al. 2005), 8–14 µm: 0.985 at nadir (laboratory, Salisbury & D'Aria 1992, Table 1); at a wind of 5 m/s 0.986, 0.984, 0.978, 0.964 and 0.932 at 25, 35, 45, 55 and 65° from nadir (Table 4).
  The emissivity falls at grazing angles, so the hemispherical value lies below the nadir value.
- **Refractive index of 80 % sucrose solution** at 20 °C: n_D = 1.4901 (NBS Circular C440, Table 122).
  The Fresnel reflectance of a smooth surface with this index, computed here for unpolarised light, is 0.039 at normal incidence, 0.115 at a zenith angle of 64.5° (sun at 25.5°, near 12:40 on 15 January), 0.21 at 73° and 0.090 for diffuse light; water (n = 1.333) gives 0.020 and 0.066.
  This counts only the reflection at the surface, as if all light that enters the dark liquid were absorbed.
- **Paving for comparison:** "Conventional paving materials such as asphalt and concrete have solar reflectances of 5 to 40 percent" (US EPA, *Cool Pavements*, p. 5).

## Ground

### Surface of Commercial Street in January 1919

The Public Works Department of Boston, *Annual Report* 1918 (year ending 31 January 1919), pp. 151–152:

> Commercial street, from Hanover street to Prince street, is about 1,665 feet in length [...]. A contract to repave the surface of these streets with special cut, new granite paving blocks was awarded to Bernard E. Grant September 13, 1918. An order was issued by the Commissioner of Public Works to omit the furnishing of the special new blocks and to substitute the relaying of the existing blocks with grout joints. The contractor barred up and cleaned the old blocks and repaired the old concrete base. A new concrete base was laid where necessary. [...] Work was begun September 13, 1918, and suspended January 2, 1919. The work will be started again in the spring of 1919.

- The *Annual Report* 1919 lists the stretch as "granite block pavement relaid [...] (Unfinished work from 1918.)", 9,049 square yards.
- On Clinton Street, across Commercial Street, the 1918 report describes new granite paving blocks "on a 6-inch concrete base, grout joints".
- The 1918 report also records that the division lost seven horses "in January, by the disaster at the molasses tank in the North End district".
- The depth of the blocks on Commercial Street is not given, and whether the tank site itself lies on the repaved stretch was not checked against a map.

### Thermal properties

| Material | Value | Conditions | Source |
|---|---|---|---|
| Granite | diffusivity 1.6·10⁻⁶ m²/s, thermal inertia (effusivity) 2,177 J m⁻² K⁻¹ s⁻¹ᐟ²; hence k ≈ 2.75 W/m/K and ρc ≈ 1.72 MJ/m³/K (computed here) | room temperature; "low-precision values [...] for remote sensing use" | USGS OFR 88-441, Table 13 (after Janza 1975) |
| Clay soil, sandy soil, gravel, sandy gravel | diffusivity 0.5, 0.3, 0.8, 1.4 ·10⁻⁶ m²/s; effusivity 1,758, 1,005, 1,382, 2,093 J m⁻² K⁻¹ s⁻¹ᐟ² | same | same |
| Portland cement concrete, surface course, air-dry | k = 1.07, 1.23, 1.49 W/m/K | at 10, 4.5, −4 °C | Farouki 1981, Table 16 (after McGaw 1977) |
| Concrete with sand and gravel or stone aggregate, oven-dried | k = 0.75 Btu/(ft h °F) = 1.30 W/m/K; 140 lb/ft³ = 2,240 kg/m³ | | TM 5-852-6, Table 2-2 |
| Bituminous concrete, dry (for comparison) | k = 1.21–1.42 W/m/K | | Farouki 1981, p. 86 (after Moulton & Dubbe 1968) |

The units of USGS Table 13 are 10⁻³ cm²/s and 10⁻³ cal cm⁻² °C⁻¹ s⁻¹ᐟ²; the SI values were converted here.

### Initial temperature

No soil or pavement temperature measured in Boston in 1919 was found.
For a range, daily mean soil temperatures of the U.S. Climate Reference Network at Kingston, Rhode Island (two grass sites, RI Kingston 1 NW and 1 W, about 105 km south-southwest of Boston), 10–20 January and 10–20 July of 2011–2026, computed here from the daily01 files:

| Depth | January, median [°C] | January, 5–95 % [°C] | July, median [°C] | July, 5–95 % [°C] |
|---|---|---|---|---|
| Air (daily average) | 0.2 | −8.2 to 8.7 | 22.7 | 18.6 to 26.2 |
| 5 cm | 0.8 | −0.4 to 5.1 | 23.8 | 21.1 to 26.3 |
| 10 cm | 1.0 | −0.3 to 5.0 | 23.5 | 21.2 to 25.7 |
| 20 cm | 1.5 | 0.1 to 5.0 | 23.0 | 20.7 to 25.1 |
| 100 cm | 4.2 | 2.5 to 6.3 | 19.7 | 18.0 to 21.1 |

- The 5 cm temperature was below 0 °C on 26 % of these days.
- These are grass sites, often under snow, in today's climate; a cleared city street of 1919 with stone paving over a concrete base is a different surface.
- Within 12 h heat penetrates about √(a t) ≈ 0.26 m into granite (a = 1.6·10⁻⁶ m²/s, computed here), so the upper few decimetres matter most.
- A street warmed by the sun before the spill, warmer near its surface than below, is not modelled ([#10](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/10), open).

## Credits and licences

- The *Climatological Data*, the *Monthly Weather Review*, the Statutes at Large and the Public Works reports of the City of Boston (1918, 1919) are reproduced here only as short quotations.
  Works of the U.S. Government have no copyright protection (17 U.S.C. § 105); the city reports, the newspapers and *Engineering News-Record* of 1919 were published in the United States before 1931 and are in the public domain (Cornell University Library, *Copyright Term and the Public Domain*).
- U.S. Climate Normals, as requested by NCEI: Palecki, Michael; Durre, Imke; Applequist, Scott; Arguez, Anthony; Lawrimore, Jay (2021). U.S. Climate Normals 2020: U.S. Hourly Climate Normals (1991-2020). Boston Logan International Airport, USW00014739. NOAA National Centers for Environmental Information. Dataset. https://doi.org/10.25921/e3zh-ag77. Accessed 2026-11-28.
  The daily normals are cited in the same form with https://doi.org/10.25921/d3w1-ef83.
- U.S. Climate Reference Network, as requested by NCEI: Diamond, H. J., et al. (2013). U.S. Climate Reference Network after one decade of operations: status and assessment. *Bull. Amer. Meteor. Soc.*, 94, 489–498, doi:10.1175/BAMS-D-12-00170.1; for the soil data also Bell, J. E., et al. (2013). U.S. Climate Reference Network soil moisture and temperature observations. *J. Hydrometeorol.*, 14, 977–988, doi:10.1175/JHM-D-12-0146.1.
- Mason (1965), the APS press release and the journal articles are under copyright; they are quoted briefly and cited.
- This page reproduces no images.

## References

Primary records of 1919:

- *Boston American*, 15 January 1919, Final Edition Extra, p. 1 (lead article and "The Weather"). <https://archive.org/details/bostonamerican19190115> (p. 1 and p. 2, col. 8 read)
- *Boston Daily Globe*, 16 January 1919, p. 1 (lead paragraph and "The Weather"). <https://commons.wikimedia.org/wiki/File:TheBostonDailyGlobe-frontpage-1919-1-16.jpg> (the two passages read)
- U.S. Weather Bureau, *Climatological Data, New England Section*, January 1919, p. 6, "Daily Temperatures for January, 1919". <https://archive.org/details/climatologicalda3138unit>, page image <https://archive.org/download/climatologicalda3138unit/page/n11.jpg> (row "Boston", 12–17 January, read)
- *Engineering News-Record* 82(7), 13 February 1919, p. 353, "Bursting of Molasses Tank in Boston Charged to Bad Design". <https://archive.org/details/sim_enr_1919-02-13_82_7> (item read)
- U.S. Weather Bureau, *Monthly Weather Review* 47(1), January 1919, p. 54, Table I, Boston. <https://archive.org/details/sim_monthly-weather-review_1919-01_47_1> (row read)
- NOAA Regional Climate Centers, ACIS, threaded record "Boston Area" (BOSthr), 12–17 January 1919. <https://data.rcc-acis.org/StnData?sid=BOSthr&sdate=1919-01-12&edate=1919-01-17&elems=maxt,mint,pcpn,snow,snwd> (read)
- NOAA Central Library, U.S. Daily Weather Maps, 1919-01-01 to 1919-06-30 (placeholder sheet). <https://library.oarcloud.noaa.gov/docs.lib/htdocs/rescue/dwm/1919/19190101-19190630.pdf> (read)
- City of Boston, Public Works Department, *Annual Report* 1918 (City Document No. 26), pp. 151–152 and the paving division report. <https://archive.org/details/annualreportofpu1918bost> (passages read)
- City of Boston, Public Works Department, *Annual Report* 1919. <https://archive.org/details/annualreportofpu1919bost> (Commercial Street entry read)
- Standard Time Act, 40 Stat. 450–451 (19 March 1918). <https://www.govinfo.gov/content/pkg/STATUTE-40/pdf/STATUTE-40-Pg450-3.pdf> (read)
- Repeal of Sec. 3, 41 Stat. 280 (20 August 1919). <https://www.govinfo.gov/content/pkg/STATUTE-41/pdf/STATUTE-41-Pg280.pdf> (read)

Later accounts:

- Mason, J. (1965). The Molasses Flood of January 15, 1919. *Yankee*, January 1965; reprinted at <http://mail.boomeria.com/physicslectures/molasses.html> (read)
- American Physical Society (2016). *Molasses Creates a Stick Situation.* Press release, 21 November 2016 (read in full; see [[Molasses properties|Molasses-properties]])

Climate data:

- NCEI, U.S. Hourly Climate Normals (1991-2020), USW00014739, and the documentation "Normals_HLY_Documentation_1991-2020.pdf". <https://www.ncei.noaa.gov/data/normals-hourly/1991-2020/> (data file and documentation read)
- NCEI, U.S. Daily Climate Normals (1991-2020), USW00014739. <https://www.ncei.noaa.gov/data/normals-daily/1991-2020/access/USW00014739.csv> (read)
- NCEI, U.S. Climate Reference Network, daily01 files of RI Kingston 1 NW and 1 W, 2011–2026. <https://www.ncei.noaa.gov/pub/data/uscrn/products/daily01/> (read)

Surface energy balance:

- Flerchinger, G. N., Xaio, W., Marks, D., Sauer, T. J., & Yu, Q. (2009). Comparison of algorithms for incoming atmospheric long-wave radiation. *Water Resour. Res.*, 45, W03423. Accepted manuscript: <https://opus.lib.uts.edu.au/bitstream/10453/12351/1/2008006445OK.pdf> (Tables 1, 2 and 5, eq. 5 and the discussion of the clear-sky algorithms read)
- Kaplani, E., & Kaplanis, S. (2014). Thermal modelling and experimental assessment of the dependence of PV module temperature on wind velocity and direction, module orientation and inclination. *Solar Energy*, 107, 443–460. Accepted manuscript: <https://ueaeprints.uea.ac.uk/id/eprint/55094/1/EKaplani_SKaplanis_ThermalModel.pdf> (Table 1 read; the correlations are cited through it)
- Stull, R. (2015). *Meteorology for Scientists and Engineers*, 3rd ed., Chapter 3, Heat. <https://www.eoas.ubc.ca/books/Practical_Meteorology/mse3/Ch03-Heat.pdf> (eqs. 3.34–3.35 and text read)
- Lienhard, J. H. V, & Lienhard, J. H. IV (2024). *A Heat Transfer Textbook*, 6th ed. (version 6.00), §8.4. <https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf> (eqs. 8.35–8.36 read)
- NOAA Global Monitoring Laboratory. *General Solar Position Calculations.* <https://gml.noaa.gov/grad/solcalc/solareqns.PDF> (read)
- Reno, M. J., Hansen, C. W., & Stein, J. S. (2012). *Global Horizontal Irradiance Clear Sky Models: Implementation and Analysis.* Sandia National Laboratories, SAND2012-2389. <https://digital.library.unt.edu/ark:/67531/metadc831646/> (eq. 18 and the summary of results read)

Surface and ground:

- Niclòs, R., Valor, E., Caselles, V., Coll, C., & Sánchez, J. M. (2005). In situ angular measurements of thermal infrared sea surface emissivity — validation of models. *Remote Sens. Environ.*, 94, 83–93. Author copy: <https://pages.uv.es/777AQYj/NOVA/CAS/articulos/Niclos2005RSE_SSE.pdf> (Tables 1 and 4 read)
- Bates, F. J., et al. (1942). *Polarimetry, Saccharimetry and the Sugars.* NBS Circular C440, Table 122. <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular440.pdf> (the row for 80 % read)
- U.S. Environmental Protection Agency (2012). "Cool Pavements." In: *Reducing Urban Heat Islands: Compendium of Strategies.* Draft, p. 5. <https://19january2021snapshot.epa.gov/sites/static/files/2017-05/documents/reducing_urban_heat_islands_ch_5.pdf> (passage read)
- Robertson, E. C. (1988). *Thermal properties of rocks.* USGS Open-File Report 88-441, Table 13. <https://pubs.usgs.gov/of/1988/0441/report.pdf> (Table 13 read)
- Farouki, O. T. (1981). *Thermal properties of soils.* CRREL Monograph 81-1. Archived copy: <https://web.archive.org/web/20240226154449/https://apps.dtic.mil/sti/pdfs/ADA111734.pdf> (p. 86 and Table 16 read)
- Departments of the Army and the Air Force (1988). *Arctic and Subarctic Construction: Calculation Methods for Determination of Depths of Freeze and Thaw in Soils*, TM 5-852-6, Table 2-2. <https://www.wbdg.org/FFC/ARMYCOE/COETM/ARCHIVES/tm_5_852_6.pdf> (Table 2-2 read)

Licences:

- 17 U.S.C. § 105. <https://www.copyright.gov/title17/92chap1.html> (read)
- Cornell University Library. *Copyright Term and the Public Domain in the United States.* <https://guides.library.cornell.edu/copyright/publicdomain> (row "Before 1931" read)
- NCEI metadata of the hourly normals, "Cite as". <https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC01622/html> (read)
- NCEI, USCRN quality-controlled datasets, citation request. <https://www.ncei.noaa.gov/access/crn/qcdatasets.html> (read)
