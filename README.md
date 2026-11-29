# Lipschitz selections through a prescribed value on a star of four planar rays

Yitzchak Shmalo

A set-valued map on a star of four planar rays, with compact convex values that scale along each ray and
Hausdorff-Lipschitz constant L, has an L-Lipschitz selection through every point of its graph. Five rays do not
suffice: there is a five-ray configuration in which no L-Lipschitz selection passes through a prescribed value of
norm above b*L, with b* = 0.9945...

Contents

- `paper/main.tex`, `paper/main.pdf`: the paper.
- `five_ray_pairs.py`: checks the hypothesis of the Hausdorff bound on all ten pairs of rays and the final chord
  inequality of the five-ray obstruction, using only the Python standard library.
- `five_ray_pairs.out`: its output.

Run `python five_ray_pairs.py` to reproduce the output.
