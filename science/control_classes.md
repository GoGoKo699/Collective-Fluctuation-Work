# When can groups of copies yield all the work?

A controller distinguishes pairs of sites but treats the two sites in each pair identically. Does that exchange symmetry cost work even if the pairs can interact? The answer depends on the **purity** of the fuel compared with a thermal state of the same entropy. If the purities agree, the loss stays bounded as the ensemble grows. If they differ, it is extensive. Larger groups test higher moments.

## The partition and its work

Keep the [fixed source](model_and_main_theorem.md) with strictly decreasing positive populations $`p`$, increasing nondegenerate energies $`E`$ and fixed dimension $`d`$. Take $`p`$ non-Gibbs. Partition the $`n`$ iid copies into $`b`$ nonempty classes of sizes $`m_1,\ldots,m_b`$. The closed cyclic unitary can couple all classes arbitrarily but must commute with every permutation **independently inside each class**. There are no baths, records or ancillas. [Changing the partition between layers](changing_classes.md) is a separate resource.

Write $`W`$ for the optimal mean energy decrease. Use natural logs for entropy $`S`$ and relative entropy $`D`$. Let $`g_t`$ be the Gibbs vector proportional to $`e^{-t E_i}`$ at inverse temperature $`t\gt 0`$. Denote the [Schur label law](schur_tableau_spectrum.md) on $`m`$ copies of $`x`$ by $`P_m^x`$ and its conditional representation-space state by $`q_\lambda(x)`$. Define

```math
\begin{aligned}
F_m(t)&=\frac{mD(p\Vert g_t)-D(P_m^p\Vert P_m^{g_t})}{t},\\
B&=\min_{t\gt 0}\sum_{j=1}^b F_{m_j}(t).
\end{aligned}
```

**Work formula.** A constant $`C_0(p,E)`$ independent of all class sizes, their number and $`n`$ satisfies

```math
0\le B-W\le C_0(p,E).
```

The error bounds **total** work. With many classes of one size $`m`$, the limiting work per site is $`\min_t F_m(t)/m`$. For unequal sizes minimize the sum at a common temperature because energy and entropy can move between classes inside each conserved tuple of labels. The [proof of the bounded error](class_sorting.md) constructs an allowed unitary by sorting within each tuple. Its description length and implementation time are unrestricted.

## The first unequal moment

