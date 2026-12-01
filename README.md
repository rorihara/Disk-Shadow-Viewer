# Disk Shadow Viewer
A browser-based tool for viewing shadows cast by a misaligned inner disk onto an outer disk. Adjust the disk geometry to see how the shadows and horizon appear from different viewing angles.

## Quick start
Download [disk-shadow-viewer.html](https://raw.githubusercontent.com/rorihara/Disk-Shadow-Viewer/main/disk-shadow-viewer.html) and open it in a browser with WebGL enabled. The viewer runs locally from this single file, without an installation, build step, or server.

## Model
The model places the star at the origin and determines which points on the outer disk’s scattering surface are shadowed by the inner disk. The red curves mark the boundaries of the shadow cast by stellar light. The blue curve, called the *horizon*, traces the points where the observer’s line of sight is tangent to the scattering surface.

### Disk coordinates and relative orientation
Each disk has an orthonormal basis. The unit vector $\mathbf{l}$ lies along the line of nodes in the sky plane, $\mathbf{m}$ lies perpendicular to $\mathbf{l}$ in the disk plane, and $\mathbf{n}=\mathbf{l}\times\mathbf{m}$ is the disk normal. Subscripts $\mathrm{i}$ and $\mathrm{o}$ denote the inner and outer disks. Each disk’s azimuth is measured from its own $\mathbf{l}$ toward its own $\mathbf{m}$, so $\phi_{\mathrm{i}}$ and $\phi_{\mathrm{o}}$ refer to different coordinate frames.

In **Relative to outer disk** mode, the misalignment angle $\Delta$ specifies the angle between the two disk planes. The axis angle $\gamma$ specifies the direction of the **rotation axis** in the outer disk plane, measured from $\mathbf{l}_{\mathrm{o}}$ toward $\mathbf{m}_{\mathrm{o}}$. The rotation axis and the resulting inner disk normal are

```math
\mathbf{k}
= \cos\gamma\,\mathbf{l}_{\mathrm{o}}
+ \sin\gamma\,\mathbf{m}_{\mathrm{o}}
```

```math
\mathbf{n}_{\mathrm{i}}^{*}
= \cos\Delta\,\mathbf{n}_{\mathrm{o}}
+ \sin\Delta\,(\mathbf{k}\times\mathbf{n}_{\mathrm{o}})
```

For example, when $\gamma=0^\circ$, the inner disk rotates about $\mathbf{l}_{\mathrm{o}}$. As $\Delta$ increases from zero, its normal tilts toward $-\mathbf{m}_{\mathrm{o}}$. Since reversing a disk normal describes the same plane, the misalignment angle in **Sky orientation** mode is calculated as $\Delta=\arccos\left|\mathbf{n}_{\mathrm{i}}\cdot\mathbf{n}_{\mathrm{o}}\right|$, in the range $0^\circ$ to $90^\circ$.

### Outer disk scattering surface

The outer disk consists of elliptical rings that share the star as a focus. All rings have the same eccentricity $e$ and periapsis angle $\varpi_{\mathrm{o}}$. The semimajor axis $A$ identifies a ring. At azimuth $\phi_{\mathrm{o}}$, the distance from the focus to that ring, measured in the disk plane, is

$$
r(A,\phi_{\mathrm{o}})
= \frac{A(1-e^2)}
       {1+e\cos(\phi_{\mathrm{o}}-\varpi_{\mathrm{o}})}.
$$

The radius is $A(1-e)$ at periapsis and $A(1+e)$ at apoapsis. When $e=0$, the ring is circular and changing $\varpi_{\mathrm{o}}$ has no effect. For an eccentric ring, $\varpi_{\mathrm{o}}$ sets the direction of periapsis relative to the line of nodes. The line of nodes remains the reference direction for $\gamma$.

The heights of the upper and lower scattering surfaces depend on the ring’s **semimajor axis** $A$:

$$
H(A)=\pm H_{\mathrm{c}}
\left(
\frac{A^\alpha-R_{\mathrm{e}}^\alpha}
     {R_{\mathrm{c}}^\alpha-R_{\mathrm{e}}^\alpha}
\right)^{\beta/\alpha},
\qquad R_{\mathrm{e}}\le A\le R_{\mathrm{out}}.
$$

| Parameters | Role in the model |
|---|---|
| $R_{\mathrm{e}}, R_{\mathrm{out}}$ | Semimajor axes of the inner rim and outer edge. The upper and lower surfaces meet at $H=0$ along the inner rim. |
| $R_{\mathrm{c}}, H_{\mathrm{c}}$ | Reference semimajor axis and height. The profile satisfies $\lvert H(R_{\mathrm{c}})\rvert=H_{\mathrm{c}}$. |
| $\alpha,\beta$ | Shape exponents. Just outside the inner rim, $\lvert H\rvert\propto(A-R_{\mathrm{e}})^{\beta/\alpha}$. For $A\gg R_{\mathrm{e}}$, the profile approaches $\lvert H\rvert\propto A^\beta$. |

The position vector of a point on the scattering surface is

$$
\mathbf{S}_{\mathrm{o}}
= r(A,\phi_{\mathrm{o}})
\left(
\cos\phi_{\mathrm{o}}\,\mathbf{l}_{\mathrm{o}}
+\sin\phi_{\mathrm{o}}\,\mathbf{m}_{\mathrm{o}}
\right)
+ H(A)\,\mathbf{n}_{\mathrm{o}}.
$$

The **Outer disk height profile** plot shows the upper branch of $H(A)$. Changing only the eccentricity leaves this plot unchanged but changes $r$ around each ring. Points at the same height can therefore have different elevation angles as seen from the star, which can change the shape of the shadow.

### Inner disk and shadow boundaries

The inner disk is modeled as an opaque disk with a constant aspect ratio $h_r$. At an in-plane radius $R_{\mathrm{i}}$, its upper and lower surfaces lie at heights $\pm h_r R_{\mathrm{i}}$, giving the disk a half-opening angle $\delta=\arctan(h_r)$.

For each point on the outer scattering surface, let $\mathbf{u}=\mathbf{S}_{\mathrm{o}}/\lVert\mathbf{S}_{\mathrm{o}}\rVert$ be the unit vector pointing from the star to that point. The quantity $\lvert\mathbf{u}\cdot\mathbf{n}_{\mathrm{i}}\rvert$ is the sine of the angle between the stellar ray and the inner disk midplane. A point lies in shadow when

$$
\lvert\mathbf{u}\cdot\mathbf{n}_{\mathrm{i}}\rvert
\le \sin\delta
= \frac{h_r}{\sqrt{1+h_r^2}}.
$$

Equality defines the red shadow boundaries. The inner disk orientation determines the direction of the shadow band, while $h_r$ sets its angular width as seen from the star. **Inner disk → Outer radius** controls the displayed size of the inner disk. Changing that radius at fixed $h_r$ leaves the calculated shadow boundaries unchanged.

### Horizon and viewing regions

Let $\mathbf{N}$ be the local normal to the outer scattering surface and $\mathbf{e}_{\mathrm{obs}}$ the unit vector toward the observer. The horizon is the locus of points satisfying

$$
\mathbf{N}\cdot\mathbf{e}_{\mathrm{obs}}=0.
$$

The midplane normal $\mathbf{n}_{\mathrm{o}}$ is constant across the outer disk, whereas the surface normal $\mathbf{N}$ varies along the curved scattering surface. Changing the outer disk orientation or surface profile can move the horizon. Tilting only the inner disk moves the shadow boundaries while leaving the horizon fixed. Rotating the interactive view lets you inspect the same horizon from another angle.

The model treats the star as a point source and computes geometric shadows. It does not calculate penumbrae or predict scattered-light intensities from a scattering phase function or an optical-depth model. The quantities to compare with observations are the **positions and shapes of the shadow boundaries and horizon**.

## Exporting figures and movies

**PDF.** Select **3D plot only** for a figure at the current viewing angle, or **Full report** for an A4 page with the 3D view, height profile, and parameter values. Click **Save PDF**.

**Parameter movie.** Add one range per parameter. Enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units. Both endpoints are included. Rows form nested loops: the bottom row runs fastest, and the arrow buttons change their order.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. Use **Preview** to check the sequence and **Save movie** to record it. Video export requires browser support for canvas capture and MediaRecorder. The output is WebM or MP4, depending on the available encoder. The viewer restores the original parameters after playback or cancellation.

## Author and reference

Created by **Ryuta Orihara** (email: roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://arxiv.org/abs/2505.06044).
