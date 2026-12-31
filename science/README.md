# A comparison with three possible axes

Choose $`k`$ uniformly in $`\{1,2,3\}`$. Each vertex receives this common axis and a private uniform sign $`s_v`$, independent across vertices. It sends one finite-dimensional system. No vertex learns the tested edge. A receiver, initially uncorrelated with all sources, measures **only** the chosen pair and returns three signs $`t`$ with $`t_{1}t_{2}t_{3}=-1`$. The error on edge $`uv`$ is the probability that $`t_k\ne s_{u}s_{v}`$, averaged over all inputs and outcomes. There is no postselection. The measurement can depend on the edge.

The local signal states, including any classical fields, have the form

```math
\rho_v(k,s)=W_{vk}+sD_{vk}.
```

The axis states $`W_{vk}`$ have trace one. Define $`g_v`$ as the best probability of correctly guessing the uniform axis from that single sign-averaged system. Any real ensemble admits an optimal real measurement by averaging with its conjugate. Thus $`1/3\le g_v\le1`$, with equality at the lower end precisely for identical averages. A difference between two averages already gives a better binary test than ignoring the signal.

**Two settings.** In the [triangle](triangle.md) there is no shared resource of any kind. Two vertices hide the axis and make a perfect comparison. The third may leak. If its comparisons have errors $`p_1,p_2`$ and visibilities $`v_i=1-2p_i`$, real quantum theory requires

```math
(v_1+v_2)^2\le8g_3 .
```

This is a necessary condition for noisy data and an exact threshold for two perfect comparisons. It does not assert an entire attainable noisy region.

In the [network](network.md), local maps can also act on an initially shared real quantum state. The tradeoff between total local leakage and initial total correlation is described by deleting vertices and contracting edges. The proof includes a zero-error protocol with no bound on the graph's chromatic number.

**Why the field matters.** For independent complex sources send $`(I+sP_k)/2`$ with the ordered triple $`P=(X,Y,Z)`$ of Pauli matrices. Its average is maximally mixed. The three products $`P_k\otimes P_k`$ commute and multiply to negative identity, so their common Bell measurement answers perfectly. This baseline comes from [Chen and Ma](../references/README.md). We ask what resources allow a real simulation of the scored comparisons. We do not require agreement on other input distributions.
