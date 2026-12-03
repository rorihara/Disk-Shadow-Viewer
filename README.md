# Disk Shadow Viewer

<img src="./disk-shadow-3d.png" alt="Disk shadow 3D view" width="250" align="right">

**Shadows cast by a misaligned inner disk**

Adjust the disk orientations, the outer disk's ring geometry and height profile, and the inner disk's thickness. The outer disk can use eccentric rings with the star at a focus or circular rings whose center is shifted from the star. The 3D view shows the resulting shadow boundaries and horizon as you change each parameter.

Rotate the view to inspect the geometry, export a PDF figure, or save the model data as an NPZ file for further plotting in Python. Parameter movies let you see how the shadows change across a chosen range. The viewer illustrates a geometric model; it does not fit observations.

## Quick start
Download [disk-shadow-viewer-v0_3_0.html](https://github.com/user-attachments/files/35793871/disk-shadow-viewer-v0_3_0.html) and open it in a WebGL-enabled browser. The viewer runs locally from this single file: no installation, build step, or server is required.

Drag the 3D view to rotate it, scroll to zoom, and select **Reset to sky view** to return to the observer's view. The display scale and scale bar stay fixed when you adjust disk parameters; zooming changes the scale. **Display settings** control the radial and azimuthal grid, the red shadow boundaries, the blue horizon, basis vectors, and surface brightness. **Far-side transparency** changes the appearance of the disk beyond the local horizon; it is a display setting, not an optical-depth parameter. The **Outer disk height profile** plots the upper surface height against the ring label $`A`$.

The inner disk orientation can be specified either by its inclination and position angle (**Sky orientation**) or by its misalignment and rotation-axis angles relative to the outer disk (**Relative to outer disk**). **Reset to defaults** restores the initial parameter values.

In the **Outer disk** settings, **Ring geometry** offers **Eccentric rings · star at focus** and **Circular rings · shifted center**. In the latter mode, set the center offset toward celestial north and east; the viewer determines its line-of-sight component so that the star lies in the outer disk midplane.

## Model

The star is at the origin. The model determines which points on the outer disk's scattering surface lie in the shadow of the misaligned inner disk. Red curves mark the geometric shadow boundaries. The blue horizon is the locus where the observer's line of sight is tangent to the scattering surface.

### Disk coordinates and relative orientation

Each disk has an orthonormal basis. The unit vector $`\mathbf{l}`$ follows the line of nodes in the sky plane, $`\mathbf{m}`$ lies perpendicular to it in the disk plane, and $`\mathbf{n}=\mathbf{l}\times\mathbf{m}`$ is the disk normal. Subscripts $`\mathrm{i}`$ and $`\mathrm{o}`$ identify the inner and outer disks. Their azimuths, $`\phi_{\mathrm{i}}`$ and $`\phi_{\mathrm{o}}`$, are measured in their respective disk planes from $`\mathbf{l}`$ toward $`\mathbf{m}`$.

In **Relative to outer disk** mode, $`\Delta`$ is the misalignment angle and $`\gamma`$ is the rotation-axis angle measured in the outer disk plane from $`\mathbf{l}_{\mathrm{o}}`$ toward $`\mathbf{m}_{\mathrm{o}}`$. The rotation axis and resulting inner disk normal are

```math
\mathbf{k}=\cos\gamma\,\mathbf{l}_{\mathrm{o}}+\sin\gamma\,\mathbf{m}_{\mathrm{o}}
```

```math
\mathbf{n}_{\mathrm{i}}=\cos\Delta\,\mathbf{n}_{\mathrm{o}}+\sin\Delta\,(\mathbf{k}\times\mathbf{n}_{\mathrm{o}})
```

At $`\gamma=0^\circ`$, the rotation axis is $`\mathbf{l}_{\mathrm{o}}`$, and increasing $`\Delta`$ initially tips the normal toward $`-\mathbf{m}_{\mathrm{o}}`$. Reversing a disk normal describes the same plane. In **Sky orientation** mode, the angle between disk planes is therefore

```math
\Delta=\arccos\left|\mathbf{n}_{\mathrm{i}}\cdot\mathbf{n}_{\mathrm{o}}\right|,
\qquad 0^\circ\le\Delta\le90^\circ.
```

### Outer disk scattering surface

The viewer provides two outer-disk ring geometries. In **Eccentric rings · star at focus** mode, the elliptical rings share a focus at the star. Each ring has eccentricity $`e`$ and periapsis angle $`\varpi_{\mathrm{o}}`$. Semimajor axis $`A`$ selects a ring. Its in-plane distance from the star at azimuth $`\phi_{\mathrm{o}}`$ is $`R_{\mathrm{o}}`$:

```math
R_{\mathrm{o}}(A,\phi_{\mathrm{o}})=\frac{A(1-e^2)}{1+e\cos(\phi_{\mathrm{o}}-\varpi_{\mathrm{o}})}.
```

Here $`R_{\mathrm{o}}(A,\phi_{\mathrm{o}})`$ is a point's in-plane distance from the star, while $`R_{\mathrm{out}}`$ labels the outermost ring. The distance is $`A(1-e)`$ at periapsis and $`A(1+e)`$ at apoapsis. When $`e=0`$, the rings are circular and $`\varpi_{\mathrm{o}}`$ has no effect. Both $`\varpi_{\mathrm{o}}`$ and $`\gamma`$ use the outer disk's line of nodes as their zero direction.

In **Circular rings · shifted center** mode, each ring has $`R_{\mathrm{o}}=A`$ measured from a common geometric center $`\mathbf{c}_{\mathrm{o}}`$. The star remains at the origin. The center's north and east coordinates are adjustable; the line-of-sight coordinate is fixed by $`\mathbf{c}_{\mathrm{o}}\cdot\mathbf{n}_{\mathrm{o}}=0`$, keeping the star in the outer disk midplane. This centered-circle-plus-offset construction is the outer-disk geometry used by **Orihara & Momose (2025)**. The eccentric rings above are an extension in this viewer.

The upper and lower scattering-surface heights depend on the **semimajor axis** of each ring:

```math
H(A)=\pm H_{\mathrm{c}}\left(\frac{A^\alpha-R_{\mathrm{e}}^\alpha}{R_{\mathrm{c}}^\alpha-R_{\mathrm{e}}^\alpha}\right)^{\beta/\alpha},
\qquad R_{\mathrm{e}}\le A\le R_{\mathrm{out}}.
```

| Parameters | Meaning |
| --- | --- |
| $`R_{\mathrm{e}},R_{\mathrm{out}}`$ | Inner and outer ring labels: semimajor axes in eccentric mode, radii in circular mode. The two surfaces meet at $`H=0`$ along the inner rim. |
| $`R_{\mathrm{c}},H_{\mathrm{c}}`$ | Reference point of the height profile, with $`\lvert H(R_{\mathrm{c}})\rvert=H_{\mathrm{c}}`$. |
| $`\alpha,\beta`$ | Shape exponents. Near the inner rim, $`\lvert H\rvert\propto(A-R_{\mathrm{e}})^{\beta/\alpha}`$. For $`A\gg R_{\mathrm{e}}`$, the profile approaches $`\lvert H\rvert\propto A^\beta`$. |

The position of a point on the outer scattering surface is

```math
\mathbf{S}_{\mathrm{o}}=R_{\mathrm{o}}(A,\phi_{\mathrm{o}})
\bigl(\cos\phi_{\mathrm{o}}\,\mathbf{l}_{\mathrm{o}}+
\sin\phi_{\mathrm{o}}\,\mathbf{m}_{\mathrm{o}}\bigr)
+H(A)\,\mathbf{n}_{\mathrm{o}}+\mathbf{c}_{\mathrm{o}}.
```

The two modes differ in how the outer-disk rings are placed relative to the star. In **Eccentric rings · star at focus** mode, the star lies at a focus of each elliptical ring and $`\mathbf{c}_{\mathrm{o}}=\mathbf{0}`$. In **Circular rings · shifted center** mode, the rings are circular, $`R_{\mathrm{o}}=A`$, and their common center $`\mathbf{c}_{\mathrm{o}}`$ can be offset from the star.

Both modes use the same height profile $`H(A)`$, whose upper branch is shown in **Outer disk height profile**. In eccentric mode, changing $e$ leaves $`H(A)`$ unchanged but changes the distance $`R_{\mathrm{o}}`$ around each ring. This changes the angle at which the outer surface is seen from the star and can change the projected shadows.

### Inner disk and shadow boundaries

The inner disk is centered on the star and modeled with a constant aspect ratio $`h_r`$. Following Orihara & Momose (2025), $`\mathbf{S}_{\mathrm{i}}`$ describes the surface of the shadow cone: the directions of rays from the star that graze the inner disk, extended outward. The cone's two branches are

```math
\mathbf{S}_{\mathrm{i}}(r,\phi_{\mathrm{i}})=
r\bigl(\cos\phi_{\mathrm{i}}\,\mathbf{l}_{\mathrm{i}}+
\sin\phi_{\mathrm{i}}\,\mathbf{m}_{\mathrm{i}}\bigr)
\pm h_rr\,\mathbf{n}_{\mathrm{i}}.
```

Here $`r>0`$ is distance along the shadow cone in the inner disk plane, not the finite radius of the disk drawn in the viewer. The angle $`\phi_{\mathrm{i}}`$ is measured from $`\mathbf{l}_{\mathrm{i}}`$ toward $`\mathbf{m}_{\mathrm{i}}`$. The half-opening angle is $`\delta=\arctan(h_r)`$. The red curves are the intersections of this cone with the outer scattering surface:

```math
\mathbf{S}_{\mathrm{o}}-\mathbf{S}_{\mathrm{i}}=\mathbf{0}.
```

For the axisymmetric inner-disk model with height $`h_r r`$, the shadow boundary can equivalently be found without explicitly solving for $`r`$ and $`\phi_{\mathrm{i}}`$. Let $`\mathbf{u}=\mathbf{S}_{\mathrm{o}}/\lVert\mathbf{S}_{\mathrm{o}}\rVert`$ point from the star to the outer surface. The viewer marks a point as shadowed when

```math
\left|\mathbf{u}\cdot\mathbf{n}_{\mathrm{i}}\right|
\le\sin\delta=\frac{h_r}{\sqrt{1+h_r^2}}.
```

Equality gives the shadow boundary. At each outer-disk semimajor axis, the boundary azimuths are calculated from the real roots of a quartic equation in $`t=\tan(\phi_{\mathrm{o}}/2)`$. The inner disk orientation controls the direction of the shadow band; $`h_r`$ controls its angular width. The inner disk's Outer radius parameter, $`R_{\mathrm{i,out}}`$, only sets the size of the schematic disk shown in the 3D view. The shadow cone extends outward without a finite radius in this model, so changing $`R_{\mathrm{i,out}}`$ does not move the shadow boundaries.

### Horizon and viewing regions

Let $`\mathbf{N}`$ be the **local normal** to the outer scattering surface and $`\mathbf{e}_{\mathrm{obs}}`$ the direction toward the observer. The horizon satisfies

```math
\mathbf{N}\cdot\mathbf{e}_{\mathrm{obs}}=0.
```

The local normal varies across the curved surface, whereas $`\mathbf{n}_{\mathrm{o}}`$ is the fixed normal of the outer disk midplane. Changing the outer disk orientation or height profile can move the horizon. Changing only the inner disk orientation moves the shadow boundaries while the horizon stays fixed. Rotating the interactive view displays the same model curves from another angle.

The model treats the star as a point source when calculating geometric shadows, although the 3D view draws it as a small sphere for visibility. It does not calculate penumbrae or predict scattered-light intensity from a scattering phase function or optical-depth model.

## Exporting results

### PDF

Choose **3D plot only** to save the current view, or **Full report** for an A4 page with the view, outer disk height profile, and parameter values. Then select **Save PDF**.

### Parameter movies

Add a range for each parameter and enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units as appropriate. Both endpoints are included. The rows form nested loops: the bottom row changes fastest, and the arrow buttons change the loop order.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. The movie keeps the current viewing direction, display scale, and scale bar fixed. In **Circular rings · shifted center** mode, **Animation center** lets you keep either the inner disk and star or the outer disk center at the center of the view. In eccentric-ring mode, these centers coincide, so the option is unavailable.

Use **Preview** to inspect the sequence and **Save movie** to record it. Video export needs browser support for canvas capture and MediaRecorder; the output is WebM or MP4 according to the available encoder. The viewer restores the original parameters after playback or cancellation.

### NumPy

Use **Save NPZ** to export the model data for Python. You can use it to prepare your own publication figures as PDFs. See [plot_example.py](./plot_example.py) for plotting examples.

## Author and reference

Created by **Ryuta Orihara** (orihara.r.2163@m.isct.ac.jp, roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://scixplorer.org/abs/2025ApJ...986..215O/abstract).
