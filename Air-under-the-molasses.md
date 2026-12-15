In the VOF runs a layer of air stays between the spreading molasses and the ground ([#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6)).
This page records why the air gets there, a wall condition that was tried against it, and what the air means for the fronts.
How much air there is in the Step 5 runs is on [[Spreading stage|Spreading-stage]].

**Status (2026-12-13).**
The cause is found.
The wall condition tried here is not a fix.
Decided: the runs keep the no-slip ground and a first cell of 50 mm, and the air stays as a known limitation; #6 is closed (see [Decision](#decision-2026-12-13)).

## In short

- **Cause.** The no-slip ground holds back the lowest row of cells at the front. The rows above overtake it and close over the air that is still in it.
- **The air then stays**, because air and molasses in one cell move with one velocity.
- **A finer mesh makes it worse in one respect.** With a first cell of 2 mm, a thin sheet of molasses shoots ahead of the body on a film of air. It is a numerical artefact.
- **A ground that only brakes the cells filled with molasses wets the ground** when the first cell is 0.05–0.1 m. With 2 mm the sheet is still there, and faster.
- **Effect on the front.** In the planar Step 5 runs with a wetted ground, the 0.25 m front at 60 s is 5–8 % shorter than with the no-slip ground on the same mesh. Part of this is molasses that leaves the body as spray, so the effect of the air alone is probably smaller.

## Why the air gets under the molasses

![Top: liquid fraction in the lowest 0.6 m behind the front at 5 s, with arrows of the velocity relative to the front: the lowest rows move backwards, the rows higher up move forwards near the front, and the lowest row holds about one third of molasses. Bottom: liquid fraction and speed of the first cell against the distance from the front; their combination (1 − u₁/U)(1 − a₁) stays between 0.40 and 0.56](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/air/toe.png)

*`case-step5-central` at 5 s (Step 5 mesh: first cell 0.5 m × 0.05 m), the run of [[Spreading stage|Spreading-stage]].
The distance is measured from the last column at least 0.1 m deep; its speed U is the mean over 4–6 s.
Made by [`images/air/air_figures.py`](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/air/air_figures.py) of this wiki.*

Seen from the front, the ground and the lowest row of cells run backwards, and the air ahead of the front flows into that row.
The molasses above it keeps up with the front or is faster, so it closes over the row before the row has filled.

If no air leaves the row, its flux through the row is the same at every distance behind the front:

(U − u₁)(1 − a₁) = constant,

with U the speed of the front, u₁ the speed of the first cell and a₁ its liquid fraction.
The runs follow this: at 5 and 8 s, (1 − u₁/U)(1 − a₁) stays between 0.40 and 0.56 from 1 to 50 m behind the front, while u₁/U falls from 0.5 to about 0.1.
Far behind the front u₁ is small, so the first cell keeps about half of its volume as air.
This confirms the hypothesis of #6.

**Why the air does not leave.**
VOF has one velocity per cell, so the air cannot slip past the molasses in the same cell.
A layer of air that is the same at all x is also in hydrostatic balance, and nothing pushes it sideways.

**Interface compression is not the cause.**
Without it (`cAlpha 0`) the air layer is as thick as before (first-cell liquid fraction 0.61 against 0.62, coarse mesh, 60 s).

## The wall condition that was tried

If the friction of the ground on part-filled cells is the cause, a ground that does not brake them should be wetted.
The test replaced the no-slip ground by one whose slip depends on the liquid fraction a₁ of the first cell:

f = a₁ⁿ, with f = 1 no slip and f = 0 no friction.

A larger n lets part-filled cells slip more freely.

There is a precedent in the simulation of mold filling: Karyofylli et al. (2019) write that no-slip walls "do not allow for the desired wetting", and use a Navier slip that changes with the distance to the interface.
Their slip law is not the one tested here.

<details>
<summary>The condition in OpenFOAM v2312 (in the cases only, not in the repository)</summary>

`0.orig/U`, patch `bottom`:

```c++
type            partialSlip;
valueFraction   uniform 0;
value           uniform (0 0 0);
```

`system/controlDict`, with n = 4:

```c++
functions
{
    wetWall
    {
        type            coded;
        libs            (utilityFunctionObjects);
        name            wetWall;
        executeControl  timeStep;
        writeControl    none;
        codeInclude
        #{
            #include "volFields.H"
            #include "partialSlipFvPatchFields.H"
        #};
        codeExecute
        #{
            // Wall friction only where the first cell is wet: f = alpha^n
            const volScalarField& a = mesh().lookupObject<volScalarField>("alpha.water");
            volVectorField& U = mesh().lookupObjectRef<volVectorField>("U");
            const label p = mesh().boundaryMesh().findPatchID("bottom");
            partialSlipFvPatchVectorField& b =
                refCast<partialSlipFvPatchVectorField>(U.boundaryFieldRef()[p]);
            scalarField a1(min(max(a.boundaryField()[p].patchInternalField()(),
                scalar(0)), scalar(1)));
            b.valueFraction() = pow(a1, scalar(4));
        #};
    }
}
```

</details>

## Result with a first cell of 0.1 m and 0.05 m

Step 5 geometry, central viscosity (55 Pa s), at 60 s.
The coarse mesh is `MESH_REFINE=0.5`, the fine one the Step 5 mesh.
The front is the last column at least 0.25 m or 0.1 m deep; a₁ is the median under the body.
The numbers on this page come from session scripts that are not in the repository.

| Ground | First cell [m] | a₁ | 0.25 m front [m] | 0.1 m front [m] | Liquid left in the domain |
|---|---|---|---|---|---|
| No-slip | 0.1 | 0.62 | 223.5 | 228.5 | 100.0 % |
| | 0.05 | 0.53 | 216.8 | 219.8 | 100.0 % |
| f = a₁⁴ | 0.1 | 0.94 | 205.5 | 208.5 | 99.2 % |
| | 0.05 | 0.88 | 205.8 | 269.2 | 99.6 % |
| f = a₁¹⁶ | 0.1 | 0.98 | 193.5 | 195.5 | 96.9 % |
| | 0.05 | 0.97 | 198.8 | 202.8 | 95.2 % |
| Frictionless (diagnosis only, at 30 s) | 0.1 | 1.00 | 355.5 | outlet | 77.0 % |

- The ground is wetted as expected, so the friction on part-filled cells is the cause of the air.
- The three 0.25 m fronts come closer to each other on the finer mesh. On the 0.05 m cell the wetted fronts are 5.1 % (n = 4) and 8.3 % (n = 16) shorter than the no-slip one.
- The condition has a price: thin, part-filled cells ahead of the front slip almost without friction.
  With n = 4 on the 0.05 m cell, 4.6 % of the molasses lies ahead of the 0.25 m front at 60 s, and the 0.1 m front means nothing.
  With n = 16, 4.8 % of the molasses has left the domain.
- A body with 5 % less molasses is shorter by itself: by about 3 % if Huppert's x ∝ A^{3/5} for a 2D current of area A holds.
  That would leave about 2–5 % for the wetting, the range that #6 estimated.
  This is a rough figure, because the current does not follow Huppert's law yet at 60 s.

## Result with a first cell of 2 mm

The real tank of [#15](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/15) was first meshed with a first cell of 2 mm (here at [commit e81e985](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/e81e985069d0dfa9f18a0ad24dcf7d9dd0b82f2f) or one with the same solver).
Since the decision below its default is 50 mm (`TANK_DY1`, [PR #17](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/17), merged on 2026-12-14).

![Liquid fraction in the lowest 0.4 m of three tank slices at 20 s. First cell 50 mm, no-slip: a blunt front at 230 m. First cell 2 mm, no-slip: the body ends at 212 m, and a separate sheet that does not touch the ground reaches 340 m. First cell 2 mm with the slip that depends on the liquid fraction: a continuous sheet above a film of air reaches the outlet at 400 m](https://raw.githubusercontent.com/wiki/s-sasaki-earthsea-wizard/boston-molasses-foam/images/air/sheet.png)

*2D slice of the real tank, central viscosity, 20 s: `case-tank-slice-central-dy50`, `case-tank-slice-central` and `case-exp6-tank-slice-wet4`.
The vertical scale is stretched.
Made by the same script.*

| 2D slice, central, at 20 s | a₁ | 0.25 m front [m] | 0.1 m front [m] | Liquid left at 30 s |
|---|---|---|---|---|
| First cell 50 mm, no-slip | 0.54 | 229.4 | 230.4 | 100.0 % |
| First cell 2 mm, no-slip | 0.07 | 211.1 | 322.3 | 95.7 % |
| First cell 2 mm, f = a₁⁴ | 0.24 | 302.5 | 371.6 | 87.6 % |

**The sheet is not physical.**
A 0.1 m film of 55 Pa s molasses on a no-slip ground loses its speed in about 4h²/(π²ν) = 0.1 s, within 1–2 m.
Here it runs at 12–18 m/s for more than 100 m.

**The wall condition cannot stop it.**
The sheet rides on 1–4 cm of air, many cells thick, and does not touch the cells at the ground.
Whatever the ground does to those cells, the molasses above does not feel it.
The condition even lets the body follow the sheet.

**Refining the first cell is not a fix either.**
The slower first row of a finer mesh lets in relatively more air: a₁ falls from 0.54 to 0.07.
The air under the body is thinner with 2 mm (0.8 cm against 2.4 cm at 60 s), but the cells at the ground are nearly pure air, so they lubricate more.

## Decision (2026-12-13)

Proposed on 2026-12-11 and decided on 2026-12-13.

1. **Keep the no-slip ground and a first cell of 50 mm** for the results of #15 and [#16](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/16), and state the air as a known limitation.
   The 2 mm first cell is not used for results, because of the false sheet.
2. **The size of the bias depends on the time and the front.**
   The 5–8 % above is for the planar Step 5 mesh, the central viscosity, the 0.25 m front and 60 s.
   It does not carry over to the distance of #16, which is set in the first seconds: at a reaction time of 1.5 s the 0.25 m front comes closest at 3.5–8.5 s in the seven 50 mm wedges (README, [The real tank: escape distance (#16)](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8ca04041452fd1d0114eaa7df8f3d462a8ab761c/README.md#the-real-tank-escape-distance-16)).
   At those times the wetted fronts of Step 5 scatter around the no-slip one:

   | 0.25 m front, wetted against no-slip (0.05 m first cell, central) | 3 s | 5 s | 8 s | 10 s | 60 s |
   |---|---|---|---|---|---|
   | f = a₁⁴ | 0 % | −3.5 % | −0.4 % | +1.5 % | −5.1 % |
   | f = a₁¹⁶ | 0 % | −5.2 % | −1.3 % | −5.3 % | −8.3 % |

   A few percent of the front is a larger part of the distance of #16, which is a difference of two large lengths.
   The definition of that distance uses the 0.25 m front, with the 0.1 m front as a range ([#16](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/16)).
3. **In the viscous stage of the wedge the bias is estimated, not run.**
   A slip length b = Δy₁ (1/a₁ − 1) raises the flux of a film of depth h by 1 + 3b/h, and the radial front moves as the flux to the power 1/8 (planar: 1/5).
   With the a₁ of the 50 mm wedges this gives 1.1 %, 2.6 % and 3.0 % at 60 s (low, central, high) and 0.9 % and 3.4 % at 600 s (central, high).
   It says nothing about the first 10 s.
4. **No heat exchange with the ground in the VOF runs** ([#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7)).
   Besides the air, a 50 mm cell cannot resolve the thermal layer (8 mm at 600 s): in the rest layer of [#7](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/7) it takes 9 % of the exact heat at 60 s and 28 % at 600 s.
   A finer cell brings the false sheet back.
   The cooling by the ground is computed separately, by the 1D column ([[ADR-0001|ADR-0001-Cooling-check-with-a-1D-column]]).
   The idea of 2026-12-11, taking the temperature of the lowest molasses for the exchange, is dropped.
5. **No change of the solver before the talk.** A fix would have to let the air escape or drain, which is a larger piece of work.

## Limits

- The 5–8 % are for the Step 5 geometry, the central viscosity, the 0.25 m front and 60 s only; neither the wedge of #15 nor the other viscosities were run with a wetted ground.
- The wetted runs are not a reference solution. They depend on n, and n was not calibrated.
- Some air entrainment at a front this fast may be real. The runs cannot tell: they do not resolve a thin air film or its break-up into bubbles.
- A thin film of molasses laid on the ground beforehand, isoAdvector and square cells near the ground, all listed in #6, were not tried.

## References

- Karyofylli, V., Wendling, L., Make, M., Hosters, N., & Behr, M. (2019). *Simplex space-time meshes in thermally coupled two-phase flow simulations of mold filling.* [arXiv:1903.08710](https://arxiv.org/abs/1903.08710) (the section on the boundary conditions was read: eqs. 11–14)
