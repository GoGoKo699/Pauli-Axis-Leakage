# How much axis information can fake a Pauli comparison?

Three independent sources each send a sign encoded along a common hidden axis. A receiver compares any two signals. For each possible axis it must predict the product of their signs, and its three predictions must have odd parity.

Two reference sources hide the axis perfectly and pass their mutual comparison without error. **A third real quantum source can pass both remaining comparisons perfectly if and only if it may reveal enough to let someone guess the axis with probability at least 1/2.** Chance is 1/3.

The cheapest counterfeit needs only a classical hint. Name a uniformly random axis that was **not** used. That gives the receiver somewhere safe to make a parity correction. Allowing arbitrary finite-dimensional real states cannot lower the threshold. Independent complex qubits pass at chance-level guessing.

| Question | Result |
| --- | --- |
| What if the two new comparisons have errors? | [A bound on their combined visibility](science/triangle.md) |
| What if initial correlations are also allowed? | [A graph law for leakage and correlation](science/network.md) |
| Can one leaky source matter in a large network? | [One hub can replace an extensive correlation budget](science/network.md#many-triangles) |

The exact threshold assumes one leaky source and a perfect reference edge. The graph result prices both resources up to constants.

## Read and reproduce

[Experiment and scope](science/README.md) · [30 milestones](learning/README.md) · [Prior work](references/README.md) · [Reading guide](llms.txt)

Install `python3 -m pip install -r verification/requirements.txt` and run `python3 verification/check.py`. The [checks](verification/README.md) cover the classical protocol, quantum frame states and a small graph optimization.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
