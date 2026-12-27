# Conditional sorting costs at most a constant

Here we prove the [work formula for a fixed partition](control_classes.md#the-partition-and-its-work). The central step counts source eigenvalues and available low-energy levels on the same scale. Both counts have a factor $`b^{-1/2}`$ when there are many classes. Keeping that factor in each estimate gives bounded error even when some classes are arbitrarily large.

## The common temperature

The independent permutation groups conserve a [tuple of Schur labels](consequences.md#a-fixed-partition-into-control-classes). Draw its entries $`\lambda_j`$ independently from $`P_{m_j}^p`$. Conditional on the tuple, an arbitrary unitary on the product of representation spaces is allowed. It acts identically on each copy in the multiplicity spaces. Implement the optimum as a direct sum of sorting permutations on orthonormal joint eigenbases, with no label readout.

Use [tableau occupations](schur_tableau_spectrum.md#tableau-occupation-coordinates) $`r_{ik}`$ in each class. The excitation energy above its conserved floor and the negative log population relative to its vacuum are

```math
\begin{aligned}
K_j&=\sum_{i\lt k}(E_k-E_i)r_{ik},\\
A_{0j}&=\sum_{i\lt k}\log(p_i/p_k)r_{ik}.
\end{aligned}
```

The conditional state $`q_j=q_{\lambda_j}(p)`$ has weights proportional to $`e^{-A_{0j}}`$. Its Gibbs counterpart $`h_{t,j}=q_{\lambda_j}(g_t)`$ has weights $`e^{-tK_j}/Z_j(t)`$. Write

```math
\begin{aligned}
Q&=\bigotimes_j q_j,\quad & H_t&=\bigotimes_j h_{t,j},\\
K&=\sum_j K_j, & L(t)&=\sum_j\log Z_j(t).
\end{aligned}
```

Thus $`H_t`$ denotes a **state** on the tuple. The expectation $`\mathbb E`$ always uses the source law for the labels. The entropy chain rule on the Schur direct sum gives

```math
t F_{m_j}(t)=\mathbb E D(q_j\Vert h_{t,j}).
```

Indeed, the conditional multiplicity states are identical maximally mixed states, so only the label and representation-space contributions remain. With $`M=\mathbb E\,\mathrm{Tr}(QK)`$, expansion gives

```math
\sum_j F_{m_j}(t)=M-\mathbb E\frac{S(Q)-L(t)}{t}.
```

Every final tuple state has entropy $`S(Q)`$. Nonnegative relative entropy to $`H_t`$ bounds its mean energy below by $`(S(Q)-L(t))/t`$. Thus $`W\le B`$. Differentiating the sum of the $`F_{m_j}`$ gives $`\mathbb E[S(Q)-S(H_t)]/t^2`$. The minimizer is the unique root

```math
\mathbb E S(Q)=\mathbb E S(H_t).
```

The Gibbs entropy decreases strictly on average since a nontrivial sector has positive probability and its entropy derivative is minus $`t`$ times its energy variance.

## Estimates uniform in the class sizes

At any fixed positive inverse temperature, all class spectra are subsets of the same lattice of nonnegative occupations, containing the vacuum. The [geometric bounds](schur_tableau_spectrum.md#uniform-excitation-and-energy-tails) imply uniform exponential moments for $`K_j`$ and the source surprise $`-\log q_j`$ under the source, and for $`K_j`$ under the Gibbs law on any compact positive temperature interval. Indeed each partition function is at least one, and adding a sufficiently small positive multiple of either statistic to the exponent still leaves convergent geometric series. This bounds conditional entropies, log partition functions, means and third absolute moments.

The minimizing inverse temperature lies in a single interval $`[a,c]`$ with $`0\lt a\lt c`$ for all partitions. For each finite class size the average Gibbs entropy starts at the mean log representation dimension, strictly above the source entropy, and tends to zero. For class size tending to infinity, [Schur concentration](fluctuation_limit.md#concentration-of-the-schur-distribution) and [finite-set inclusion](schur_tableau_spectrum.md#elementary-stabilization-of-every-finite-occupation-set) place each fixed occupation in a typical sector. Geometric domination then gives convergence of average conditional entropies to those of independent geometric modes. Their source ratios are $`p_k/p_i`$ and their Gibbs ratios are $`e^{-t(E_k-E_i)}`$. The limiting source entropy is finite and positive. The limiting Gibbs entropy ranges from infinity to zero. Choose two positive inverse temperatures bracketing that value, then enlarge the interval for the finitely many remaining sizes. These signs persist under summation over classes.

Call a label nontrivial when two successive row lengths differ. Its probability is bounded below uniformly in the class size. Each finite size admits the one-row label, and the probability of a nontrivial label tends to one for large sizes. If row $`i`$ is longer than row $`i+1`$, change the last entry of row $`i`$ in the vacuum tableau to $`i+1`$. This valid excitation and the vacuum each have probabilities bounded below under both laws, uniformly for $`t\in[a/2,2c]`$. Their energies and source surprises have fixed positive differences. Thus both the source surprise variance and Gibbs energy variance are bounded below on nontrivial labels.

## Two counts within the same tuple

Fix the minimizing $`t`$. Given the labels, sample an eigenvector from $`Q`$, with surprise $`A=-\log Q`$ evaluated at that vector and descending population rank $`R`$ (ties broken in any fixed order). Put

```math
u(t)=-L'(t),\quad x=\frac{A-L(t)}t,\quad z=x-u(t).
```

Here $`u(t)`$ is the Gibbs mean excitation in this tuple. The entropy equation gives $`\mathbb E z=0`$ when averaging over labels and vectors. The summands of $`z`$ are independent across classes with uniform exponential moments. Therefore $`\mathbb E z^2=O(b)`$ and for every fixed $`\delta\gt 0`$ the event $`|z|\gt\delta b`$ has exponentially small probability in $`b`$. To see the latter, the log moment-generating function of each centered summand is bounded above by a common constant times the squared argument near zero, by Taylor expansion and the exponential moments. Apply the exponential Markov bound with either sign. The same argument for label indicators shows that, except with exponentially small probability, at least a fixed positive fraction of the labels are nontrivial.

Fix any tuple with that fraction. Both conditional variances of the sums are of order $`b`$, and the sums of centered third absolute moments are $`O(b)`$. The [Berry–Esseen bound](theorem_source_locators.md#groups-of-copies) gives a uniform error $`O(b^{-1/2})`$ for standardized interval probabilities. It applies to independent, possibly unequal summands.

**Source count.** For an independent conditional draw with surprise $`A'`$, any interval of length one has probability at most $`C/\sqrt b`$ by the Gaussian density bound and Berry–Esseen. Count all vectors of surprise at most $`A`$ by weighting their source probabilities by $`e^{A'}`$. Splitting into unit intervals downwards from $`A`$ and summing the geometric bound gives

```math
R\le C_1 e^A/\sqrt b .
```

**Energy count.** Write $`N(y)`$ for the number of vectors of excitation at most $`y`$. For $`|y-u(t)|\le\delta_0 b`$ with sufficiently small fixed $`\delta_0\gt 0`$, choose $`s\in[a/2,2c]`$ satisfying $`u(s)=y`$. This is possible because $`-u'(s)=L''(s)`$, the conditional Gibbs variance, is at least $`c_0 b`$ throughout that interval. In particular $`|s-t|\le |y-u(t)|/(c_0 b)`$.

Under $`H_s`$ the probability of $`(y-h,y]`$ is at least $`c_1/\sqrt b`$ for a sufficiently large **fixed** width $`h`$ and large $`b`$. Indeed the standardized Gaussian mass there is at least a constant times $`h/\sqrt b`$ by the two variance bounds. Choose $`h`$ large enough to dominate the uniform Berry–Esseen error. This also covers lattice energies. Multiply by the smallest inverse Gibbs weight in this interval to get $`N(y)\ge c_1 e^{s(y-h)+L(s)}/\sqrt b`$. The function $`v\mapsto vy+L(v)`$ is minimized at $`s`$, and its second derivative is $`O(b)`$ on the enlarged interval. Taylor expansion and the bound on $`|s-t|`$ give

```math
N(y)\ge\frac{c_2}{\sqrt b}
\exp\!\left(ty+L(t)-C_2\frac{(y-u(t))^2}{b}\right).
```

**Matching ranks.** Choose $`D_0`$ with $`aD_0\gt 8C_2+|\log(C_1/c_2)|+1`$. Take

```math
y=x+D_0(1+z^2/b).
```

On $`|z|\le\delta b`$, choose $`\delta`$ small enough that $`D_0\delta\le1`$ and $`2\delta\lt\delta_0`$. Then for large $`b`$ the energy count applies and $`(y-u(t))^2/b\le 8z^2/b+2D_0^2/b`$. Substitution gives $`N(y)\ge R`$, since $`tx+L(t)=A`$. The matched powers of $`b`$ cancel, and the sorted energy of the draw is at most $`y`$.

## Exceptional events and the total error

There is a deterministic bound that avoids any factor proportional to the largest class size. Write $`\beta_{\min}`$ for the smallest adjacent inverse temperature $`\log(p_i/p_{i+1})/(E_{i+1}-E_i)`$. Every vector at least as probable as the sampled one has $`\beta_{\min} K\le\sum_j A_{0j}\le A`$. The first inequality follows by telescoping the adjacent slopes, the second from vacuum normalization. There are at least $`R`$ such vectors. Hence the sorted energy is always at most $`A/\beta_{\min}`$.

The sorted energy and $`x`$ thus have second moments $`O(b^2)`$, independently of $`n`$. Cauchy–Schwarz bounds the contribution of exceptional events to their expected difference by $`O(b e^{-c' b})`$ for some $`c'\gt 0`$. On the remaining event the excess is bounded above by $`D_0(1+z^2/b)`$, with uniformly bounded expectation. The sorted final mean excitation is at most $`\mathbb E x+O(1)`$. Since $`M-\mathbb E x=B`$, this gives the work formula. Bounded values of $`b`$ can be absorbed into the constant using $`B=O(b)`$.

## Many large classes

On $`[a,c]`$ each $`F_m(t)`$ is uniformly bounded and, for non-Gibbs fuel, uniformly bounded away from zero. For finite $`m`$, a one-row sector has positive probability and its vacuum-to-single-excitation ratios detect every departure from a common temperature. As $`m\to\infty`$ the same domination as above gives the limit

```math
F_\infty(t)=D(\tau_\infty\Vert \gamma_t)/t,
\qquad \gamma_t\propto e^{-tK_\infty},
```

with the [fluctuation state and energy](model_and_main_theorem.md#fluctuation-state). The convergence is uniform on the compact interval by the uniform derivative bound from the entropy formula. This limit is positive there by the same ratio test. Compactness gives the assertion.

Consequently $`W=\Theta(b)`$ as $`b\to\infty`$ for arbitrary sizes. If also the smallest size tends to infinity, $`W/b\to\min_t F_\infty(t)`$, the energy difference between the fluctuation state and its equal-entropy Gibbs state. Jointly sorting many classes therefore leads to a thermal comparison even though each allowed operation is closed. With just one growing class the bounded error need not vanish, and the [single-class theorem](fluctuation_limit.md) gives the actual finite limit.

[Work formula and moment test](control_classes.md) · [Science overview](README.md)
