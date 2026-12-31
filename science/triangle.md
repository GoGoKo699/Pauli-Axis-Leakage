# The sharp disclosure threshold

[Experiment](README.md) · [Network extension](network.md)

## Two references fix the parity tests

On a perfect edge the two signs of either source at a given axis have orthogonal supports. Indeed, fix the other sign and distinguish the two product states perfectly. The trace distance cannot increase by appending that fixed state. On the support of the common average $`W`$, this gives a reflection $`S_k`$ with $`D_k=S_kW=WS_k`$.

The receiver's three binary margins there must equal the sharp observables $`S_{1k}\otimes S_{2k}`$. The reason is that all four sign products span the pair support and the contraction giving a correct sign has eigenvalue exactly that sign on each such subspace. Sharp jointly measured observables commute. In detail each joint effect is supported on the specified eigenspace of every marginal, so each marginal projection is a sum of effects that commute with every marginal. Their product is negative identity by the parity rule.

Consequently the ordered products of the three local reflections tensor to negative identity. Each must be scalar, since a tensor product of two invertible matrices is scalar only in that case. Over the reals these local orthogonal scalars are opposite signs. The equation $`S_1 S_2=\pm S_3`$ and its transpose imply commutation, and the same holds for all pairs. This is the perfect-edge rigidity mechanism of Chen and Ma.

Each reference is thus a classical sign triple of fixed parity, with possible quantum states within its joint eigenspaces. The probabilities of these four labels are independent of the axis after sign averaging. The true sign is the selected coordinate. Given the label, the normalized state in its sector is independent of the input because the conditional signal is twice the average on sectors with the right coordinate and zero on the rest.

For an edge to source three, absorb each fixed reference state into the measurement on its partner. Multiply the predictions coordinatewise by the reference label and average the resulting POVMs with the axis-independent label weights. This gives a measurement predicting the third sign for each axis. The two edges now give two triple measurements of opposite parities. Call their coordinate contractions $`G_k,J_k`$, with the first triple even. The average sign correlations satisfy

```math
3(v_1+v_2)=\sum_{k=1}^3 \mathrm{Tr} D_k(G_k+J_k)
```

using the third source matrices from here on. The argument allows entangled edge measurements and arbitrary private randomness.

## Charge axis knowledge by a positive cover

The state discrimination dual for the three uniform labels gives a positive matrix $`L`$ that dominates every $`W_k`$ and has trace $`\lambda=3g_3`$. Indeed the primal maximizes $`\sum_k\mathrm{Tr}(F_k W_k)`$ over POVMs and the dual minimizes the trace of that cover. Strict feasibility gives equality. Work on its support and put

```math
B_k=L^{-1/2}D_k L^{-1/2},\qquad
E_k=L^{-1/2}W_k L^{-1/2}.
```

The three effects $`(E_k+B_k)/2,(E_k-B_k)/2,I-E_k`$ form a measurement with values $`1,-1,0`$. By compressing the diagonal outcome observable in a measurement dilation, its squared compression obeys $`B_k^2\le E_k`$. In particular $`\mathrm{Tr} L B_k^2\le1`$. This last norm uses the actual unit trace of each signal. Replacing it by the trace of the cover would lose the threshold.

For Hermitian matrices use the weighted inner product

```math
\langle P,Q\rangle_L=\mathrm{Tr}(\sqrt L P\sqrt L Q).
```

It is the Hilbert–Schmidt product after sandwiching by fourth roots. The arithmetic-geometric mean inequality in the eigenbasis of the cover gives $`\langle P,P\rangle_L\le\mathrm{Tr}(LP^2)`$. Thus the squared norms of all three $`B_k`$ sum to at most three. Each of the six receiver contractions has squared norm at most $`\lambda`$.

Write $`G_k=\sum_a a_k M_a`$ and $`J_k=\sum_b b_k N_b`$. The numbers $`\langle M_a,N_b\rangle_L`$ are nonnegative and sum to $`\lambda`$. Opposite parities imply $`a\cdot b\le1`$, so the sum of the three cross terms $`\langle G_k,J_k\rangle_L`$ is at most $`\lambda`$. No commutation of the two measurements was assumed. Hence

```math
9(v_1+v_2)^2
=\left(\sum_k\langle B_k,G_k+J_k\rangle_L\right)^2
\le 3(6\lambda+2\lambda)=72g_3 .
```

This combines the parity constraint familiar from the two-row magic rectangle with a subnormalized sign measurement. In particular, for equal errors $`p`$ near zero one needs $`g_3\ge (1-2p)^2/2`$.

## A protocol at equality

Let each reference send a triple of its assigned parity, uniformly among the two labels with the required sign in coordinate $`k`$. The parities are opposite, so coordinatewise multiplication answers the reference edge. The third source sends an even triple by the same rule, plus a uniformly chosen coordinate different from $`k`$. Multiply triples on the selected edge. If the answer has even parity, reverse the product at the named coordinate.

Every tested coordinate is correct. The third triple alone is uniform after averaging signs. Conditional on the extra label, two possible axes remain equally likely. Thus $`g_3=1/2`$. Any larger leakage allowance also permits this protocol. If the sign-averaged third system must hide the axis exactly, the bound instead gives $`|v_1+v_2|\le\sqrt{8/3}`$.
