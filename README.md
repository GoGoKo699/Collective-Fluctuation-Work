# Collective Fluctuation Work

**How much work can a large passive ensemble provide when every control treats its copies identically?** For a fixed strictly passive, full-rank source, the maximum work under all permutation-invariant unitaries stays bounded as the ensemble grows. It converges to an explicit fluctuation-state ergotropy, which is positive precisely when the source is non-Gibbs.

When two populations approach equality while the limiting spectrum stays full rank and nonuniform, the answer changes. Total work grows like the inverse of the smallest population gap until it reaches the square-root scale in the number of copies. The [closing-gap law](science/closing_population_gaps.md) shows that a closed collective unitary recovers asymptotically all the mean energy above the conserved sector floors.

For populations approaching equality along a fixed strictly ordered nonthermal direction, the [near-uniform law](science/near_uniform.md) identifies the most productive tilt from uniformity. The optimal tilt decreases as the inverse square root of the copy count, and exact symmetry leaves a strictly positive fraction of the unrestricted work inaccessible there.

The control set includes arbitrary entangling unitaries that commute with every permutation. The result therefore concerns the symmetry of control access, even when arbitrary interaction strength, duration and order are allowed within that symmetry.

| Controls on a fixed strictly passive, full-rank non-Gibbs source | Asymptotic total work |
|---|---|
| Independent single-copy unitaries | Zero |
| All permutation-invariant unitaries | A positive finite limit |
| A growing number of fixed classes with independent permutations | Proportional to the class count |
| A logarithmic number of changing binary partitions | At most order (log n)² |
| Unrestricted joint unitaries | Proportional to the number of copies |

