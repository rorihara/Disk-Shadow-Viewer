# Disk Shadow Viewer

**Shadows cast by a misaligned inner disk.** 

## Quick start

Download [disk-shadow-viewer.html](./disk-shadow-viewer.html) and open it in a browser with WebGL enabled. The viewer runs locally from this single file, without an installation, build step, or server.

## Exporting figures and movies

**PDF.** Select **3D plot only** for a figure at the current viewing angle, or **Full report** for an A4 page with the 3D view, height profile, and parameter values. Click **Save PDF**.

**Parameter movie.** Add one range per parameter. Enter **From**, **To**, and a positive **Increment** in degrees, au, or dimensionless units. Both endpoints are included. Rows form nested loops: the bottom row runs fastest, and the arrow buttons change their order.

For example, set inner inclination to 20°–40° in 10° increments in the first row, and inner position angle to 0°–90° in 30° increments in the second. The viewer cycles through four position angles at each of three inclinations, for 12 combinations.

The default **Target duration** is **1 second**. Large sweeps can take longer to show every combination. Use **Preview** to check the sequence and **Save movie** to record it. Video export requires browser support for canvas capture and MediaRecorder. The output is WebM or MP4, depending on the available encoder. The viewer restores the original parameters after playback or cancellation.

## Author and reference

Created by **Ryuta Orihara** (email: roriharaiba@gmail.com).

Orihara, R. & Momose, M. (2025). [Shadow-Based Framework for Estimating Transition Disk Geometries](https://arxiv.org/abs/2505.06044).
