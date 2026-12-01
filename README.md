# Disk Shadow Viewer
A browser-based tool for viewing shadows cast by a misaligned inner disk onto an outer disk. Adjust the disk geometry to see how the shadows and horizon appear from different viewing angles.

## Quick start
Download [disk-shadow-viewer.html](https://raw.githubusercontent.com/rorihara/Disk-Shadow-Viewer/main/disk-shadow-viewer.html) and open it in a browser with WebGL enabled. The viewer runs locally from this single file, without an installation, build step, or server.

## Model

The model places the star at the origin and determines which points on the outer disk's scattering surface lie in the shadow of a misaligned inner disk. The red curves mark the geometric shadow boundaries. The blue horizon marks where the observer's line of sight is tangent to the scattering surface.

### Disk coordinates and relative orientation

Each disk has an orthonormal basis. The unit vector $`\mathbf{l}`$ follows the line of nodes in the sky plane, $`\mathbf{m}`$ lies perpendicular to it in the disk plane, and $`\mathbf{n}=\mathbf{l}\times\mathbf{m}`$ is the disk normal. Subscripts $`\mathrm{i}`$ and $`\mathrm{o}`$ identify the inner and outer disks. Their azimuths, $`\phi_{\mathrm{i}}`$ and $`\phi_{\mathrm{o}}`$, are measured in their respective disk planes from $`\mathbf{l}`$ toward $`\mathbf{m}`$.

In **Relative to outer disk** mode, $`\Delta`$ is the misalignment angle and $`\gamma`$ is the rotation axis angle, measured in the outer disk plane from $`\mathbf{l}_{\mathrm{o}}`$ toward $`\mathbf{m}_{\mathrm{o}}`$. The rotation axis and resulting inner disk normal are

```math
\mathbf{k} = \cos\gamma\,\mathbf{l}_{\mathrm{o}} + \sin\gamma\,\mathbf{m}_{\mathrm{o}}
```

```math
\mathbf{n}_{\mathrm{i}}^{*} = \cos\Delta\,\mathbf{n}_{\mathrm{o}} + \sin\Delta\,(\mathbf{k}\times\mathbf{n}_{\mathrm{o}})
```

At $`\gamma=0^\circ`$, the rotation axis is $`\mathbf{l}_{\mathrm{o}}`$, and increasing $`\Delta`$ initially tips the normal toward $`-\mathbf{m}_{\mathrm{o}}`$. Reversing a disk normal describes the same plane. In **Sky orientation** mode, the angle between disk planes is therefore

```math
\Delta = \arccos\left|\mathbf{n}_{\mathrm{i}}\cdot\mathbf{n}_{\mathrm{o}}\right|
```

Its range is 0° to 90°.

### Outer disk scattering surface

The outer disk is built from elliptical rings with a shared focus at the star. All rings have eccentricity $`e`$ and periapsis angle $`\varpi_{\mathrm{o}}`$. Semimajor axis $`A`$ selects a ring. The in-plane distance from the star at azimuth $`\phi_{\mathrm{o}}`$ is

```math
r(A,\phi_{\mathrm{o}}) = \frac{A(1-e^2)}{1+e\cos(\phi_{\mathrm{o}}-\varpi_{\mathrm{o}})}
```

The distance is $`A(1-e)`$ at periapsis and $`A(1+e)`$ at apoapsis. When $`e=0`$, the rings are circular and $`\varpi_{\mathrm{o}}`$ has no effect. The periapsis angle is measured from the outer disk's line of nodes, which also defines the zero direction for $`\gamma`$.

The upper and lower scattering surface heights depend on the **semimajor axis** of each ring.

```math
H(A) = \pm H_{\mathrm{c}}\left(\frac{A^\alpha-R_{\mathrm{e}}^\alpha}{R_{\mathrm{c}}^\alpha-R_{\mathrm{e}}^\alpha}\right)^{\beta/\alpha},\qquad R_{\mathrm{e}}\le A\le R_{\mathrm{out}}
```

| Parameters | Meaning |
|---|---|
| $`R_{\mathrm{e}},R_{\mathrm{out}}`$ | Inner and outer semimajor axes. The two surfaces meet at $`H=0`$ along the inner rim. |
| $`R_{\mathrm{c}},H_{\mathrm{c}}`$ | Reference point for the height profile, with $`\lvert H(R_{\mathrm{c}})\rvert=H_{\mathrm{c}}`$. |
| $`\alpha,\beta`$ | Shape exponents. Close to the inner rim, $`\lvert H\rvert\propto(A-R_{\mathrm{e}})^{\beta/\alpha}`$. For $`A\gg R_{\mathrm{e}}`$, the profile approaches $`\lvert H\rvert\propto A^\beta`$. |

The position of a point on the scattering surface is

```math
\mathbf{S}_{\mathrm{o}} = r(A,\phi_{\mathrm{o}})\bigl(\cos\phi_{\mathrm{o}}\,\mathbf{l}_{\mathrm{o}}+\sin\phi_{\mathrm{o}}\,\mathbf{m}_{\mathrm{o}}\bigr)+H(A)\,\mathbf{n}_{\mathrm{o}}
```

**Outer disk height profile** shows the upper branch of $`H(A)`$. Changing $`e`$ alone leaves this height profile unchanged, while changing the distance $`r`$ around each ring. A fixed height can therefore have different elevation angles as viewed from the star, changing the projected shadow.

### Inner disk and shadow boundaries

The inner disk is an opaque circular disk with constant aspect ratio $`h_r`$. Its upper and lower surfaces are

```math
\mathbf{S}_{\mathrm{i}}(R_{\mathrm{i}},\phi_{\mathrm{i}})
= R_{\mathrm{i}}\bigl(\cos\phi_{\mathrm{i}}\,\mathbf{l}_{\mathrm{i}}
+\sin\phi_{\mathrm{i}}\,\mathbf{m}_{\mathrm{i}}\bigr)
\pm h_rR_{\mathrm{i}}\,\mathbf{n}_{\mathrm{i}}
```

Here $`R_{\mathrm{i}}`$ is the in-plane radius and $`\phi_{\mathrm{i}}`$ is measured from $`\mathbf{l}_{\mathrm{i}}`$ toward $`\mathbf{m}_{\mathrm{i}}`$. The disk's half-opening angle is $`\delta=\arctan(h_r)`$.

Let $`\mathbf{u}=\mathbf{S}_{\mathrm{o}}/\lVert\mathbf{S}_{\mathrm{o}}\rVert`$ point from the star to a point on the outer surface. A point lies in shadow when

```math
\left|\mathbf{u}\cdot\mathbf{n}_{\mathrm{i}}\right|\le\sin\delta=\frac{h_r}{\sqrt{1+h_r^2}}
```

The equality gives the red shadow boundaries. The inner disk's orientation controls the direction of the shadow band, and $`h_r`$ controls its angular width. **Inner disk → Outer radius** controls the size of the disk drawn in the 3D view. At fixed $`h_r`$, changing that displayed radius leaves the shadow boundaries unchanged.

### Horizon and viewing regions

Let $`\mathbf{N}`$ be the **local normal** to the outer scattering surface, and $`\mathbf{e}_{\mathrm{obs}}`$ the direction toward the observer. The horizon consists of points satisfying

```math
\mathbf{N}\cdot\mathbf{e}_{\mathrm{obs}}=0
```

The local surface normal $`\mathbf{N}`$ varies across the curved surface, while $`\mathbf{n}_{\mathrm{o}}`$ is the fixed normal of the outer disk midplane. Changing the outer disk orientation or height profile can move the horizon. Changing only the inner disk orientation moves the shadow boundaries while the horizon stays in place. Rotating the interactive view shows the same model curves from another angle.

The model uses a point-source star and computes geometric shadows. It does not calculate penumbrae or predict scattered-light intensity from a scattering phase function or optical-depth model. The positions and shapes of the shadow boundaries and horizon are the outputs intended for comparison with images.

## Exporting figures and movies

**PDF.** Select **3D plot only** for a figure at the current viewing angle, or **Full report** for an A4 page with the 3D view, height profile, and parameter values. Click **Save PDF**.

**Parameter movie.** Add one range per parameter. Enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units. Both endpoints are included. Rows form nested loops: the bottom row runs fastest, and the arrow buttons change their order.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. Use **Preview** to check the sequence and **Save movie** to record it. Video export requires browser support for canvas capture and MediaRecorder. The output is WebM or MP4, depending on the available encoder. The viewer restores the original parameters after playback or cancellation.

## Author and reference

Created by **Ryuta Orihara** (email: roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://arxiv.org/abs/2505.06044).
