# From Watrous to collective fluctuation work

The anchor is **John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018)**, DOI [10.1017/9781316848142](https://doi.org/10.1017/9781316848142). The [author's official distribution page](https://cs.uwaterloo.ca/~watrous/TQI/) provides the manuscript and chapter links. Its manuscript is linked here for personal study and is not redistributed.

The book provides the operator language for the project. The bridge below applies that language to closed cyclic work and then identifies the extra representation-theoretic and energy-limit arguments required by the theorem. Watrous remains the single educational anchor; the primary papers in the [source locator account](../science/theorem_source_locators.md) supply attributed research ingredients.

## Source map

The labels in the milestone map refer to this table. Section and theorem numbers refer to the 2018 book and the author's chapter manuscripts.

| Label and source | Relevant material | Role in this project |
|---|---|---|
| **W1–2:** Chapters 1–2, via the [official chapter index](https://cs.uwaterloo.ca/~watrous/TQI/) | Operators, tensor products, density operators, unitary channels and observables. | Read the finite-dimensional state, energy and many-copy control definitions. |
| **W3:** Chapter 3, via the [official chapter index](https://cs.uwaterloo.ca/~watrous/TQI/) | Norms and distinguishability of states and channels. | Interpret state convergence; the project separately proves convergence of an unbounded energy objective. |
| **W4:** [Chapter 4](https://jhwatrous.github.io/TQI.4.pdf), §4.3.1–2 | Vector and Hermitian-operator majorization; Theorem 4.32 (Uhlmann) and Theorem 4.33 (Schur–Horn). | Supply the spectrum-and-diagonal viewpoint behind finite passive rearrangement. |
| **W7:** [Chapter 7](https://jhwatrous.github.io/TQI.7.pdf), §7.1.1–2 | Permutation-invariant vectors and operators; Theorem 7.11 on the invariant operator algebra. | Distinguish a symmetric vector from an invariant operator and identify the commutant setting. |

The chapter title “Unital channels and majorization” does not make general unital channels admissible controls in this project. The physical optimization is over closed ensemble-only unitaries. Likewise, the linear-span statement in Theorem 7.11 does not restrict every allowed unitary to one tensor power of a single-site unitary, or provide a circuit for an arbitrary linear combination.

## Notation translation

| Book language | Project notation and meaning |
|---|---|
| A complex Euclidean space for one register | The one-copy space is $`\mathbb C^d`$; $`d`$ stays fixed. |
| A density operator and a Hermitian observable | $`\rho`$ is the source state and $`H`$ is the bare energy observable. |
| Adjoint written with a star | Scientific pages write the adjoint as $`\dagger`$. |
| Tensor-factor permutation $`W_\pi`$ | The project writes $`P_\pi`$ for the same register-permutation action. |
| An ordered eigenvalue vector, often denoted using $`\lambda`$ | Here $`\lambda=(\lambda_1,\ldots,\lambda_d)`$ usually labels a Young partition, not the source's eigenvalue vector $`p`$. |
| The algebra of invariant operators | Its unitary elements form the allowed group $`\mathcal G_n`$. |

The Schur decomposition introduces $`V_\lambda`$, the sector space on which collective controls act, and $`M_\lambda`$, the permutation multiplicity space on which they act as the identity. These labels require the additional representation-theory construction supplied in the scientific account.

## Bridge 1: from spectral ordering to passive work

A cyclic unitary preserves the eigenvalues of a state while changing how its eigenvectors sit relative to the energy levels. For a finite-dimensional state with descending eigenvalues $`a_1\ge\cdots\ge a_D`$ and an energy observable with ascending eigenvalues $`e_1\le\cdots\le e_D`$, passive rearrangement gives

```math
\min_U\mathrm{Tr}(U\sigma U^\dagger K)
=\sum_{j=1}^{D}a_je_j.
```

Schur–Horn describes the possible diagonal entries in a changed basis. A linear energy objective is minimized by assigning the largest populations to the lowest energies. A state already ordered this way is passive; its ergotropy is the initial energy minus this minimum. The thermodynamic interpretation is supplied by the [model](../science/model_and_main_theorem.md), not asserted as a theorem from Watrous.

For example, the source with populations $`(0.60,0.25,0.15)`$ on energies $`(0,1,5)`$ is passive. On two copies, the symmetric vector $`(|02\rangle+|20\rangle)/\sqrt2`$ has population $`0.09`$ and energy $`5`$, whereas $`|11\rangle`$ has population $`0.0625`$ and energy $`2`$. Swapping these vectors and fixing their orthogonal complement commutes with copy exchange and extracts

```math
(0.09-0.0625)(5-2)=\frac{33}{400}.
```

The [qutrit account](../science/qutrit_example.md) establishes the finite optimum and the many-copy comparison. This example connects spectral ordering with a permitted control; it does not prove the asymptotic law.

## Bridge 2: from invariant operators to sector access

W7 separates the symmetric subspace of vectors from the algebra of permutation-invariant operators. A mixed iid state is permutation invariant without being confined to the symmetric subspace. Omitting its other sectors changes the source and the work calculation.

The project's [Schur reduction](../science/schur_tableau_spectrum.md#schur-reduction-of-the-optimization) resolves the whole space into sectors. Every allowed unitary acts independently on each $`V_\lambda`$ and leaves its $`M_\lambda`$ factor untouched. Sector probabilities are therefore fixed. The work is the probability-weighted sum of sector ergotropies, even though the unitary can entangle the physical copies.

The Young-diagram and highest-weight machinery is beyond the chosen chapters. The account credits Kahn–Guţă's Theorem 5.2 and Eq. (5.9) for tableau spectra and Keyl–Werner for the Schur probabilities and concentration. See [exact source locations](../science/theorem_source_locators.md). Watrous's measure-concentration material is not substituted for that particular spectrum-estimation theorem.

## Bridge 3: from state convergence to an optimized energy limit

Within a sector, subtracting its ground floor leaves a nonnegative excitation Hamiltonian. The [tableau construction](../science/schur_tableau_spectrum.md) identifies its joint population-and-energy spectrum with a finite subset of geometric root-mode occupations. These mathematical modes are coordinates for fluctuations inside the original ensemble, not extra physical oscillators supplied to the protocol.

W3 supplies useful norm language, but trace-norm convergence alone does not control expectations of an unbounded Hamiltonian. This project proves a uniform excitation bound and tail domination. It then proves infinite passive rearrangement and approximates its work by sorting a complete energy subspace, leaving its complement fixed:

```math
0\le W_\infty-W_L\le T_L,
\qquad
T_L=\mathrm{Tr}\!\left(\tau_\infty K_\infty
 \mathbf1_{\{K_\infty>L\}}\right)\longrightarrow0.
```

The [cutoff proof](../science/passive_rearrangement.md) uses unnormalized retained populations. An arbitrary occupation box or small omitted probability does not give this certificate. The [limit proof](../science/fluctuation_limit.md) bounds both sides of the optimized work and then averages over the Schur distribution.

## Bridge 4: how small control asymmetry changes the optimum

In W7, average operator conjugation over the copy permutations to project a joint control into the invariant algebra. For invariant input and energy observables, the two cross terms in the work objective vanish. The squared orthogonal component accounts for the part of the energy change accessible through symmetry breaking. In the [tolerance proof](../science/approximate_permutation_symmetry.md), the polar decomposition keeps the comparison with an allowed collective unitary in each block, while the rank version of majorization in W4 bounds how much weight can move into a low-energy subspace.

Use the [qutrit calculation](../science/qutrit_example.md#symmetry-tolerance-in-the-same-qutrit-model) to trace the difference between finite collective work and the energy density unlocked by a small departure from symmetry. For the optional W3 interpretation, distinguish a unitary channel by its action on one system of a purification. The possible overlaps are the convex hull of the relative unitary eigenvalues. A spectral arc then converts the operator-norm budget into a half-diamond budget.

## Keeping exact symmetry while the source changes

Use W7 to identify what cannot move. In each sector the lowest energy is $`\lambda\cdot E`$. The initial mean energy above these floors bounds all extraction. W4 then asks how many low-energy eigenvectors are available for rearranging the full spectrum.

For a concrete count, take shape $`(8,8,1)`$ on three letters. Its first gap is zero. Shortening the second gap to two and removing the bottom column gives $`(2,2,0)`$, with six tableaux. Restoring the omitted natural entries embeds all six into the original shape with unchanged excitation. The [two counting bounds](../science/closing_population_gaps.md#two-counts-in-the-same-sector) explain why the same small first gap also constrains the input count.

When only the two lower probabilities approach each other, compare letter counts on the best suffix of an iid word. At a tie, the typical gain of the walk maximum grows like $`\sqrt n`$. A population gap gives the walk negative drift and limits the gain. The [crossover proof](../science/closing_population_gaps.md#the-isolated-pair-crossover) uses random-word results beyond W4 and W7. The [verification script](../verification/check_closing_gaps.py) lets you compare row insertion with the path calculation directly.

## When all the gaps shrink

Start with five qutrits at energies $`(0,1,2)`$ and populations $`(32,16,1)/49`$. W4, Theorem 4.33, tells us how a unitary can change the diagonal of a density matrix. The smallest final energy pairs decreasing populations with increasing energies. W7, Theorem 7.11, identifies the operators compatible with copy permutations. Applying W4 separately on the representation factors gives the restricted minimum.

The [exchange calculation](../verification/README.md#approach-to-uniformity) resolves the 243-dimensional space of product words into five sectors of dimensions 21, 96, 75, 36 and 15, counting multiplicities. Sorting within them recovers $`25\,769\,984/49^5`$ energy units. Global sorting recovers an additional $`524\,288/49^5`$ because it can assign a population to a target in another sector.

For larger copy counts, write the probabilities as $`p_i\propto e^{h a_i}`$ with $`a=(2,1,-3)`$. The example has $`h=\log 2`$. At zero tilt every eigenvector has equal weight. First count all eigenvectors equally, record their sector, then weight each by the exponential tilt. Count fluctuations in a uniform random word are of order $`\sqrt n`$, so the reweighting is substantial when $`h\sqrt n`$ is of order one. The [sector integral](../science/near_uniform.md#the-sector-integral) pairs opposite quantiles conditional on the sector. Dropping the condition yields the unrestricted answer.

For larger tilts tending to zero, revisit the geometric modes in M10 and M16. A typical occupation now has order $`1/h`$. Counting states below a given tilt cost and below a given energy gives [two simplex volumes](../science/near_uniform.md#sorting-two-families-of-simplices). Their ratio determines the energy left after sorting. The random-word shape limit and the passage to conditional quantiles go beyond W4 and W7. The [source locators](../science/theorem_source_locators.md#the-uniform-word-limit) separate the inherited limit from the work calculation.

## One bit and a tied population

Use W4, §4.3.1–2, to see how the Schur–Horn argument changes when the spectrum is padded with zeros and assigned to two output ladders for the two conditional unitaries. Use W7, §7.1.2, to see how one classical outcome selects a direct sum of controls on the representation factors. The reset term is the entropy of the unconditional outcome distribution. The [tied-qutrit proof](../science/tied_qutrit_feedback.md) connects these tools to the Young-diagram gap and low-energy rank counting. The [sister proof](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/main/science/permutation_symmetric_qutrits.md) derives the common sorting bias and computes the finite-size optima for both sources.

## What each pair remembers

In W7, §7.1.1, swap two registers. The projectors $`(I\pm P_{(12)})/2`$ distinguish symmetric and alternating vectors. In two copies of a state $`\rho`$, the mean swap is $`\mathrm{Tr}(\rho^2)`$ by summing basis indices. Hence the probability of the symmetric sector is $`(1+\mathrm{Tr}(\rho^2))/2`$. If every pair can be swapped independently, every allowed unitary preserves the full string of these outcomes, even when they are never read.

Now use W4, Theorem 4.33. With two pairs, form four separate spectral lists for the four possible strings. Sort the product eigenvalues against the energies **within each list**. In the [four-level example](../science/control_classes.md#a-four-level-fuel), processing one pair yields about 0.01208 per site. Permitting a joint operation on two pairs raises that to 0.04995. Joining more pairs approaches 0.07745. Pooling all strings would give the controller extra freedom.

Why does the rate reach the unrestricted value? Fuel and equal-entropy Gibbs state put the same probabilities on the conserved strings. They consequently have the same remaining entropy on average. The [counting proof](../science/class_sorting.md) shows how much of that entropy fits below a given energy, even for unequal groups. With triples a three-cycle also tests $`\mathrm{Tr}(\rho^3)`$, and the example loses work because the third moments differ.

If a second layer can choose different partners, the old swap outcomes may cease to be conserved. Return to W7, Theorem 7.11. The linear span permits coefficients with phase. Bounding their magnitudes before applying the [energy moment argument](../science/changing_classes.md#work-from-the-complete-operation) limits the work even when no exchange survives the whole sequence. The count of layers and the final operator-norm tolerance describe different physical restrictions.

## What the full route explains

The oscillator result concerns a fixed strictly passive, full-rank source and a nondegenerate Hamiltonian as the number of copies grows. Total work stays uniformly bounded and converges to the fluctuation ergotropy; the limit is positive precisely off the Gibbs family. The [consequences](../science/consequences.md) distinguish this finite activation premium from single-copy work, and show why a sublinear number of fixed control classes cannot unlock extensive passive-state work.

The [30 milestones](milestones.md) connect those claims to the certified example, the [restricted reversible classical comparison](../science/classical_comparison.md), and the new work available within a prescribed distance of the collective controls. The same closed ensemble and abstract control access apply throughout. The changing-partition theorem counts layers of collective control. Efficient implementation and finite power require additional assumptions.

[Learning overview](README.md) · [Milestone map](milestones.md) · [Science overview](../science/README.md)
