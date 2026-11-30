# Disk Shadow Viewer

**Shadows cast by a misaligned inner disk.** Change the inclination of an inner disk and watch its shadows move across the scattering surface of an outer disk. The viewer starts with an HD 100453 example and includes an eccentric outer disk extension.

## Quick start

Download [disk-shadow.html](./disk-shadow.html) and open it in a browser with WebGL enabled. The viewer runs locally from this single file, without an installation, build step, or server.

For a first experiment, increase **Inner disk → Aspect ratio** to widen the shadows, then change **Position angle** to move them around the outer disk. Drag the plot to rotate it, scroll to zoom, and select **Reset to sky view** to return to north up and east left.

## Reading the plot

- **Red curves** mark the boundaries of the geometric shadow. Gray tones illustrate the surface shape; they do not predict observed scattered-light intensity.
- **The blue horizon** marks where the observer's line of sight is tangent to the outer scattering surface. Its location stays fixed on the model when you rotate the view. Use the visible-region selector to isolate either side.
- **Outer disk height profile** plots the upper surface height against semimajor axis, both in au. The faint straight lines mark constant aspect ratios in increments of 0.1.
- **Display settings** control the grid, curves, disk basis vectors, and disk brightness. **Reset to defaults** restores the model parameters and sky view.

## Geometry

The star lies at the focus of the outer rings. At semimajor axis $A$ and outer-disk azimuth $\phi_{\rm o}$, the in-plane distance from the star is

$$
r = \frac{A(1-e^2)}{1+e\cos(\phi_{\rm o}-\varpi_{\rm o})}.
$$

The scattering surfaces extend from $R_{\rm e}$ to $R_{\rm out}$, with heights

$$
H(A) = \pm H_{\rm c}
\left(\frac{A^\alpha-R_{\rm e}^\alpha}{R_{\rm c}^\alpha-R_{\rm e}^\alpha}\right)^{\beta/\alpha}.
$$

The inner disk casts a shadow wherever a ray from the star to the outer surface falls within its half-opening angle, $\arctan(h_r)$, of the inner midplane. The inner radius control labeled **Outer radius** sets the displayed size of the inner disk; its angular shadow width is set by $h_r$. Each disk has its own inclination, position angle, and in-plane azimuth. Position angles are measured east of north. Inclinations are signed, from −90° to +90°.

## Exporting figures and movies

**PDF.** Select **3D plot only** for a figure at the current viewing angle, or **Full report** for an A4 page with the 3D view, height profile, and parameter values. Click **Save PDF**.

**Parameter movie.** Add one range per parameter. Enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units. Both endpoints are included. Rows form nested loops: the bottom row runs fastest, and the arrow buttons change their order.

For example, set inner inclination to 20°–40° in 10° increments in the first row, and inner position angle to 0°–90° in 30° increments in the second. The viewer cycles through four position angles at each of three inclinations, for 12 combinations.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. Use **Preview** to check the sequence and **Save movie** to record it. Video export requires browser support for canvas capture and MediaRecorder. The output is WebM or MP4, depending on the available encoder. The viewer restores the original parameters after playback or cancellation.

## Author and reference

Created by **Ryuta Orihara** (email: roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://arxiv.org/abs/2505.06044).
