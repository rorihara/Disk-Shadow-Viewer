import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.path import Path
from matplotlib.patches import PathPatch
from scipy.ndimage import distance_transform_edt

NPZ_PATH = "disk-shadow-geometry.npz"
FAR_TRANSPARENCY = 0.55  # 0 opaque, 1 invisible
BACKGROUND_IMAGE = None
SHOW_OUTER_GRID = SHOW_INNER_GRID = SHOW_BOUNDARY = SHOW_HORIZON = True

with np.load(NPZ_PATH, allow_pickle=False) as archive:
    d = {key: archive[key] for key in archive.files}
    pixel = json.loads(d["metadata_json_utf8"].tobytes())["sky_au_per_pixel"]
h, w = d["sky_near_surface_coverage"].shape
extent = (w * pixel / 2, -w * pixel / 2, -h * pixel / 2, h * pixel / 2)

def surface(image, coverage, opacity=1):
    a = coverage.astype(float) / 255
    rgb = (image[..., :3].astype(float) / 255 - (1 - a[..., None])) / np.maximum(a[..., None], 1 / 255)
    thin = a < .25
    nearest = distance_transform_edt(thin, return_distances=False, return_indices=True)
    rgb[thin] = rgb[tuple(nearest[:, thin])]
    return np.uint8(np.rint(255 * np.dstack((rgb.clip(0, 1), a * opacity))))

def grid(ax, segments, offsets, selected, alpha, z, clips=None):
    for index, (first, last) in enumerate(zip(offsets[:-1], offsets[1:])):
        part = segments[first:last]
        xy = np.r_[part[:, 0], part[-1:, 1]][:, [1, 0]]
        if selected is not None:
            keep = selected[first:last]
            path = np.empty((2 * len(part) + 1, 2))
            path[::2], path[1::2] = xy, (xy[:-1] + xy[1:]) / 2
            path[1:-1:2][~keep] = np.nan
            xy = path
        line, = ax.plot(xy[:, 0], xy[:, 1], color="#555555", lw=.6, alpha=alpha, zorder=z)
        if clips is not None:
            line.set_clip_path(clips[index >= len(offsets) // 2])

fig, ax = plt.subplots(figsize=(8, 8))
fig.patch.set_alpha(0)
ax.patch.set_alpha(0)
if BACKGROUND_IMAGE is not None:
    ax.imshow(BACKGROUND_IMAGE, extent=extent, origin="upper", zorder=0)
for side, image_name, mask_name, z in [
    ("far", "sky_far_only_rgba", "sky_far_surface_coverage", 1),
    ("near", "sky_near_rgba", "sky_near_surface_coverage", 3),
]:
    opacity = 1 - FAR_TRANSPARENCY if side == "far" else 1
    if opacity == 0:
        continue
    ax.imshow(surface(d[image_name], d[mask_name], opacity), extent=extent,
              origin="upper", interpolation="bilinear", zorder=z)
    if SHOW_OUTER_GRID:
        near = d["outer_grid_near_mask"].astype(bool)
        grid(ax, d["outer_grid_segments_au"], d["outer_grid_path_offsets"],
             near if side == "near" else ~near, opacity, z + 1)
    if SHOW_BOUNDARY:
        pieces = d[f"sky_both_shadow_boundary_{side}_visible_au"]
        ax.add_collection(LineCollection(pieces[..., [1, 0]], colors="#e02020",
                                         linewidths=1, alpha=opacity, zorder=z + 1))
    if side == "near" and SHOW_INNER_GRID:
        x = np.linspace(extent[0] - pixel / 2, extent[1] + pixel / 2, w)
        y = np.linspace(extent[3] - pixel / 2, extent[2] + pixel / 2, h)
        clips = []
        for face in (3, 4):
            contour = ax.contourf(x, y, d["sky_surface_owner"] == face,
                                  levels=[.5, 1.5], colors="none")
            paths = contour.get_paths()
            path = Path.make_compound_path(*paths) if paths else Path(np.empty((0, 2)))
            clips.append(PathPatch(path, transform=ax.transData))
            contour.remove()
        grid(ax, d["inner_grid_segments_au"], d["inner_grid_path_offsets"],
             None, 1, z + 1, clips)
if SHOW_HORIZON:
    segments = d["horizon_segments_au"][..., [1, 0]]
    breaks = np.flatnonzero(np.linalg.norm(segments[1:, 0] - segments[:-1, 1], axis=1) > 1e-7) + 1
    for path in np.split(segments, breaks):
        xy = np.vstack((path[:, 0], path[-1, 1]))
        ax.plot(xy[:, 0], xy[:, 1], color="#277bea", lw=1, zorder=5)
star = d["star_position_au"]
ax.plot(star[1], star[0], "*", color="#e6b94f", markersize=8, zorder=6)
ax.set(xlim=extent[:2], ylim=extent[2:], aspect="equal",
       xlabel="East offset (au)", ylabel="North offset (au)")
fig.tight_layout()
fig.savefig("disk-shadow.pdf", dpi=200, transparent=True)
plt.show()
