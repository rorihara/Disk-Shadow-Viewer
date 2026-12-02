# Disk Shadow Viewer

A browser-based viewer for shadows cast by a misaligned inner disk onto an outer disk. Adjust the disk geometry to preview the shadow boundaries and horizon from different viewing angles. The viewer evaluates a geometric model; it does not fit observations.

## Quick start

Open [disk-shadow-viewer.html](./disk-shadow-viewer.html) on GitHub, use **Download raw file** to save the HTML file, and open the downloaded file in a WebGL-enabled browser. The viewer runs locally from this single file: no installation, build step, or server is required.

Drag the 3D view to rotate it, scroll to zoom, and select **Reset to sky view** to return to the observer's view. **Display settings** control the radial and azimuthal grid, the red shadow boundaries, the blue horizon, basis vectors, and surface brightness. **Far-side transparency** changes the appearance of the disk beyond the local horizon; it is a display setting, not an optical-depth parameter. The **Outer disk height profile** plots the upper surface height against semimajor axis.

The inner disk orientation can be specified either by its inclination and position angle (**Sky orientation**) or by its misalignment and rotation-axis angles relative to the outer disk (**Relative to outer disk**). **Reset to defaults** restores the initial parameter values.

## Model

The star is at the origin. The model determines which points on the outer disk's scattering surface lie in the shadow of the misaligned inner disk. Red curves mark the geometric shadow boundaries. The blue horizon is the locus where the observer's line of sight is tangent to the scattering surface.

### Disk coordinates and relative orientation

Each disk has an orthonormal basis. The unit vector $`\mathbf{l}`$ follows the line of nodes in the sky plane, $`\mathbf{m}`$ lies perpendicular to it in the disk plane, and $`\mathbf{n}=\mathbf{l}\times\mathbf{m}`$ is the disk normal. Subscripts $`\mathrm{i}`$ and $`\mathrm{o}`$ identify the inner and outer disks. Their azimuths, $`\phi_{\mathrm{i}}`$ and $`\phi_{\mathrm{o}}`$, are measured in their respective disk planes from $`\mathbf{l}`$ toward $`\mathbf{m}`$.

In **Relative to outer disk** mode, $`\Delta`$ is the misalignment angle and $`\gamma`$ is the rotation-axis angle measured in the outer disk plane from $`\mathbf{l}_{\mathrm{o}}`$ toward $`\mathbf{m}_{\mathrm{o}}`$. The rotation axis and resulting inner disk normal are

```math
\mathbf{k}=\cos\gamma\,\mathbf{l}_{\mathrm{o}}+\sin\gamma\,\mathbf{m}_{\mathrm{o}}
```

```math
\mathbf{n}_{\mathrm{i}}^{*}=\cos\Delta\,\mathbf{n}_{\mathrm{o}}+\sin\Delta\,(\mathbf{k}\times\mathbf{n}_{\mathrm{o}})
```

At $`\gamma=0^\circ`$, the rotation axis is $`\mathbf{l}_{\mathrm{o}}`$, and increasing $`\Delta`$ initially tips the normal toward $`-\mathbf{m}_{\mathrm{o}}`$. Reversing a disk normal describes the same plane. In **Sky orientation** mode, the angle between disk planes is therefore

```math
\Delta=\arccos\left|\mathbf{n}_{\mathrm{i}}\cdot\mathbf{n}_{\mathrm{o}}\right|,
\qquad 0^\circ\le\Delta\le90^\circ.
```

### Outer disk scattering surface

The outer disk is built from elliptical rings sharing a focus at the star. Each ring has eccentricity $`e`$ and periapsis angle $`\varpi_{\mathrm{o}}`$. Semimajor axis $`A`$ selects a ring. Its in-plane distance from the star at azimuth $`\phi_{\mathrm{o}}`$ is

```math
r(A,\phi_{\mathrm{o}})=\frac{A(1-e^2)}{1+e\cos(\phi_{\mathrm{o}}-\varpi_{\mathrm{o}})}.
```

This distance is $`A(1-e)`$ at periapsis and $`A(1+e)`$ at apoapsis. When $`e=0`$, the rings are circular and $`\varpi_{\mathrm{o}}`$ has no effect. Both $`\varpi_{\mathrm{o}}`$ and $`\gamma`$ use the outer disk's line of nodes as their zero direction.

The upper and lower scattering-surface heights depend on the **semimajor axis** of each ring:

```math
H(A)=\pm H_{\mathrm{c}}\left(\frac{A^\alpha-R_{\mathrm{e}}^\alpha}{R_{\mathrm{c}}^\alpha-R_{\mathrm{e}}^\alpha}\right)^{\beta/\alpha},
\qquad R_{\mathrm{e}}\le A\le R_{\mathrm{out}}.
```

| Parameters | Meaning |
| --- | --- |
| $`R_{\mathrm{e}},R_{\mathrm{out}}`$ | Inner and outer semimajor axes. The two surfaces meet at $`H=0`$ along the inner rim. |
| $`R_{\mathrm{c}},H_{\mathrm{c}}`$ | Reference point of the height profile, with $`\lvert H(R_{\mathrm{c}})\rvert=H_{\mathrm{c}}`$. |
| $`\alpha,\beta`$ | Shape exponents. Near the inner rim, $`\lvert H\rvert\propto(A-R_{\mathrm{e}})^{\beta/\alpha}`$. For $`A\gg R_{\mathrm{e}}`$, the profile approaches $`\lvert H\rvert\propto A^\beta`$. |

