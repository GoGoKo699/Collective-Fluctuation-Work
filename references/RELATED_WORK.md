# Related work and operational scope

For a fixed finite-dimensional nondegenerate Hamiltonian and a fixed strictly passive, full-rank iid source, the work accessible under all permutation-invariant cyclic unitaries converges to a finite fluctuation-state ergotropy. The [main theorem](../science/model_and_main_theorem.md) establishes this optimized work law using known representation-theoretic and asymptotic-normality ingredients. The [source locator table](../science/theorem_source_locators.md) identifies the exact statements used in the proof; [references.bib](references.bib) supplies their bibliographic records.

## Unrestricted work activation

Robert Alicki and Mark Fannes established the unrestricted many-copy benchmark in [*Entanglement boost for extractable work from ensembles of quantum batteries*, Physical Review E 87, 042123 (2013)](https://doi.org/10.1103/PhysRevE.87.042123). Theorem 3 of their [author manuscript](https://arxiv.org/pdf/1211.1209v2) gives

```math
\lim_{n\to\infty}\frac{W_n^{\mathrm{all}}(\rho,H)}{n}
=\mathrm{Tr}(\rho H)-\mathrm{Tr}(\gamma_{\bar\beta}H),
\qquad
\gamma_{\bar\beta}=\frac{e^{-\bar\beta H}}{\mathrm{Tr}e^{-\bar\beta H}},
\qquad
S(\gamma_{\bar\beta})=S(\rho).
```

Here $`W_n^{\mathrm{all}}`$ optimizes over all joint unitaries, and $`\bar\beta>0`$ is determined by the entropy of the strictly passive full-rank source. A non-Gibbs source has a positive rate because the Gibbs state minimizes energy at that entropy. This gives the extensive-work comparison in the README. The present result concerns the smaller control group whose every element commutes with all copy permutations.

The [approximate-symmetry extension](../science/approximate_permutation_symmetry.md) uses the same equal-entropy Gibbs energy as the unrestricted endpoint. The typical-subspace pairing idea is inherited. The new step determines how much of that extensive gain is accessible near the symmetric group. The converse separates the symmetric work by twirling and bounds the energy of the remaining component by its small weight and the rank of low-energy subspaces. The construction pairs high-floor fuel states with low-energy states after the optimal symmetric unitary, then uses a single partial swap to tune its amplitude.

## Closest external results

| Primary source | Established ingredient | Relation to the present result |
|---|---|---|
| **Yadin, Morris, and Brandner, Physical Review Research 5, 033018 (2023)**: [publisher](https://journals.aps.org/prresearch/abstract/10.1103/PhysRevResearch.5.033018), [arXiv:2206.12639v2](https://arxiv.org/abs/2206.12639v2) | Schur-sector thermodynamics for permutation-invariant multilevel ensembles, the sector ground energy in Appendix C, and collective thermalization and heat-engine applications. | The present law concerns closed extraction from the unchanged, strictly passive iid source, with a bound uniform in copy number and an exact optimized residual work. The sector framework and ground-energy formula are inherited. |
| **Boeyens, Yadin, and Nimmrichter, New Journal of Physics 27, 013021 (2025)**: [DOI](https://doi.org/10.1088/1367-2630/ada796), [arXiv:2408.08797](https://arxiv.org/abs/2408.08797) | Published §4.1, Eq. (17), optimizes arbitrary permutation-invariant unitaries within each irrep, beyond product SU(3) rotations. Work is extracted from a two-bath steady state. | General within-sector ergotropy is already part of their model. The present result gives the asymptotic work of the original iid fuel without bath preparation. |
| **Kahn and Guţă, Communications in Mathematical Physics 289, 597–652 (2009)**: [publisher](https://link.springer.com/article/10.1007/s00220-009-0787-3), [arXiv:0804.3876v1](https://arxiv.org/abs/0804.3876v1) | Exact tableau spectra and quantum local asymptotic normality. Theorem 5.2 and Eq. (5.9) give the tableau basis and source eigenvalues; Lemma 6.3 and §7.6 give thermal root modes, convergence, and geometric tails. | The present proof uses a joint spectral identification for fixed state and energy operators, then controls the optimized energy through finite cutoffs. The tableau description, fluctuation state, and geometric tail mechanism are inherited. |
| **Yadin, Morris, and Adesso, Nature Communications 12, 1471 (2021)**: [publisher](https://www.nature.com/articles/s41467-021-21620-7), [arXiv:2006.12482v2](https://arxiv.org/abs/2006.12482v2) | Quantum work advantages in exchange-symmetric gas mixing. Supplementary Note 1, Eqs. (25)–(28), gives the reversible stabilizer obstruction and its quantum-superposition escape. | The present classical comparison applies this mechanism to cyclic work from a nondegenerate iid passive source and obtains its exponentially vanishing bound. |
| **Mitsuhashi, Kaneko, and Sagawa, Physical Review X 12, 021013 (2022)**: [publisher](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.12.021013), [arXiv:2103.06060v2](https://arxiv.org/abs/2103.06060v2) | Complete passivity under a fixed connected compact group with a tensor-power representation; a generalized Gibbs characterization, including explicit work storage. | Here the permutation group and its representation change with copy number. Substituting $`S_n`$ for their fixed single-copy symmetry group does not give the present theorem. |
| **Watanabe and Takagi, Nature Communications 17, 1857 (2026)**: [publisher](https://www.nature.com/articles/s41467-026-69143-3), [arXiv:2504.12373v2](https://arxiv.org/abs/2504.12373v2) | Universal work extraction from unknown sources through thermal operations, with spectrum-estimation and Schur-based ingredients. | Bath access, a battery, and discarded systems define a different operation class. Symmetry of an input or averaged channel does not impose commutation with permutations on every system unitary. |
| **Watanabe, Chen, and Venkatesh, “Scaling law of asymptotic freedom in collective charging of quantum batteries,” arXiv:2606.10054v1 (2026)**: [primary](https://arxiv.org/abs/2606.10054v1) | Ergotropy-to-energy scaling for collectively charged states supported on the fully symmetric Hilbert space. | A full-rank iid source occupies many Schur sectors. Restricted discharge of that source differs from charging into the fully symmetric sector and evaluating its ergotropy. |

### Preparation and spectrum assumptions

The 2023 framework's high-temperature limit, Eqs. (69)–(72), gives a cold-bath energy reduction of order $`\sqrt n`$ from a maximally mixed preparation. The same uniform preparation gives zero work under any closed unitary. Cooling to a sector floor can discard entropy into a bath. For the [closing-gap theorem](../science/closing_population_gaps.md), a nonuniform limiting spectrum gives enough low-energy states to retain the entire input spectrum while approaching those floors in mean relative to the initial excitation. Its Section VI also identifies representation-space degeneracy as a possible source of nonclassical thermodynamic effects.

Boeyens, Yadin, and Nimmrichter study extraction after the collective two-bath evolution, published Eq. (15), with Schur-sector probabilities fixed by the initial preparation. Their passive-source example on p. 9 also has equal populations on the lasing transition. The closed extraction laws here keep the initial iid state unchanged before cyclic extraction. The oscillator law uses strict gaps and the closing-gap law allows ties within a nonuniform full-rank limit. Equation numbers here refer to the published 2025 article; its arXiv v1 numbers the bath evolution and full ergotropy as Eqs. (14) and (16).

### Random words and nearly equal populations

[Greene (1974)](https://scholarship.haverford.edu/mathematics_facpubs/172/) relates Young row sums to disjoint increasing subsequences. [Houdré and Litherland, Theorem 3.1](https://arxiv.org/pdf/1110.4570v4) formulate the path optimization for words. [Houdré and Xu, Theorem 3.1](https://arxiv.org/pdf/0901.4138v2) identify a Brownian shape limit for fixed letter probabilities, including ties. These shape results describe the distribution of the ground energies preserved by symmetry. They leave open the energy cost of fitting the whole spectrum into low-lying states.

The [closing-gap proof](../science/closing_population_gaps.md) bounds that cost using two tableau counts with the same small row gaps. Its suffix estimates also allow the letter probabilities to depend on the copy number, including gaps much larger than the inverse square root of the copy count but still tending to zero. At an exact qutrit tie the leading coefficient agrees with the [feedback comparison](../science/tied_qutrit_feedback.md), whose sharper residual term remains specific to that source.

### Approaching the uniform distribution

[Johansson, Theorem 1.6](https://arxiv.org/pdf/math/9906120v3) and [Kuperberg, Theorem 1](https://arxiv.org/pdf/math/9909104v3) give the uniform random-word shape limit. It is a counting law for the top row. To evaluate work we also need the energy assigned to each population rank inside its own sector. The [near-uniform proof](../science/near_uniform.md) derives that conditional sorting limit, proves a strict loss relative to global sorting and determines how the optimum changes as every population gap grows past the inverse square root scale.

The fixed-state result of Alicki and Fannes cannot by itself set the unrestricted coefficient when the state changes with copy count. We use their finite entropy bound and match it by unconditional quantiles or repeated smaller blocks. For the symmetric optimum, the exact finite spectra from Kahn and Guţă remain useful as the geometric ratios approach one. The [two simplex counts](../science/near_uniform.md#sorting-two-families-of-simplices) control the diverging ranks and give the arithmetic–geometric mean difference.

### Further proof ingredients

[Keyl and Werner, *Estimating the spectrum of a density operator*, Physical Review A 64, 052311 (2001)](https://doi.org/10.1103/PhysRevA.64.052311), supply the Schur probabilities and concentration of normalized Young shapes at the ordered source spectrum. The theorem here needs only convergence in probability. The [source locator table](../science/theorem_source_locators.md#schur-probabilities-and-concentration) records the relevant equations.

The explicit oscillator-mode swap uses the established relation between thermal populations and mode frequencies. [Brown, Friis, and Huber, *Passivity and practical work extraction using Gaussian operations*, New Journal of Physics 18, 113028 (2016)](https://doi.org/10.1088/1367-2630/18/11/113028), characterize Gaussian passivity and give the associated mode sorting. The [qutrit construction](../science/qutrit_example.md) is a directly evaluated lower bound on full ergotropy. Its simple swap is not claimed to be the global optimum. The precise comparison is in the [mode-swap source locator](../science/theorem_source_locators.md#the-elementary-mode-swap-witness).

## Related projects

The following projects study different operational resources. Commit links fix the compared versions.

| Repository and model | Commit pin | Relation to the present result |
|---|---|---|
| [Quantum-Work-Activation: science/model.md](https://github.com/GoGoKo699/Quantum-Work-Activation/blob/1d17a9f23cc729719ed171454ac6978528984e86/science/model.md) | [1d17a9f23c](https://github.com/GoGoKo699/Quantum-Work-Activation/commit/1d17a9f23cc729719ed171454ac6978528984e86) | Known near-Gibbs qutrit fuel and arbitrary copy-block unitaries; block sizes for activation or a fraction of asymptotic work as the distance from Gibbs shrinks. Here the permutation commutant restricts every unitary. The near-uniform crossover approaches infinite temperature with a fixed direction of population change. |
| [Collective-Work-Thresholds: science/model.md](https://github.com/GoGoKo699/Collective-Work-Thresholds/blob/79689300d19dc8cda1d8ddd3f02fd755ef1d0ee8/science/model.md) | [79689300d1](https://github.com/GoGoKo699/Collective-Work-Thresholds/commit/79689300d19dc8cda1d8ddd3f02fd755ef1d0ee8) | Near-Gibbs activation and useful-work thresholds for unrestricted copy-block unitaries with a fixed commensurate local spectrum. The present asymptotic restriction is the control symmetry, rather than the available copy-block size. |
| [Universal-Quantum-Work: science/model_theorem.md](https://github.com/GoGoKo699/Universal-Quantum-Work/blob/3fb8e9dca2eaec4c1ab449323820c2f97251c15b/science/model_theorem.md) | [3fb8e9dca2](https://github.com/GoGoKo699/Universal-Quantum-Work/commit/3fb8e9dca2eaec4c1ab449323820c2f97251c15b) | A source-independent thermal processor for unknown iid states, with Gibbs ancillas, an explicit battery, and discarding; its rate is relative-entropy free energy. This project concerns a known finite-dimensional source and closed cyclic system unitaries with exact permutation symmetry. |

## Operational scope

### Strong symmetry and channel covariance

The model requires $`[U,P_\pi]=0`$ for every particle permutation. Permutation covariance of the resulting channel is insufficient. For example, take any unrestricted work-extracting unitary $`V`$ and average its conjugates:

```math
\Phi(X)=\frac1{n!}\sum_{\pi}P_\pi V P_\pi^\dagger X P_\pi V^\dagger P_\pi^\dagger.
```

This channel is permutation covariant. On a permutation-invariant input with a permutation-invariant Hamiltonian, it has the same average output energy as $`V`$. Its individual Kraus operators generally do not commute with permutations. Allowing this weaker class would remove the work limitation. A random choice of an addressing pattern therefore remains an access resource even when the averaged channel has a symmetric description.

### Auxiliary systems

If an auxiliary system carries the trivial representation of particle permutations, a joint unitary obeying $`[V,P_\pi\otimes I_A]=0`$ preserves the system's Schur label. Its system-energy decrease is then bounded by the initial energy above the corresponding sector floor. For a fixed strictly ordered source the uniform $`O(1)`$ bound survives such auxiliaries even if they absorb entropy.

The exact ergotropy constant need not survive. A sufficiently large initially pure memory can receive the within-sector state while leaving the system in its sector ground state, changing the allowed spectrum transformation. The exact limiting constant is therefore stated for closed system unitaries. Catalysts, correlated return conditions, measurement records, and explicit work storage require their own operational assumptions.

An auxiliary carrying a nontrivial permutation representation can exchange representation charge with the system, so the system's Schur label need not remain fixed. A particle-addressing register or spatially resolved environment can supply this additional resource.

### Fixed parameters and fixed control classes

The oscillator and control-tolerance theorems assume fixed full rank, fixed strictly separated populations, a fixed finite local dimension, and a fixed nondegenerate energy spectrum. The [closing-gap law](../science/closing_population_gaps.md) addresses equal or shrinking gaps under exact control symmetry. A source prepared entirely in the fully symmetric subspace is also a different input resource.

Cyclic work means the mean decrease of system energy. Abstract access to every commuting unitary does not specify implementation time, interaction order, bandwidth, circuit complexity, or work-storage fluctuations. The [tolerance law](../science/approximate_permutation_symmetry.md) quantifies the distance of the final joint control from the symmetric group. The duration needed to realize that unitary with weak inhomogeneous controls depends on the dynamics of the control device.

Garcez, Damas, de Almeida and de Moraes Neto study [symmetry-breaking local channels in a Dicke Otto engine, §VI.6](https://arxiv.org/abs/2609.30132). Their Eq. (90) quantifies instantaneous leakage under local dissipative jumps from a particular symmetric spin sector. The present leakage bound concerns a closed unitary on full-rank iid fuel across many sectors and controls the optimal mean work over a norm ball. Boeyens, Yadin and Nimmrichter supply sectorwise ergotropy optimization for a bath-prepared steady state in the exactly symmetric class. The control-tolerance law retains fixed iid fuel and permits coherent transitions between sectors.

For a fixed strictly ordered source and a fixed partition into $`b`$ addressing classes, the product symmetry preserves a tuple of Schur labels and gives $`W\le bC`$. A sublinear number of permanently distinct classes cannot yield extensive work. The [partition formula](../science/control_classes.md) evaluates work up to a bounded total error. At each inverse temperature, the unrestricted relative-entropy expression loses a term determined by the conserved labels. The [conditional sorting proof](../science/class_sorting.md) matches this bound for arbitrary class sizes using [Raič's Berry–Esseen estimate](../science/theorem_source_locators.md#groups-of-copies) on both sides of the rank comparison.

Mitsuhashi and Tajima, [*A General Theory of Multi-Resource Theories Involving Finite-Group Asymmetry*](https://arxiv.org/abs/2609.40255), §VI.4, Theorem 14, show that a fixed finite symmetry group preserves asymptotic ergotropy per copy under the tensor-power action. For an ensemble of pairs, simultaneous exchange in every pair is one such action. Independent exchanges give a group of size $`2^b`$ for $`b`$ pairs. The difference matters even for passive iid fuel. The independent exchanges preserve full work density exactly when the purities agree with the equal-entropy thermal benchmark. [Jozsa and Mitchison](../science/theorem_source_locators.md#groups-of-copies) supply the entropy identity used to bound the first differing moment in higher dimensions.

[Changing classes between operations](../science/changing_classes.md) allows the sequence to break every shared exchange symmetry. The linear-span theorem in [Watrous, Theorem 7.11](https://jhwatrous.github.io/TQI.7.pdf) explains why each collective layer expands into product rotations. Controlling their total absolute coefficient is essential to the energy bound. Treating this expansion as a randomized protocol would discard the interference that enables extraction.

## Classical comparison and attribution

The [classical comparison](../science/classical_comparison.md) allows bijections of the product energy-basis strings that commute with all site permutations, optionally mixed independently or supplemented by compatible basis phases. Its work decays exponentially, up to a linear prefactor, for the fixed strictly passive iid source. The quantum work can converge to a positive constant.

Yadin, Morris, and Adesso's Supplementary Note 1 supplies the stabilizer obstruction and the quantum-superposition mechanism. The finite-copy sorting formula and the iid decay bound are the consequences developed here. This benchmark concerns the specified reversible classical controls; a bath, feedback with reset memory, or an averaged nonsymmetric addressing operation defines a different comparison.
