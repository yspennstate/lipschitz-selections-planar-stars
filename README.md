# Lipschitz selections through a prescribed value on a star of four planar rays

[Paper (PDF)](paper/main.pdf)

Zenodo: [doi:10.5281/zenodo.24663809](https://doi.org/10.5281/zenodo.24663809) (all versions).

Yitzchak Shmalo

A set-valued map on a star of four planar rays, with compact convex values that scale along each ray and
Hausdorff-Lipschitz constant L, has an L-Lipschitz selection through every point of its graph. Five rays do not
suffice: for every b with b* < b <= 1, where b* = 0.9945424816... is an explicit algebraic number, there are five
rays, centred segments and a prescribed value of norm b through which no 1-Lipschitz selection passes.

Contents

- `paper/main.tex`, `paper/main.pdf`: the paper.
- `five_ray_pairs.py`: checks the hypothesis of the Hausdorff bound on all ten pairs of rays and the final chord
  inequality of the five-ray obstruction, using only the Python standard library.
- `five_ray_pairs.out`: its output.

Run `python five_ray_pairs.py` to reproduce the output.
