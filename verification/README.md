# Reproduction

From the repository root use Python 3.10 or newer.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The enumeration returns `axis guess 1/2`. It checks all admissible hints against both reference parities. The matrix test constructs the local real gates and the joint measurement, checks that all occurring outcomes preserve the assigned axis, and checks the additional local signal is maximally mixed. Finally all binary labelings of windmills with up to five triangles produce contraction counts equal to their numbers of triangles, dropping to zero when the hub is removed.

These are finite checks of the [protocols](../science/README.md). They cannot exclude a better general strategy. The weighted Cauchy estimate and correlation bound supply the converses.
