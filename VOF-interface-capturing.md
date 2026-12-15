This page explains the terms behind the free-surface part of `interThermalFoam`: VOF, MULES, interface compression (`cAlpha`) and isoAdvector. It also records why the case uses `cAlpha 0.5`. It was written right after the surface-ripple investigation in [PR #1](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/pull/1), so that the reasoning is not lost.

**Status (2026-10-27, written for the water runs of Steps 1–2; notes on Steps 4–5 and the real tank added on 2026-12-15).**

Statements about OpenFOAM's behaviour were checked against the v2312 sources in the project's Docker image (`boston-molasses-foam/openfoam:v2312`). Source paths are relative to `/usr/lib/openfoam/openfoam2312`, so they can be checked again.

## In short

- **VOF** stores the liquid as a volume fraction α in each cell. The interface itself is never stored; it is wherever α changes from 0 to 1.
- **MULES** is the limiter that keeps α within [0, 1] while α is advected.
- **Interface compression** adds an artificial flux that sharpens the α step again after advection has smeared it. **`cAlpha`** sets how strong that flux is.
- With `cAlpha 1`, the thin, fast layer after the dam break grew ripples at the grid scale. They were a numerical artefact, so the case now uses `cAlpha 0.5`.
- **isoAdvector** is a geometric VOF method (solver `interIsoFoam`). It keeps the interface sharp without any compression term. It is the candidate long-term fix and has not been tried in this project yet.

## Glossary

| Term | Meaning | In this project |
|---|---|---|
| VOF (volume of fluid) | Represent two fluids by the liquid volume fraction in each cell | `alpha.water` |
| α (alpha) | Liquid volume fraction: 0 is air, 1 is liquid | `0.orig/alpha.water` |
| Interface cell | A cell with 0.01 ≤ α ≤ 0.99 (OpenFOAM's `nearInterface()`) | Used by `maxAlphaCo` |
| One-fluid formulation | One velocity, pressure and temperature field for both fluids, with α-averaged properties | `interThermalFoam` |
| Algebraic VOF | α is moved by a flux-limited transport equation; the interface is never reconstructed | Current solver (interFoam family) |
| Geometric VOF | The interface is reconstructed in each cell and moved geometrically | Not used yet |
| MULES | Multidimensional Universal Limiter for Explicit Solution: keeps α bounded | `MULESCorr yes`, `nLimiterIter 3` |
| Interface compression | An artificial flux along the interface normal that counteracts smearing | `div(phirb,alpha)` |
| `cAlpha` | Strength of the interface compression | `0.5` |
| `icAlpha`, `scAlpha` | Isotropic and shear variants of the compression (v2312) | Not set (0) |
| `maxAlphaCo` | Time-step limit from the Courant number of interface cells | `0.5` |
| isoAdvector | Geometric VOF scheme of Roenby et al. (2016) | Candidate |
| PLIC | Piecewise-linear interface calculation: one plane per interface cell | `plicRDF` scheme |

## VOF and the alpha field

VOF solves one transport equation for α, and the mixture properties are averaged by α:

```math
\frac{\partial \alpha}{\partial t} + \nabla\cdot(\alpha\,\mathbf{U}) = 0,
\qquad
\rho = \alpha\,\rho_\mathrm{l} + (1-\alpha)\,\rho_\mathrm{a},
\qquad
\mu = \alpha\,\mu_\mathrm{l} + (1-\alpha)\,\mu_\mathrm{a}
```

α is close to a step function that moves through the mesh. Moving a step with a finite-volume scheme fails in one of two ways:

- A bounded low-order scheme (upwind) smears the step over more and more cells.
- An unlimited high-order scheme overshoots and produces α < 0 or α > 1.

interFoam combines three pieces to avoid both:

1. a high-resolution flux (`vanLeer` in this case),
2. MULES, which bounds that flux, and
3. interface compression, which removes the smearing that is left.

This approach is called *algebraic* VOF. The interface is never drawn inside a cell; it is only implied by the α field.

## MULES

MULES is OpenFOAM's form of flux-corrected transport (Zalesak 1979). On each face f it blends two fluxes of α:

- a low-order flux (upwind), which is bounded but diffusive, and
- a high-order flux (here vanLeer plus the compression flux), which is sharp but can overshoot.

```math
F_f = F_f^{\mathrm{low}} + \lambda_f \left(F_f^{\mathrm{high}} - F_f^{\mathrm{low}}\right),
\qquad 0 \le \lambda_f \le 1
```

The limiter λ_f is chosen per face. No cell may leave the range set by its neighbours, nor the global bounds 0 and 1.

Small excursions remain, and they are normal. The run logs here show `Min(alpha.water)` ≈ −5e-5 and `Max(alpha.water)` ≈ 1 + 3e-5. Growth to 1e-3 or more would signal trouble.
In the reference runs of the README α stays within [−3.9·10⁻⁵, 1 + 4.3·10⁻⁵] (Steps 1–4) and [−6.1·10⁻⁶, 1 + 1.7·10⁻⁴] (Step 5); on 1 mm bottom cells at rest it reached 1.81 when the last pressure corrector stopped after 0 iterations (README, [Heat exchange with the ground: a layer at rest](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/blob/8ca04041452fd1d0114eaa7df8f3d462a8ab761c/README.md#heat-exchange-with-the-ground-a-layer-at-rest)).

The settings in this case are in `case/system/fvSolution` under `solvers/"alpha.water.*"`, except where noted:

| Key | Value | Meaning |
|---|---|---|
| `nAlphaCorr` | 2 | Passes over the α flux per time step. Each pass rebuilds the high-order flux from the latest α and limits it again |
| `nAlphaSubCycles` | 1 | Sub-steps for α inside one flow time step |
| `MULESCorr` | yes | Semi-implicit form: first solve an implicit, bounded upwind α equation, then add the limited high-order correction. More robust at large time steps than the fully explicit form |
| `nLimiterIter` | 3 | Iterations used to compute λ_f |
| `cAlpha` | 0.5 | Strength of the interface compression (next section) |
| `div(phi,alpha)` (fvSchemes) | `Gauss vanLeer` | High-order α flux |
| `div(phirb,alpha)` (fvSchemes) | `Gauss linear` | Interpolation used for the compression flux |
| `maxAlphaCo` (controlDict) | 0.5 | Courant limit evaluated in interface cells only |

Sources:

- `applications/solvers/multiphase/VoF/alphaEqn.H` (the α step that interThermalFoam includes)
- `src/finiteVolume/fvMatrices/solvers/MULES/` (`MULES` explicit, `CMULES` for `MULESCorr yes`)

Henry Weller, the author of MULES, has not published a paper on it. Márquez Damián (2013) describes it in detail.

## Interface compression and `cAlpha`

Even with MULES, the α step slowly spreads. Weller's fix adds a term that acts only where 0 < α < 1:

```math
\frac{\partial \alpha}{\partial t} + \nabla\cdot(\alpha\,\mathbf{U})
+ \nabla\cdot\big(\alpha(1-\alpha)\,\mathbf{U}_c\big) = 0
```

- **Direction.** U_c points along the interface normal n̂ = ∇α/|∇α|, into the liquid. The extra flux therefore moves liquid *up* its own gradient, which is anti-diffusion.
- **No physics.** The term has no physical counterpart; it exists only to cancel numerical diffusion.
- **Side effects.** It is in divergence form, so it conserves the liquid volume. It vanishes in cells that are purely liquid or purely air.

This is how v2312 builds it (`applications/solvers/multiphase/VoF/alphaEqn.H`):

```cpp
surfaceScalarField phic(mixture.cAlpha()*mag(phi/mesh.magSf()));
// ... optional icAlpha / scAlpha terms; phic = 0 on non-coupled boundary patches ...
surfaceScalarField phir(phic*mixture.nHatf());

alphaPhiUn =
    fvc::flux(phi, alpha1, alphaScheme)
  + fvc::flux(-fvc::flux(-phir, alpha2, alpharScheme), alpha1, alpharScheme);
```

On each face f this means:

- `phic` = cAlpha·|φ_f|/|S_f| is a speed: the flow speed *through the face*, scaled by cAlpha.
- `nHatf` = n̂_f·S_f is the interface normal projected on the face.
- The second flux is ≈ φ_r·α_l·α_a, which is the α(1 − α)U_c term above.

**The compression speed scales with the local flow speed, not with the speed of the interface.** In a fast flow, compression is strong even where the interface hardly moves. This is the key to the case study below.

| `cAlpha` | Effect |
|---|---|
| 0 | No compression; the interface smears (3–4 cells across the layer in this case) |
| 0.5 | Moderate compression; the value now used in this case |
| 1 | The usual value in tutorials |
| > 1 | Stronger sharpening, with more risk of artefacts |

Because compression is anti-diffusive, it sharpens whatever pattern α already has, including grid-scale noise. MULES limits this only by keeping α within [0, 1].

v2312 also offers two variants. Both are read in `src/finiteVolume/cfdTools/general/include/alphaControls.H`, default to 0 and are not used here:

- **`icAlpha`** (isotropic compression) blends the face-flux speed with the interpolated |U|. The compression then depends less on how the faces are oriented relative to the flow:

  phic = cAlpha·[(1 − icAlpha)·|φ_f|/|S_f| + icAlpha·|U|_f]

- **`scAlpha`** (shear compression) adds scAlpha·|d_f·sym(∇U)_f| to `phic`. Here d_f is the vector between the cell centres on either side of the face.

## Case study: surface ripples in the dam break

**Symptom.** With `cAlpha 1`, the layer downstream of the dam was thin (1–2 cells) and fast (~20 m/s). It developed bumps of 0.1–0.25 m that grew with time and moved at u − c, like gravity waves on the layer.

**Tests** (Step 2, 0–15 s). The ripple size is the largest deviation of the depth from its 10 m moving average. It is measured between x = 6 m and 10 m behind the front.

| Mesh | `cAlpha` | Max ripple at t = 5 / 8 / 12 s [m] | Wavelength | Interface cells per column | Mean depth profile |
|---|---|---|---|---|---|
| 0.5 m | 1 | 0.093 / 0.163 / 0.255, growing | 6–10 m (12–20 cells) | 1–2 | Reference |
| 0.5 m | 0.5 | 0.029 / 0.009 / 0.008, decaying | — | 2–3 | Same |
| 0.5 m | 0 | 0.014 / 0.003 / 0.001 | — | 3–4 | Same |
| 0.25 m | 1 | 0.107 / 0.165 / 0.173 | 2.4–2.8 m (~10 cells) | — | Same |

**What the tests show.**

- Weaker compression removes the ripples, and the mean flow (depth profile, front position) stays the same.
- A finer mesh does not remove them. The wavelength shrinks with the cells and stays at about 10–20 cells, so it does not converge to a physical value. Refining the mesh is not a fix.
- Two physical explanations are ruled out:
  - Kelvin–Helmholtz instability, held back by gravity, would need an air–water velocity difference of ~55–110 m/s for wavelengths of 2.5–10 m. The measured difference is ~10–13 m/s.
  - Roll waves need bottom friction, which is effectively absent in these runs.

**Likely mechanism.** This is an inference from the formula above. It fits all three tests, but no separate experiment isolated it.

- On the vertical faces, the flow speed through the face is u_x ≈ 20 m/s, and n̂_f·S_f is proportional to the surface slope.
- Wherever the surface tilts, a horizontal anti-diffusive flux of order cAlpha·u_x·slope moves liquid towards the crest.
- The crest grows and the trough shrinks, so grid-scale slope perturbations are amplified. They stop growing only where α reaches the [0, 1] bounds.

**Decision.** `cAlpha 0.5` became the case default in [commit 9ab33b2](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/commit/9ab33b2).

The price is a wider interface: 2–3 cells instead of 1–2. In a layer only 1–2 cells deep, the peak α inside the layer drops below 1. This is acceptable for the water baseline. Molasses on a bottom-refined mesh may need the sharper option below.

Step 5 and the real tank later ran on bottom-refined meshes with `cAlpha 0.5`.
There the problem was air trapped under the molasses, not the width of the interface; [#6](https://github.com/s-sasaki-earthsea-wizard/boston-molasses-foam/issues/6) was closed on 2026-12-13 as a known limitation, without a change of the solver ([[Air under the molasses|Air-under-the-molasses]]).

## isoAdvector (geometric VOF)

isoAdvector (Roenby, Bredmose & Jasak 2016) keeps the α field, but computes the α face fluxes geometrically instead of algebraically. In each time step, for every interface cell, it:

1. **Reconstructs** a surface inside the cell that cuts off exactly the cell's liquid volume.
2. **Advects** that surface with the local velocity over Δt. For each face it integrates, analytically in time, the liquid volume dV_f that crosses the face.
3. **Updates** α from those volumes, then bounds the small over- and undershoots that remain.

The liquid volume crossing each face follows from where the interface actually is. The interface therefore stays about one cell wide without any compression term, on any polyhedral mesh. `cAlpha` plays no part.

### Reconstruction schemes

Set with `reconstructionScheme` (default `isoAlpha`):

- **`isoAlpha`** — the surface is an isosurface of α interpolated to the cell vertices by inverse distance. The iso-value is chosen so that the cut matches the cell's α. This is the original 2016 method.
- **`plicRDF`** — a plane in each cell (PLIC). Its normal comes from a least-squares gradient of a reconstructed distance function, and is iterated with the previous step's normal as the first guess (Scheufler & Roenby 2019). It gives more accurate normals and curvature, at a higher cost.

### Keys and solver

The isoAdvector code (`src/transportModels/geometricVoF/`) reads these keys from the same `"alpha.water.*"` dictionary:

| Key | Default | Meaning |
|---|---|---|
| `reconstructionScheme` | `isoAlpha` | See above |
| `nAlphaBounds` | 3 | Passes of *conservative* bounding: liquid volume is redistributed on the faces of cells that over- or undershoot |
| `isoFaceTol` | 1e-8 | Tolerance when solving for the cut that matches a cell's α |
| `surfCellTol` | 1e-8 | Cells with surfCellTol < α < 1 − surfCellTol are treated as interface cells |
| `snapTol` | 0 (off) | Snap α to 0 or 1 within this distance; not conservative |
| `clip` | true | Clamp α to [0, 1] after bounding; not conservative |
| `tol`, `relTol`, `iterations` | 1e-6, 0.1, 5 | `plicRDF` only: convergence of the normal iteration |

In OpenFOAM v2312 the solver is `interIsoFoam` (`applications/solvers/multiphase/interIsoFoam`). Two details are easy to trip over:

- **Ignored keys.** Its `alphaControls.H` reads only `nAlphaSubCycles`, so `nAlphaCorr`, `MULESCorr` and `nLimiterIter` have no effect.
- **`cAlpha` is still required.** The mixture's `interfaceProperties` reads it with `get<scalar>("cAlpha")`, so the run stops if it is missing. Nothing in the isoAdvector path uses it.

### Porting it into interThermalFoam

This has not been done. It would take these steps:

- **Build.** Add `-I$(LIB_SRC)/transportModels/geometricVoF/lnInclude` and `-lgeometricVoF` to `Make/options`, using interIsoFoam's `Make/options` as the reference.
- **Create the advector.** Add `isoAdvection advector(alpha1, phi, U);` to `createFields.H`.
- **Replace the α step** with interIsoFoam's `alphaControls.H`, `alphaEqnSubCycle.H` and `alphaEqn.H`. The core is `advector.advect(Sp, Su)` followed by `rhoPhi = advector.getRhoPhi(rho1f, rho2f)`.
- **Leave `TEqn.H` as it is.** `getRhoPhi` returns (ρ_l − ρ_a)·dV_f/Δt + ρ_a·φ, the same form as the MULES mass flux. The liquid flux that `TEqn.H` rebuilds, (rhoPhi − ρ_a·φ)/(ρ_l − ρ_a), then becomes the geometric dV_f/Δt, and the heat flux stays consistent with the interface motion.
- **Update `fvSolution`.** Add the isoAdvector keys and keep `cAlpha`.
- **Verify.** Re-run Steps 1–4 and the ripple diagnostics above.

It is worth doing at either of two points:

- before the bottom-friction study, which has to tell physical roll waves apart from numerical ripples (with friction, Fr ≈ 4 > 2 allows roll waves), or
- when molasses needs a sharp, thin layer.

Neither has led to a port so far: with #6 the project decided on 2026-12-13 not to change the solver before the talk.

## One-fluid formulation and the mixture temperature

The VOF solvers use one fluid. There is one U and one p_rgh per cell and, in interThermalFoam, one T, with properties averaged by α. For heat this has a visible side effect.

- **Heat capacity.** ρCp of water (998.2 × 4182 J/m³/K) is about 3300 times that of air (1.27 × 1005 J/m³/K). In a cell with α = 0.01, the liquid trace still holds 97 % of the heat capacity, so the cell's temperature is the liquid's.
- **Warm plumes.** The air in such cells takes the liquid temperature. The air flow then carries that warmth into "plumes" above the surface, up to ~8 m in Step 2, although the air holds less than 0.1 % of the heat.
- **Consequence for the plots.** This is why the animation colours T only in liquid cells.

A two-temperature model would remove the effect. In this project it is a known artefact of the model, not a bug.

## References

- Hirt, C. W., & Nichols, B. D. (1981). Volume of fluid (VOF) method for the dynamics of free boundaries. *J. Comput. Phys.*, 39, 201–225.
- Zalesak, S. T. (1979). Fully multidimensional flux-corrected transport algorithms for fluids. *J. Comput. Phys.*, 31, 335–362.
- Márquez Damián, S. (2013). *An extended mixture model for the simultaneous treatment of short and long scale interfaces.* PhD thesis, Universidad Nacional del Litoral. It describes interFoam and MULES in detail.
- Deshpande, S. S., Anumolu, L., & Trujillo, M. F. (2012). Evaluating the performance of the two-phase flow solver interFoam. *Comput. Sci. Discov.*, 5, 014016.
- Roenby, J., Bredmose, H., & Jasak, H. (2016). A computational method for sharp interface advection. *R. Soc. Open Sci.*, 3, 160405. doi:10.1098/rsos.160405
- Roenby, J., Bredmose, H., & Jasak, H. (2019). IsoAdvector: Geometric VOF on general meshes. In *OpenFOAM®* (pp. 281–296). Springer, Cham.
- Scheufler, H., & Roenby, J. (2019). Accurate and efficient surface reconstruction from volume fraction data on general meshes. *J. Comput. Phys.* doi:10.1016/j.jcp.2019.01.009
