# Paying with leakage or prior dependence

[Experiment](README.md) · [Exact triangle threshold](triangle.md)

## Two currencies

For a finite simple graph let $`r(H)`$ be the fewest edge contractions making $`H`$ bipartite, discarding loops and merging parallel edges. Give vertex $`v`$ a nonnegative leakage price $`a_v`$ and give prior correlation a nonnegative price $`b`$ per bit. The initial shared real state $`\rho`$ on registers $`A_v`$ includes any common randomness. Count

```math
L_v=3g_v-1,\quad
C=\sum_v S(A_v)-S(A_V),\quad
W=\sum_v a_v L_v+b C .
```

Entropies use bits. Each vertex applies a local channel determined by its own inputs and independent private coins. Marginals defining $`g_v`$ average over the initial state. The common axis is an input and incurs no initial correlation cost.

For any fixed per-edge error ceiling $`0\le\delta\lt 1/18`$, define

```math
F=\min_{D\subseteq V}\left[\sum_{v\in D}a_v+b\,r(G-D)\right].
```

Then the infimum of $`W`$ obeys

```math
\min\{\eta,8\eta^2/\ln 2\}\,F\ \le\ \inf W\ \le\ 2F,\qquad
\eta=(1/18-\delta)/4.
```

The upper protocol has zero error. The prices may scale with graph size. The theorem concerns a weighted objective, without claiming the full feasible region or efficient graph optimization. We adapt the binary-label and forest argument of [Pauli Comparison Correlation Cost](../references/README.md) and give the details to specify the effect of leakage.

## Round the cheap local disclosures

Delete vertices with $`L_v\ge\eta`$ for analysis. On each remaining vertex use the [positive cover](triangle.md) $`K_v`$ of trace $`1+L_v`$. Replace each marginal state by

```math
\widetilde\rho_v(k,s)
=\frac{\rho_v(k,s)+K_v-W_{vk}}{1+L_v}.
```

This state hides the axis after sign averaging. Its trace distance from the original is at most $`L_v/(1+L_v)`$ by the mixture formula. For now let all rounded signals be independent conditional on inputs. Returning to the product of the original marginals changes any remaining edge error by at most $`2\eta`$.

## A binary obstruction for independent hidden sources

At one vertex purify the rounded common average $`W`$ in a real eigenbasis. On the purifying half the effects
$`(W^{-1/2}\widetilde\rho(k,s)W^{-1/2})^{\mathsf T}/2`$
prepare the required subnormalized signals. Dilate each binary measurement on that half to a reflection $`B_{vk}`$ on a common enlarged space. For instance a symmetric contraction $`T`$ is the upper block of a reflection with opposite diagonal blocks and off-diagonal blocks $`\sqrt{I-T^2}`$. Write $`\psi_v`$ for the purification including the extra initialized register. Use the sign of the real number

```math
\gamma_v=\langle\psi_v,B_{v3}B_{v2}B_{v1}\psi_v\rangle
```

as a label, assigning zero a positive sign.

On an edge, dilate the receiver measurement to commuting reflections $`T_k`$ of product $`-I`$. Set $`B_k=B_{uk}\otimes B_{vk}`$. These act on separate registers from the receiver. On the product purification with the receiver's ancillary state, the distance between $`T_k\psi`$ and $`B_k\psi`$ is $`2\sqrt{p_k}`$ for conditional error $`p_k`$. In $`T_{1}T_{2}T_{3}\psi`$, replace the rightmost factor first and move each replacement to the left past receiver observables. The triangle inequality yields

```math
2+2\gamma_u\gamma_v
=\|(-I-B_3B_2B_1)\psi\|^2
\le 4\left(\sum_k\sqrt{p_k}\right)^2\le36p,
```

where $`p`$ is the average error. Thus equal labels imply error at least $`1/18`$. The argument uses the real field at the sign-label step.

## Count correlations once

