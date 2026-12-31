"""Finite checks of exclusion, real controls, parity and a windmill graph."""
from itertools import product
from fractions import Fraction
import numpy as np

SIGNS = (-1, 1)
AXES = range(3)
TRIPLES = tuple(product(SIGNS, repeat=3))


def classical_exclusion():
    messages = {}
    for k, s in product(AXES, SIGNS):
        for v in TRIPLES:
            if v[k] != s or np.prod(v) != 1:
                continue
            for a in AXES:
                if a == k:
                    continue
                messages[k, v, a] = Fraction(1, 24)
                for u in TRIPLES:
                    t = [int(x * y) for x, y in zip(v, u)]
                    if np.prod(t) == 1:
                        t[a] *= -1
                    assert np.prod(t) == -1 and t[k] == s * u[k]
    assert sum(messages.values()) == 1
    g = sum(max(messages.get((k, v, a), 0) for k in AXES)
            for v, a in {(v, a) for k, v, a in messages})
    assert g == Fraction(1, 2) and 8 * g == 4
    return g


def frame_protocol():
    eye = np.eye(2)
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    hadamard = (x + z) / np.sqrt(2)
    swap = np.eye(4)[[0, 2, 1, 3]]
    cz = np.diag([1, 1, 1, -1])
    gates = [np.eye(4), cz @ swap, np.kron(hadamard, eye) @ cz @ swap]
    axes = [np.kron(y, eye), np.kron(z, y), np.kron(x, y)]
    assert np.allclose(axes[0] @ axes[1] @ axes[2], 1j * np.eye(4))
    for gate, axis in zip(gates, axes):
        assert np.allclose(gate @ axes[0] @ gate.T, axis)
    obs = [np.kron(a, a).real for a in axes]
    effects = {}
    for t in TRIPLES:
        effect = np.eye(16)
        for s, op in zip(t, obs):
            effect = effect @ ((np.eye(16) + s * op) / 2)
        if np.prod(t) == 1:
            assert np.allclose(effect, 0)
        else:
            effects[t] = effect
    assert np.allclose(sum(effects.values()), np.eye(16))
    for k, gate in enumerate(gates):
        local = [gate @ np.kron((eye + h * y) / 2, eye / 2) @ gate.T
                 for h in SIGNS]
        assert np.allclose(sum(local) / 2, np.eye(4) / 4)
        pair = sum(np.kron(r, r) for r in local) / 2
        assert np.allclose(pair.imag, 0)
        assert np.linalg.matrix_rank(pair) == 8
        probs = {t: np.trace(pair.real @ e) for t, e in effects.items()}
        assert np.isclose(sum(probs.values()), 1)
        for t, p in probs.items():
            if p > 1e-10:
                assert t[k] == 1 and t.index(-1) != k


def contraction_number(vertices, edges):
    # Rank of a spanning forest on each same-label graph.
    best = len(vertices)
    for colors in product(SIGNS, repeat=len(vertices)):
        labels = dict(zip(vertices, colors))
        groups = [{v} for v in vertices]
        for u, v in edges:
            if labels[u] != labels[v]:
                continue
            a = next(s for s in groups if u in s)
            b = next(s for s in groups if v in s)
            if a is not b:
                groups.remove(b)
                a.update(b)
        best = min(best, len(vertices) - len(groups))
    return best


def windmill(m):
    vertices = list(range(2 * m + 1))
    edges = [(u, v) for i in range(1, 2 * m, 2)
             for u, v in ((0, i), (0, i + 1), (i, i + 1))]
    assert contraction_number(vertices, edges) == m
    assert contraction_number(vertices[1:], edges[2::3]) == 0


if __name__ == "__main__":
    print("axis guess", classical_exclusion())
    frame_protocol()
    for m in range(1, 6):
        windmill(m)
    print("real frame measurements and windmills through five triangles passed")
