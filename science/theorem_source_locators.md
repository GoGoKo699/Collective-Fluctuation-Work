# Theorem source locators

These are the primary sources needed to audit the mathematical dependency chain. Equation and page locators below refer to the explicitly linked arXiv versions. The broader thermodynamic novelty comparison belongs in the separate literature account.

## Exact representation-theory ingredients

**Jonas Kahn and Mădălin Guţă, “Local asymptotic normality for finite dimensional quantum systems,” Communications in Mathematical Physics 289, 597–652 (2009).** [DOI](https://doi.org/10.1007/s00220-009-0787-3); [arXiv:0804.3876v1](https://arxiv.org/abs/0804.3876v1); [primary PDF](https://arxiv.org/pdf/0804.3876v1).

| Locator in the preprint | Ingredient used here |
|---|---|
| Theorem 5.2, p. 27 | Semistandard tableaux index a generally nonorthogonal basis of the irrep. |
| Paragraph following Theorem 5.2, p. 27 | Coordinates $`m_{ij}`$ count entries $`j`$ in row $`i`$. |
| Eq. (5.9), p. 28 | Exact diagonal-state eigenvalues are a highest-weight factor times $`\prod_{i\lt j}(p_j/p_i)^{m_{ij}}`$. |
| Lemma 6.3, p. 34 | Uniform convergence of typical block states to the oscillator thermal state. |
| Section 7.6, pp. 57–59; Eqs. (7.37)–(7.44) | Product geometric root modes, normalization estimates, finite-occupation inclusion, geometric tails, and the nonorthogonality issue. |

The present proof uses weight-space orthogonalization only for the joint spectrum of fixed diagonal state and energy operators. It does not identify this exact spectral isometry with the paper's approximate channel for rotated statistical models.

## Schur probabilities and concentration

**Michael Keyl and Reinhard F. Werner, “Estimating the spectrum of a density operator,” Physical Review A 64, 052311 (2001).** [DOI](https://doi.org/10.1103/PhysRevA.64.052311); [arXiv:quant-ph/0102027v1](https://arxiv.org/abs/quant-ph/0102027v1); [primary PDF](https://arxiv.org/pdf/quant-ph/0102027v1).

| Locator in the preprint | Ingredient used here |
|---|---|
| Section II, Eqs. (2)–(4), p. 2 | Schur–Weyl decomposition and the two commuting representation actions. |
| Eq. (10), p. 2 | The distribution of normalized Young shapes converges to the point mass at the state spectrum. |
| Eq. (17), p. 3 | Sector probability equals the representation character times the permutation-irrep dimension. |

Only convergence in probability is needed; the stronger large-deviation result in that paper is not required for the theorem as stated.

## The elementary mode-swap witness

**Eric G. Brown, Nicolai Friis, and Marcus Huber, “Passivity and practical work extraction using Gaussian operations,” New Journal of Physics 18, 113028 (2016).** [DOI](https://doi.org/10.1088/1367-2630/18/11/113028); [arXiv:1608.04977v2](https://arxiv.org/abs/1608.04977v2); [primary PDF](https://arxiv.org/pdf/1608.04977v2).

Theorem 1, p. 3, orders thermal mode populations against frequencies in the Gaussian-passivity criterion. Proof step (P4), p. 5, especially Eqs. (25)–(27), describes the relevant beam-splitter sorting. The qutrit witness in this project is a direct occupation-coordinate swap; its work is calculated explicitly and is not claimed to equal the full ergotropy.

## Random words and Young shapes

[Greene, *An extension of Schensted’s theorem* (1974)](https://scholarship.haverford.edu/mathematics_facpubs/172/) gives the disjoint-subsequence characterization. For the weakly increasing word convention, see [Houdré and Litherland, arXiv:1110.4570v4](https://arxiv.org/pdf/1110.4570v4), Theorem 3.1 and its proof in Section 3. The [closing-gap proof](closing_population_gaps.md#counting-the-initial-excitation) derives the ordered-subset version and estimates the gain over a constant path.

[Houdré and Xu, arXiv:0901.4138v2](https://arxiv.org/pdf/0901.4138v2), Theorem 3.1 and Remark 3.2(ii), supply the fixed-probability shape comparison used for the tied qutrit. For varying probabilities the proof uses the invariance principle directly on bounded steps. The [numerical crossover check](../verification/README.md#closing-population-gaps) uses the mean-maximum consequence of [Spitzer's identity](https://doi.org/10.1090/S0002-9947-1956-0079851-X) on successively finer Gaussian walks.

## The uniform word limit

[Kurt Johansson, *Discrete orthogonal polynomial ensembles and the Plancherel measure*, Theorem 1.6, Eq. (1.24)](https://arxiv.org/pdf/math/9906120v3) gives the fixed-length uniform-word shape limit. His scaled coordinates divide row deviations by $`\sqrt{2n/d}`$. The [sector integral](near_uniform.md#the-sector-integral) uses $`\sqrt n`$, yielding the Gaussian exponent $`-d\Vert L\Vert_{2}^2/2`$ on the trace-zero hyperplane. Equation (1.25) instead randomizes the word length. [Greg Kuperberg, Theorem 1](https://arxiv.org/pdf/math/9909104v3) gives the traceless matrix formulation.

The conditional law of the lower rows, the convergence of the sorted energy and the strict comparison with unrestricted work are proved [in the near-uniform account](near_uniform.md#why-conditional-sorting-survives-the-limit). [Alicki and Fannes, Eq. (16)](https://arxiv.org/pdf/1211.1209v2) supply the unrestricted upper bound at every finite copy count.

## Groups of copies

- [Raič, arXiv:1802.06475v4](https://arxiv.org/pdf/1802.06475v4), Theorem 1.1, Eq. (1.2). In dimension one, center the independent summands and divide each by the total standard deviation. For each interval the error against standard Gaussian mass is at most 58 times the sum of the normalized absolute third moments. The [sorting proof](class_sorting.md#two-counts-within-the-same-tuple) supplies the uniform conditional variance and moment bounds for unequal class sizes.
- [Jozsa and Mitchison, arXiv:1404.7694v1](https://arxiv.org/pdf/1404.7694v1), Eqs. (13) and (15). The half-axis entropy integral and its positive partial derivatives explain why matching all lower elementary symmetric functions and entropy determines the last coefficient. The [moment criterion](control_classes.md#the-largest-possible-class-with-full-recovery) uses this identity and constructs spectra reaching the threshold.
- [Watrous, Chapter 7](https://jhwatrous.github.io/TQI.7.pdf), Theorem 7.11, Eq. (7.69), gives the span by tensor powers of local unitaries. The [changing-class argument](changing_classes.md#from-one-layer-to-a-sum-of-rotations) derives the coefficient bound from Schur orthogonality and counts the invariant matrix-unit orbits.

## Attribution boundary

Schur–Weyl duality, tableau spectra, root-mode limits, geometric tail control, passive spectral sorting, and oscillator mode sorting are inherited ingredients. The [closing-gap theorem](closing_population_gaps.md) uses the classical Weyl dimension formula with injections that preserve tableau excitation to bound the cost of sorting near the sector floors. The fixed-source theorem concerns the complete cyclic-unitary work optimization under a fixed global permutation commutant: a uniform bound, an exact finite fluctuation-work limit, its Gibbs criterion, and the resulting consequences for fixed control classes. The supplied proofs of passive rearrangement and finite-cutoff certification make the energetic limit self-contained; they are not claims that spectral rearrangement itself is new.