The unrestricted activation benchmark is [established prior work](references/RELATED_WORK.md#unrestricted-work-activation). The collective work law and its dependence on deviations from symmetry are the results developed here.

## Fixed and strictly ordered populations

Let $`H=\mathrm{diag}(E_1,\ldots,E_d)`$ with $`E_1\lt \cdots\lt E_d`$, and let $`\rho=\mathrm{diag}(p_1,\ldots,p_d)`$ with $`p_1>\cdots>p_d>0`$. The dimension, Hamiltonian and state remain fixed as $`n`$ grows. Define

```math
W_n^{\mathrm{sym}}
=\max_{[U,P_\pi]=0\ \forall\pi\in S_n}
\mathrm{Tr}\!\left[H_n\left(\rho^{\otimes n}-U\rho^{\otimes n}U^\dagger\right)\right],
\qquad H_n=\sum_{a=1}^n H^{(a)}.
```

The [main theorem](science/model_and_main_theorem.md) proves a uniform bound $`W_n^{\mathrm{sym}}\le C(\rho,H)`$ and the exact limit

```math
\lim_{n\to\infty} W_n^{\mathrm{sym}}
=\mathcal W\!\left(\tau_\infty,K_\infty\right)\lt \infty.
```

There is one mathematical oscillator mode for each pair of energy levels. Its energy gap is $`E_j-E_i`$ and its geometric occupation ratio is $`p_j/p_i`$. The known oscillator description becomes an exact work law through the [spectral construction](science/schur_tableau_spectrum.md), [passive-rearrangement argument](science/passive_rearrangement.md), and [energy-controlled limit](science/fluctuation_limit.md). These modes describe fluctuations within symmetry sectors; no auxiliary physical oscillators are supplied to the protocol.

For an arbitrary known source with a strictly ordered, full-rank spectrum, the collective activation premium above independent work extraction is finite:

```math
W_n^{\mathrm{sym}}(\rho,H)
=n\mathcal W(\rho,H)+W_n^{\mathrm{sym}}(\rho_{\mathrm{pass}},H).
```

For a fixed partition into $`b`$ control classes, all global unitaries respecting the independent within-class permutations obey $`W_{n,b}\le bC(\rho,H)`$. This remains true when the controls entangle different classes. Consequently, a sublinear number of static control classes cannot unlock extensive work from passive fuel. The [work formula](science/control_classes.md) determines the optimum to bounded total error for arbitrary class sizes.

## A fully specified qutrit example

For $`p=(0.60,0.25,0.15)`$ and $`E=(0,1,5)`$, exact integer calculations give the following values, rounded for display:

| Copies | Collective quantum work | Unrestricted work | Equivariant basis-permutation work |
|---:|---:|---:|---:|
| 2 | 0.082500 | 0.082500 | 0 |
| 20 | 1.568210 | 2.334684 | 0.354201 |
| 60 | 2.523924 | 7.195052 | 0.085145 |

The limiting quantum work has the certified enclosure

```math
2.894208160219019\ \le W_\infty\le\ 2.894208160219020.
```

An explicit swap of two fluctuation modes extracts $`33/14`$ in the limit. Equivariant basis permutations form a restricted reversible classical benchmark. Its work vanishes exponentially under the same strict population ordering. The [classical comparison](science/classical_comparison.md) credits the prior stabilizer obstruction and proves this consequence, with the operation class kept distinct from stochastic or bath-assisted classical thermodynamics.

![Exact finite-size work and work density for three control classes. The permutation-invariant quantum work approaches a certified finite limit while unrestricted work grows with the ensemble.](assets/collective_work_finite_size.svg)

Markers are exact finite-size optimizations; connecting lines guide the eye. The horizontal line is the independently certified oscillator-work limit. The [qutrit account](science/qutrit_example.md) gives the construction, exact arithmetic and energy-tail error bound.

## When can pairs yield all the work?

Give the controller a fixed partition into pairs. Allow any joint unitary that commutes with the swap of each individual pair. The [first unequal moment](science/control_classes.md#the-first-unequal-moment) decides whether this restriction costs a positive work density. Compare the fuel with the Gibbs state of equal entropy. For pairs, the full unrestricted density survives exactly when their purities agree. For triples, the third moments must also agree.

In a [four-level example](science/control_classes.md#a-four-level-fuel), interacting pairs yield the full 0.07744843 per site in the limit. Interacting triples yield 0.07735624. The [sorting proof](science/class_sorting.md) counts how many low-energy states are available without changing any of the conserved group labels.

If the controller can instead [change a binary partition](science/changing_classes.md) before each operation, $`\lceil\log_2 n\rceil`$ layers can give every site a distinct sequence of labels. Yet positive work density needs at least order $`n/\log n`$ such layers. A linear number suffices. The logarithmic gap remains open.

## What changes when population gaps close?

Keep the exact symmetry, a fixed local dimension and fixed nondegenerate energies. Each ensemble has $`n`$ iid copies with nonincreasing populations. Suppose the populations converge to a **nonuniform, full-rank** vector with at least one tied pair. For the smallest adjacent population gap $`\delta`$, the [work law](science/closing_population_gaps.md) is

```math
W_n^{\mathrm{sym}}=\Theta\!\left(\min\{\sqrt n,1/\delta\}\right).
```

At an exact tie read $`1/0=\infty`$. The symmetry fixes a Young shape $`\lambda`$ in each sector. Its lowest energy is $`\lambda\cdot E`$. A single unitary can place nearly all the population close enough to those floors that the optimal total work is asymptotic to $`np\cdot E-\mathbb E[\lambda\cdot E]`$. The proof counts available states even in sectors with short or equal rows. The nonuniformity condition matters because a maximally mixed state gives exactly zero work.

When just one pair approaches a common population $`c`$, let $`\omega`$ be its energy separation. At an exact tie, the leading work is $`2\omega\sqrt{cn/\pi}`$. For $`\sqrt n\,\delta\to\infty`$ with $`\delta\to0`$, it is $`\omega c/\delta`$. The [crossover formula](science/closing_population_gaps.md#the-isolated-pair-crossover) connects these regimes.

## How close to uniformity is best?

Take $`p_i(h)\propto e^{h a_i}`$ with fixed strictly decreasing $`a_i`$ whose pairwise differences are not all proportional to the energy gaps. The completely uniform source gives zero work. Along this family, as $`h=h_n\gt0`$ tends to zero, the [near-uniform work law](science/near_uniform.md) gives

```math
W_n^{\mathrm{sym}}=\Theta\!\left(\min\{nh,1/h\}\right),
\qquad W_n^{\mathrm{all}}=\Theta(nh).
```

For $`h=t/\sqrt n`$ with fixed $`t\gt0`$, both work values grow as $`\sqrt n`$. Their ratio tends to a number strictly between zero and one. The difference arises because symmetric control can [sort populations only within each conserved sector](science/near_uniform.md#the-sector-integral). For larger tilts with $`h\sqrt n\to\infty`$, the fraction recovered tends to zero.

The [best tilt](science/near_uniform.md#choosing-the-tilt) over any fixed bounded interval starting at zero has order $`n^{-1/2}`$. This optimizes work from a supplied source and excludes preparation costs.

## Tied qutrits and one bit of feedback

For $`H=\mathrm{diag}(0,1,2)`$ and $`p=(0.60,0.20,0.20)`$, the [tied-qutrit extension](science/tied_qutrit_feedback.md) gives zero-message work of order $`\sqrt n`$. One global bit from the purifier adds $`0.552179594775\ldots\,n^{1/6}+o(n^{1/6})`$ in work after isolated reset at fixed temperature. The bit selects between two permutation-commuting unitaries. [Quantum-Feedback-Work](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/main/science/permutation_symmetric_qutrits.md) gives the exact finite-copy protocol and the bounded comparison for $`p=(0.60,0.26,0.14)`$.

## Approximate permutation symmetry

Return to a fixed strictly ordered full-rank source. Allow the joint unitary to lie within operator-norm distance $`a`$ of some permutation-invariant unitary. The [sharp tolerance law](science/approximate_permutation_symmetry.md) gives the optimum

```math
W_n(a)=W_n^{\mathrm{sym}}+n f(a)(\Delta e+o(1)),
\qquad f(a)=a^2(1-a^2/4)\quad\text{for }0\le a\le\sqrt2.
```

Here $`f(a)=1`$ above $`\sqrt2`$ and $`\Delta e`$ is the energy difference per copy from the Gibbs state of equal entropy. The error is uniform in the tolerance. Twirling limits the probability available for cross-sector extraction. A single partial swap between high-energy fuel states and low-energy Gibbs-typical states reaches the coefficient. The distance needed for an order-one increase is of order $`n^{-1/2}`$. For the qutrit above, a distance of $`c/\sqrt n`$ gives limiting total work $`W_\infty+0.121139103193\,c^2`$, with the displayed coefficient rounded.

## Read and reproduce

Start with the [science overview](science/README.md), then follow the theorem and proof pages above. [Related work](references/RELATED_WORK.md) distinguishes inherited representation-theoretic ingredients from the optimized work law. The [source locator table](science/theorem_source_locators.md) identifies the exact primary statements used by the proof. [The reading guide](llms.txt) maps questions to their authoritative pages.

For a guided route, start with the [learning overview](learning/README.md), then use the [Watrous source bridge](learning/anchor_bridge.md) and [30-milestone map](learning/milestones.md). The anchor is John Watrous, *The Theory of Quantum Information* (Cambridge, 2018): majorization and permutation-invariant operator algebras provide the foundations; the bridge supplies the thermodynamic interpretation and points to the additional representation-theoretic proof ingredients.

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The [verification account](verification/README.md) explains the exact finite-size computations, directed numerical interval, independent low-dimensional projector checks, and their limits. The [closing-gap checks](verification/README.md#closing-population-gaps) compare random words, tableau counts and the isolated-pair coefficient. An [independent five-qutrit check](verification/README.md#approach-to-uniformity) compares exchange projectors and exact interlacing counts. The [control-class checks](verification/README.md#groups-of-copies) compare the predicted rates with an independent sector calculation and test a sequence of overlapping operations. The general work laws follow from the analytical proofs.

## Operational scope

Work means the mean energy decrease in a closed cyclic unitary process on one fixed ensemble. The exact and approximate symmetry results concern the whole applied unitary. The changing-partition bound instead constrains each layer separately. Baths, discarded ancillary entropy sinks and reset measurement records alter the task. The finite oscillator limit and the tolerance law assume fixed strict population gaps. The closing-gap law retains exact symmetry and uses no messages. The tied-qutrit feedback extension states its own reset assumptions. Translating a physical control error or a gate budget into a bound on the whole unitary requires an implementation-specific estimate.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