Equal-label edges of the remaining graph have product-marginal error at least $`1/18-2\eta`$. Their actual error is at most $`\delta`$, a gap at least $`2\eta`$. Each edge test pulls back to one effect on the two initial registers, averaged over the inputs. Their initial state therefore has trace distance at least $`2\eta`$ from its product of marginals. Quantum Pinsker gives mutual information at least $`8\eta^2/\ln 2`$.

Choose a spanning forest of all equal-label components, including isolated vertices. Contracting those trees leaves a bipartite graph, so the forest has at least $`r(G-D)`$ edges. Order each tree with parents first. The chain rule writes total correlation as a sum of mutual informations with all earlier registers. Retaining only the parent for each nonroot gives a lower bound by the sum over the forest. Deleted vertices may be placed last. Their leakage cost is at least $`\eta\sum_{v\in D}a_v`$. Combining the two charges proves the stated lower bound.

## A real protocol on every graph

Fix a minimizing deletion set. Deleted vertices send their axis and sign. In the remaining graph, lift a bipartition from an optimal contraction to the original vertices. Each contracted group is connected. Give each remaining vertex a classical sign triple with the parity of its lifted label as in the [triangle protocol](triangle.md). Edges between different labels are solved. An edge involving a deleted vertex is solved by reading the known axis and using the other endpoint's sign or that coordinate of its triple. This costs exactly two units of leakage per deleted vertex.

Within each contracted group of size $`l\ge2`$ supply one ancillary qubit per vertex in the real density matrix

```math
\Omega_l=\frac12\sum_{h=\pm1}
\left(\frac{I+hY}{2}\right)^{\otimes l}.
```

The two complex products are conjugate and orthogonal. Their mixture is real positive, has entropy one, and every individual marginal has entropy one. The cost of the group is therefore $`l-1`$ bits. The complex notation is only a decomposition. No party receives a classical value of $`h`$.

Each such vertex keeps the original classical sign triple. Its additional quantum signal encodes only the axis. This separation matters because a second signal encoding the **same sign** could reveal the axis through its correlation with the triple.

Append a locally mixed qubit. Use the three Hermitian reflections

```math
A_1=Y\otimes I,\qquad A_2=Z\otimes Y,\qquad A_3=X\otimes Y.
```

Map the first reflection to the one specified by the axis by a real change of basis. For the second, swap the qubits then apply controlled Z. For the third, add a Hadamard on the first output. In the complex decomposition the additional signal is $`(I+h A_k)/4`$. Locally it is maximally mixed, independent of the sign triple and the axis.

Any same-label edge lies within a group. The receiver jointly measures the real reflections $`A_i\otimes A_i`$ on its two additional signals. The single-site reflections anticommute pairwise and have ordered product $`iI`$. Hence the measured products commute and have product negative identity. Both endpoints are in the same eigenvalue sector of the tested axis within each term in the decomposition, so the measured coordinate $`k`$ is **always positive**. At least one other coordinate is negative. Choose the first negative coordinate and flip exactly that coordinate of the even product of the classical triples. The comparison now has odd parity and the tested answer is unchanged.

There are no independent orientation bits available to the sender. The real shared state is the only resource besides private randomness. A joint projective measurement exists over the reals by simultaneous diagonalization. The sum of the group costs equals the contraction count. This proves the upper bound with no restriction on the number of neighbors or colors.

## Many triangles

Join $`m`$ otherwise disjoint triangles at one hub. Without leakage, every binary labeling has an equal-label edge on each triangle. Selecting one such edge per triangle gives a forest of size $`m`$. Labeling all leaves opposite the hub realizes this count, so exact hiding costs order $`m`$ bits of correlation. With no dependence, one hub can leak a single excluded axis as in the sharp triangle construction. Give the two leaves of every triangle opposite parities. Every comparison is then perfect at total leakage $`1/2`$ in the units above. Requiring the hub to hide the axis as well changes the scaling of the necessary shared resource.