The position of a point on the outer scattering surface is

```math
\mathbf{S}_{\mathrm{o}}=r(A,\phi_{\mathrm{o}})
\bigl(\cos\phi_{\mathrm{o}}\,\mathbf{l}_{\mathrm{o}}+
\sin\phi_{\mathrm{o}}\,\mathbf{m}_{\mathrm{o}}\bigr)
+H(A)\,\mathbf{n}_{\mathrm{o}}.
```

**Outer disk height profile** shows the upper branch of $`H(A)`$. Changing $`e`$ alone leaves that profile unchanged but changes $`r`$ around each ring. A fixed height can therefore subtend different angles at the star and alter the projected shadows.

### Inner disk and shadow boundaries

The inner disk is an opaque circular disk with constant aspect ratio $`h_r`$. Its upper and lower surfaces are

```math
\mathbf{S}_{\mathrm{i}}(R_{\mathrm{i}},\phi_{\mathrm{i}})=
R_{\mathrm{i}}\bigl(\cos\phi_{\mathrm{i}}\,\mathbf{l}_{\mathrm{i}}+
\sin\phi_{\mathrm{i}}\,\mathbf{m}_{\mathrm{i}}\bigr)
\pm h_rR_{\mathrm{i}}\,\mathbf{n}_{\mathrm{i}}.
```

Here $`R_{\mathrm{i}}`$ is the in-plane radius and $`\phi_{\mathrm{i}}`$ is measured from $`\mathbf{l}_{\mathrm{i}}`$ toward $`\mathbf{m}_{\mathrm{i}}`$. The half-opening angle is $`\delta=\arctan(h_r)`$.

Let $`\mathbf{u}=\mathbf{S}_{\mathrm{o}}/\lVert\mathbf{S}_{\mathrm{o}}\rVert`$ point from the star to the outer surface. A point lies in shadow when

```math
\left|\mathbf{u}\cdot\mathbf{n}_{\mathrm{i}}\right|
\le\sin\delta=\frac{h_r}{\sqrt{1+h_r^2}}.
```

Equality gives the red shadow boundaries. The inner disk orientation controls the direction of the shadow band; $`h_r`$ controls its angular width. **Inner disk → Outer radius** controls only the schematic disk drawn in the 3D view. At fixed $`h_r`$, changing that displayed radius does not move the shadow boundaries.

### Horizon and viewing regions

Let $`\mathbf{N}`$ be the **local normal** to the outer scattering surface and $`\mathbf{e}_{\mathrm{obs}}`$ the direction toward the observer. The horizon satisfies

```math
\mathbf{N}\cdot\mathbf{e}_{\mathrm{obs}}=0.
```

The local normal varies across the curved surface, whereas $`\mathbf{n}_{\mathrm{o}}`$ is the fixed normal of the outer disk midplane. Changing the outer disk orientation or height profile can move the horizon. Changing only the inner disk orientation moves the shadow boundaries while the horizon stays fixed. Rotating the interactive view displays the same model curves from another angle.

The star is a point source and the shadows are geometric. The model does not calculate penumbrae or predict scattered-light intensity from a scattering phase function or optical-depth model. The geometric shadow boundaries and horizon are the intended outputs for comparison with images.

## Exporting results

### PDF

Choose **3D plot only** to save the current view, or **Full report** for an A4 page with the view, outer disk height profile, and parameter values. Then select **Save PDF**.

### Parameter movies

Add a range for each parameter and enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units as appropriate. Both endpoints are included. The rows form nested loops: the bottom row changes fastest, and the arrow buttons change the loop order.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. Use **Preview** to inspect the sequence and **Save movie** to record it. Video export needs browser support for canvas capture and MediaRecorder; the output is WebM or MP4 according to the available encoder. The viewer restores the original parameters after playback or cancellation.

### NumPy geometry and sky-view images

**Save NPZ** exports surface coordinates and colors, shadow and horizon geometry, grid and boundary curves, projected sky-view images, coverage masks, and metadata. The 3D coordinates use the order **(north, east, line of sight toward the observer)** in au. The sky images have north up and east left. `metadata_json_utf8` records the parameters, image scale, and array descriptions. The uncompressed archive can be large.

For optional plotting in Python, export a fresh NPZ from this version of the HTML viewer (geometry format v26), place it beside [sky-image-with-grid.py](./sky-image-with-grid.py), name it `disk-shadow-geometry.npz`, and run:

```bash
python -m pip install numpy scipy matplotlib
python sky-image-with-grid.py
```

The script saves `disk-shadow.png` and `disk-shadow.pdf`. It uses the projected surface images as 2D arrays and the exported 3D curves for grid and boundary overlays. The background is transparent by default. To display an observation beneath the model, replace `BACKGROUND_IMAGE = None` in the script with, for example:

```python
BACKGROUND_IMAGE = plt.imread("observation.png")
```

Place `observation.png` beside the script. Its pixel scale and field of view must match the NPZ sky image; orient it with north up and east left. [sky-image-with-grid-example.py](./sky-image-with-grid-example.py) and [synthetic-observation.png](./synthetic-observation.png) provide a demonstration with a synthetic image. The example image can be regenerated with [make-test-observation.py](./make-test-observation.py), which also requires Pillow.

## Author and reference

Created by **Ryuta Orihara** (roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://arxiv.org/abs/2505.06044).
