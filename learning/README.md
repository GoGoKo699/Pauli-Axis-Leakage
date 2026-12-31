# From a hidden axis to a network of comparisons

## Start here

[John Watrous, The Theory of Quantum Information (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), Chapter 3, Section 3.1 on state discrimination, and Chapter 5, Theorem 5.38 on quantum Pinsker, is the educational starting point. Guessing a uniform preparation label gives a dual positive cover. The information bound then counts shared resources on selected graph edges.

In the [state discrimination chapter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) use the axis as the label, not the sign. Each candidate state is the equal mixture over that sign. A uniform prior contributes a factor of one third to the objective. Moving it outside the dual makes the trace of the common upper bound equal to three times the guessing probability.

In the [entropy chapter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) use an edge's actual initial state and the product of its two marginal states. Their relative entropy is mutual information. The steps beyond the book are to identify a measurement of the two states that must disagree and to sum its cost over edges without double counting.

Twelve steps build the sign and discrimination experiments. Eighteen steps connect the reference measurements to a leakage bound and then to the cost of a whole graph. The map organizes the ideas needed to follow the [scientific account](../science/README.md). The linked proofs give the technical details.

## Background and preliminaries

### M01 Why is one tested coordinate enough?

Separate the axis drawn by the experimenter from the three predictions made before the receiver knows it. The parity rule couples answers even when only one counts.

[Model](../science/README.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M02 What does the receiver know about the signs?

Average independent uniform signs at a fixed axis to obtain each local axis state. This is the ensemble used by an axis detector.

Builds on M01. [Model](../science/README.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M03 What would a fair guess look like?

Distinguish the success of naming an axis from learning that one axis is impossible. The latter can leave two equally likely possibilities.

Builds on M02. [Model](../science/README.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M04 How does exact hiding restrict the signal?

Explain why a difference between two average states gives a binary test that already improves on uniform three-way guessing.

Builds on M02. [Model](../science/README.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M05 How can a complex qubit pass every test?

Check why the two copies of the Pauli commutation sign cancel and why the ordered products still enforce odd parity.

Builds on M01, M04. [Model](../science/README.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M06 What do perfect sign predictions reveal?

Fix the partner's sign to see that the two local sign states have orthogonal supports for each axis. This creates binary reflections.

Builds on M02. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M07 When is a joint measurement sharp?

Use positivity to constrain each joint effect to the eigenspaces of its reported signs. This turns the parity rule into an operator equality.

Builds on M06. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M08 Why can the field change a perfect strategy?

Factor the scalar product of the three joint reflections into local scalars. Over the reals each local scalar must be a sign.

Builds on M07. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M09 How does a reference become a classical label?

See why commuting sign sectors admit conditional states that no longer depend on the input once the label is fixed.

Builds on M04, M08. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M10 What does a discrimination dual cover?

Relate the measurement maximizing the average score to a common positive upper bound on the three axis states. Keep the uniform prior outside its trace.

Builds on M02, M03. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M11 What does an unreported sign mean?

Sandwich the sign differences by the inverse square root of the cover. An extra zero outcome fills the missing probability and controls the squared sign observable.

Builds on M02, M10. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

### M12 Which features of the source remain to be tested?

Combine the two classical reference parities with a third, potentially nonclassical signal. Its two effective measurements must respect opposite parities.

Builds on M05, M09, M11. [Reference triangle](../science/triangle.md) · [Background reading](https://cs.uwaterloo.ca/~watrous/TQI/)

## The argument and its consequences

### M13 Why may we absorb a reference into an edge measurement?

Condition on its label, undo its signs in the answer, and average over its fixed label law. This reduction does not assume a product measurement.

Builds on M09, M12. [Reference triangle](../science/triangle.md)

### M14 Which norm measures the third sign?

Use fourth roots of the positive cover to turn a trace pairing into an ordinary Hilbert–Schmidt inner product.

Builds on M11, M13. [Reference triangle](../science/triangle.md)

### M15 Why does each sign cost at most one unit?

Compare the weighted squared norm with the trace against the squared contraction. The signal's unit trace supplies the bound even when the cover is larger.

Builds on M14. [Reference triangle](../science/triangle.md)

### M16 Can incompatible measurements be compared directly?

Pair their effects through the cover. The resulting nonnegative weights sum to its trace without requiring a joint implementation.

Builds on M13, M14. [Reference triangle](../science/triangle.md)

### M17 Where does odd parity enter the estimate?

The two sign triples must differ somewhere. Their dot product is at most one, limiting the sum of the three weighted cross terms.

Builds on M16. [Reference triangle](../science/triangle.md)

### M18 How does guessing constrain two visibilities?

Apply Cauchy to the three weighted sign pairings at once. The total sign norm is independent of leakage while the test norm grows with the cover.

Builds on M15, M17. [Reference triangle](../science/triangle.md)

### M19 Why is one half unavoidable at perfection?

Substitute two unit visibilities. Contrast this necessary threshold with the smaller visibility sum allowed at exact hiding.

Builds on M18. [Reference triangle](../science/triangle.md)

### M20 How can an excluded axis repair every parity error?

Follow a hint naming an unused coordinate. Flip there when needed and count the two possible true coordinates after reading the hint.

Builds on M03, M19. [Finite checks](../verification/README.md)

### M21 What remains uncertain under noise?

Separate the achieved perfect endpoint from the necessary visibility inequality. Intermediate feasibility requires more information.

Builds on M18, M20. [Reference triangle](../science/triangle.md)

### M22 How can a small disclosure be removed?

Fill the difference between each average and its common cover. Normalization gives an exactly hidden signal at a controlled trace-distance cost.

Builds on M04, M10. [Network proof](../science/network.md)

### M23 How can all edges use the same local label?

Purify the rounded average and represent each sign by a dilated measurement on the purifying register. Use one real cubic expectation at each vertex.

Builds on M07, M22. [Network proof](../science/network.md)

### M24 What forces a penalty between equal labels?

Replace the three measured reflections successively by their purifying partners. Their reverse product converts errors into a lower bound on mismatch.

Builds on M23. [Network proof](../science/network.md)

### M25 How must initially correlated sources repair that penalty?

Compare the genuine pair to its product of marginals using the observed test. Pinsker turns the probability difference into an information cost.

Builds on M22, M24. [Network proof](../science/network.md)

### M26 Which edges can be charged together?

Order a forest with parents before children. In the entropy chain rule each nonroot can pay for its parent edge without paying twice.

Builds on M25. [Network proof](../science/network.md)

### M27 Why do both deletion and contraction appear?

Mark the expensive disclosures, then contract equal-label components of the remaining graph. The two operations consume different budgets.

Builds on M22, M26. [Network proof](../science/network.md)

### M28 How does a real state provide a common frame?

Pair conjugate products in a single real density matrix. Check its entropy and why no accessible imaginary-valued classical label is supplied.

Builds on M05, M27. [Network proof](../science/network.md)

### M29 How can a frame identify a safe correction?

Use real changes of basis to create an axis-only second signal. Measuring its products reveals a negative coordinate that cannot be the tested one.

Builds on M20, M28. [Network proof](../science/network.md)

### M30 Why can one leaky hub replace many correlations?

Compare the two resources in a fan of triangles. Distinguish the sharp independent triangle threshold from the network estimate up to constants.

Builds on M21, M27, M29. [Network proof](../science/network.md)