Let $`g=g_{t_0}`$ be the unique positive-temperature Gibbs vector with $`S(g)=S(p)`$. Its entropy decreases continuously from $`\log d`$ to zero as inverse temperature increases. The [unrestricted work per site](../references/RELATED_WORK.md#unrestricted-work-activation) tends to $`\Delta=(p-g)\cdot E\gt 0`$. For any finite ensemble, $`n\Delta`$ is an upper bound by the Gibbs variational principle.

Let $`k_*`$ be the smallest integer $`k\ge 2`$ for which $`\sum_i p_i^k\ne\sum_i g_i^k`$. Count the sites in classes of at least that size,

```math
N_*=\sum_{j:\,m_j\ge k_*}m_j .
```

**Criterion.** For a constant $`c(p,E)\gt 0`$,

```math
c(p,E)N_*\le n\Delta-W\le \Delta N_*+C_0(p,E).
```

Thus the full work density is achieved exactly when $`N_*/n\to 0`$. For size two the deciding statistic is purity. For size three both purity and the third moment must agree. This test concerns limiting density. Finite-copy optima can differ.

**Why moments matter.** Tracing a permutation against $`x^{\otimes m}`$ gives the product of $`\sum_i x_i^k`$ over its cycles of lengths $`k`$, by summing basis indices along each cycle. The Schur decomposition gives the same trace as the label-law average of irreducible characters divided by their dimensions. Distinct irreducible characters are linearly independent by character orthogonality. Permutations with one nontrivial cycle and fixed points test every length up to $`m`$. Consequently the two label laws agree precisely when all moments through $`m`$ agree.

**Necessity.** Split each class of size $`m\ge k_*`$ into $`\lfloor m/k_*\rfloor`$ disjoint subgroups of $`k_*`$ sites and leave any remainder aside. A permitted unitary commutes with the subgroup permutations and hence with their Schur label projectors. The joint law of these labels is unchanged. The input law factors across subgroups, as does the law under $`g^{\otimes n}`$. For any allowed final state $`\sigma`$ with work $`W_\sigma`$, entropy conservation gives

```math
D(\sigma\Vert g^{\otimes n})=t_0(n\Delta-W_\sigma).
```

Data processing under this hypothetical measurement bounds the left side below by the number of subgroups times $`D(P_{k_*}^p\Vert P_{k_*}^g)\gt 0`$. Since $`\lfloor m/k_*\rfloor\ge m/(2k_*)`$, this gives the lower bound with $`c=D(P_{k_*}^p\Vert P_{k_*}^g)/(2k_*t_0)`$. No measurement is made during extraction.

**Sufficiency.** For a smaller class the two label laws agree. In the entropy of a Schur direct sum, the entropy of the label and the expected log dimension of the permutation multiplicity therefore cancel when comparing the two sources. Their total entropies also agree. Thus the average conditional entropies of $`q_\lambda(p)`$ and $`q_\lambda(g)`$ agree. By the [temperature condition](class_sorting.md#the-common-temperature), $`t_0`$ minimizes every such class contribution, with $`F_m(t_0)=m\Delta`$. Leave the other sites untouched. Sorting the smaller classes jointly recovers at least $`(n-N_*)\Delta-C_0`$. If there are none, zero work already suffices for this bound.

## The largest possible class with full recovery

Always $`k_*\le d-1`$. If powers through $`d-1`$ agreed, Newton's identities would fix every coefficient of $`\prod_i(x+p_i)`$ except the constant term. By direct integration, using equal total masses,

```math
S(p)-S(g)=\int_0^\infty
\log\frac{\prod_i(x+p_i)}{\prod_i(x+g_i)}\,dx .
```

This is the [entropy identity of Jozsa and Mitchison](theorem_source_locators.md#groups-of-copies). If the constant terms differed, the integrand would have one strict sign. Equal entropy forces identical polynomials, hence identical ordered populations.

The bound is sharp. Fix any strictly decreasing $`g`$ in dimension $`d\ge 3`$. Preserve mass, powers of orders 2 through $`d-2`$ and entropy. The gradient rows at $`g`$ are, up to invertible row operations, evaluations of $`1,x,\ldots,x^{d-3},\log x`$. A nonzero combination cannot vanish at $`d`$ distinct positive arguments. If the logarithm has nonzero coefficient, differentiating $`d-2`$ times leaves a function of one strict sign, contradicting Rolle's theorem. Otherwise use the polynomial degree. The implicit function theorem gives a one-dimensional family through $`g`$ in the strictly ordered positive region. Every other nearby member is non-Gibbs for these energies and has $`k_*=d-1`$. Thus even groups of $`d-2`$ sites can retain the full density. For qutrits any fixed group size above one costs a positive density.

## A four-level fuel

Set $`g=(0.54,0.30,0.145,0.015)`$ and $`E_i=-\log g_i`$. Use $`p=(0.46,x,y,z)`$ with the same purity and entropy as $`g`$. For each $`x`$ in $`[0.43010,0.43012]`$, determine the larger root $`y`$ and smaller root $`z`$ by

```math
y+z=0.54-x,\qquad
y^2+z^2=\sum_i g_i^2-0.46^2-x^2.
```

Both roots stay positive and distinct in this interval with $`x\gt y`$. The entropy difference is negative at the left endpoint and positive at the right, as [verified by interval bounds](../verification/README.md#groups-of-copies). Take a root of the entropy equation in the interval. Numerically the resulting populations are approximately $`(0.46,0.43010724,0.06542373,0.04446903)`$.

| Fixed control classes | Limiting work per site, rounded |
|---|---:|
| Singletons | 0.07744843 |
| Pairs | 0.07744843 |
| Triples | 0.07735624 |

Both sources give symmetric-pair probability 0.701425. Their three-site label laws differ. The strict loss for triples follows from the criterion even without computing the decimal rates. Each row permits entangling different classes. Processing isolated pairs separately would give only about 0.01208 per site.

[Proof of the formula](class_sorting.md) · [Changing classes](changing_classes.md) · [Science overview](README.md)
