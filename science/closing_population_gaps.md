# When populations approach a tie

How much of the energy above a conserved Schur sector's ground state can a closed unitary recover? As some populations approach equality, **the recoverable fraction tends to one** after averaging over the sectors. This requires a nonuniform limiting source. The gain can grow like the square root of the number of copies even with exact permutation symmetry.

## Work law

Use the [cyclic control model](model_and_main_theorem.md). Fix the dimension $`d`$ and strictly increasing energies $`E_i`$. At each $`n`$ supply $`n`$ iid copies with known, nonincreasing positive populations $`p=p(n)`$. Let $`p\to p^*`$, with every limit population positive, at least two equal, and at least two different. Consecutive equal entries of $`p^*`$ form a cluster, with singletons included. Define

```math
\begin{aligned}
\delta_i&=p_i-p_{i+1},\qquad \delta=\min_i\delta_i,\\
L&=\min\{\sqrt n,1/\delta\},\qquad 1/0=\infty.
\end{aligned}
```

Draw the Young shape $`\lambda`$ from the [Schur distribution](schur_tableau_spectrum.md#schur-reduction-of-the-optimization). Each allowed unitary preserves this label and the lowest energy in its sector is $`\lambda\cdot E`$. Write $`A_n`$ for the initial mean excitation above these floors. Then

```math
\begin{aligned}
A_n&=np\cdot E-\mathbb E[\lambda\cdot E]=\Theta(L),\\
0&\le A_n-W_n^{\mathrm{sym}}=O(L^{1-\epsilon}).
\end{aligned}
```

One can take $`\epsilon=(R-R_0)/(8R)`$, where $`R=\binom d2`$ and $`R_0`$ counts pairs in a common cluster. Constants may depend on the fixed energies, dimension and limiting spectrum. No rate of convergence to that spectrum or ratio of closing gaps is prescribed. The difference on the second line is the optimal mean **final** excitation. The power in this upper bound need not be sharp. Since $`L\to\infty`$, the work is asymptotic to $`A_n`$.

For example, if the smallest gap scales as $`n^{-1/3}`$, the work has order $`n^{1/3}`$. A gap of order $`n^{-1/2}`$ or smaller gives order $`\sqrt n`$. An [isolated pair](#the-isolated-pair-crossover) has an explicit crossover coefficient. For a fixed uniform source, the state is proportional to the identity and the work vanishes identically. Its initial excitation still has order $`\sqrt n`$, as the first part of the proof below shows. This explains the nonuniformity requirement in the second part. For the crossover along a fixed direction approaching the uniform source, see [when every population approaches equality](near_uniform.md).

## Counting the initial excitation

Sample an eigenvector in the [tableau description](schur_tableau_spectrum.md#tableau-occupation-coordinates) with its population weight. Let $`w_a`$ count symbols $`a`$ and $`m_{ab}`$ count occurrences of $`b`$ in row $`a\lt b`$. The joint law of the tableau and shape is that of row insertion on a random iid word of law $`p`$. Indeed, Robinson–Schensted–Knuth insertion preserves letter counts. Each semistandard insertion tableau has as many standard recording tableaux as the sector's permutation multiplicity, and every such word has weight $`p^w`$.

Write $`D_0=D_d=0`$. The [weight identity](schur_tableau_spectrum.md#tableau-occupation-coordinates) and summation by parts give

```math
\begin{aligned}
D_i&=\sum_{a\le i}(\lambda_a-w_a)
     =\sum_{a\le i\lt b}m_{ab},\\
X&=(w-\lambda)\cdot E=\sum_{i=1}^{d-1}\omega_iD_i,\\
\omega_i&=E_{i+1}-E_i,\qquad A_n=\mathbb E X.
\end{aligned}
```

**A path for each row sum.** By [Greene's theorem for words](theorem_source_locators.md#random-words-and-young-shapes), the first $`i`$ rows contain as many boxes as a longest union of $`i`$ disjoint weakly increasing subsequences. Equivalently, choose an increasing tuple of $`i`$ distinct symbols at each position. Each coordinate must be nondecreasing in time. Score one whenever the current letter is in the tuple. The maximum score is that row sum.

To see this, group scored positions by coordinate. Conversely, start at $`A=(1,\ldots,i)`$. For each selected letter $`x`$, replace the rightmost coordinate at most $`x`$ by $`x`$ and score the updated tuple. Skip unselected positions. If this rule failed, the first coordinate would already exceed $`x`$. Trace its last strict increase to a letter $`y\gt x`$. If there is a next coordinate, it already exceeded $`y`$ then. Trace its last strict increase in turn and continue through the final coordinate. Each traced value exceeds its coordinate's starting index, so each required increase exists. Reading back in chronological order gives $`i+1`$ strictly decreasing selected letters, impossible in the chosen subsequences. This proves the equivalence.

**A uniform moment bound.** The constant tuple $`A`$ scores $`\sum_{a\le i}w_a`$, so $`D_i`$ is the largest gain over this path. Once a path leaves $`A`$, it stays away on a suffix of some length $`m`$. Every other tuple loses at least $`\delta_i`$ in one-step mean. The path has at most $`1+i(d-i)`$ constant pieces.

Let $`Z_K`$ be the largest absolute centered count for one letter on any suffix of length at most $`K`$, maximizing over letters too. Every segment count is a difference of suffix counts. Thus simultaneously for all paths of suffix length $`m\le K`$, the gain is at most $`C_d Z_K-m\delta_i`$. This bound permits the path to depend on the word. The maximal Hoeffding bound for the reversed partial sums and a union bound give

```math
\Pr(Z_K\ge t)\le 2d\exp(-2t^2/K).
```

Taking $`K=n`$ gives $`\mathbb E D_i^2=O(n)`$. For $`n\delta_i^2\gt1`$, put $`m_0=\lceil\delta_i^{-2}\rceil`$. Suffixes through $`m_0`$ contribute at most $`O(m_0)`$ to the second moment. On $`s\lt m\le 2s`$ with $`s=2^j m_0`$, the positive gain is bounded by $`(C_d Z_{\min(2s,n)}-s\delta_i)_+`$. Integrating the tail bounds its second moment by $`C s\exp(-c_0s\delta_i^2)`$ for constants $`C,c_0\gt0`$. Summing over the blocks yields

```math
\mathbb E D_i^2\le C\min(n,\delta_i^{-2}),
\qquad \mathbb E X^2=O(L^2).
```

The same proof works for a suffix compared with any fixed tuple if all competing tuples lose at least the stated drift. In particular, entries crossing cluster boundaries have total count with bounded second moment. Each is counted by at least one $`D_i`$ where the limiting gap is positive.

**A matching lower bound.** Choose an index with $`\delta_i=\delta`$. On the last $`\lfloor L^2\rfloor`$ positions either retain $`A`$ or switch to $`A'=(1,\ldots,i-1,i+1)`$. The gain after choosing the better option is the positive part of a sum of bounded independent steps with mean $`-\delta`$ and variance $`p_i+p_{i+1}-\delta^2`$. Along every subsequence one can pass to a fixed minimizing index and $`L\delta\to v\in[0,1]`$. After division by $`L`$ the sum has a Gaussian limit with mean $`-v`$ and strictly positive variance. Bounded second moments give convergence of positive-part means. Every such limit is positive, proving $`\mathbb E X=\Theta(L)`$.

## Fitting the populated spectrum near the floor

The floor bounds the work from above. To approach it, a sector unitary needs enough low-energy vectors to receive almost all the population. A small row gap can severely reduce their number. The same gap also reduces the number of populated vectors that need moving.

Set

```math
r=\lfloor L^{1-\epsilon}\rfloor,\quad
K=\lceil L^{1+\epsilon}\rceil,\quad
J=\lceil L^\epsilon\rceil .
```

Call an input typical if it has at most $`K`$ off-diagonal entries (symbols larger than their row index), at most $`J`$ such entries crossing clusters, and every shape gap at a cluster boundary exceeds $`r`$. The exceptional probability is $`O(L^{-2\epsilon})`$. Indeed the total off-diagonal count is at most $`\sum_iD_i`$, so the two count bounds follow by second moments. Also $`\lambda_i=w_i+D_i-D_{i-1}`$ and $`\mathbb E(w_i-np_i)^2=O(n)`$. A boundary gap has a linear deterministic separation in $`np`$, giving a failure probability $`O(1/n)`$ by Chebyshev.

### How to shorten rows without losing tableaux

For a shape on $`s`$ letters, clip the adjacent row gaps at a positive integer $`k`$ and set the last row length to zero. For a pair $`a\lt b`$ with original difference $`h_{ab}=\lambda_a-\lambda_b`$, the new difference lies between $`\min(k,h_{ab})`$ and $`s\min(k,h_{ab})`$. The following two injections keep all off-diagonal counts unchanged.

- Every tableau on the clipped shape embeds into the original. To increase gap $`i`$ by one, prepend the natural symbol $`a`$ to each row $`a\le i`$. Adjacent extended rows shift together. At the boundary the upper row entries decrease weakly in their old positions, preserving strict columns.
- Every original tableau with at most $`k`$ off-diagonal entries embeds into the clipped shape. Remove complete columns of height $`s`$, whose entries must be natural. Whenever gap $`i`$ exceeds $`k`$, remove the first natural symbol in every row through $`i`$. All these rows have length greater than $`k`$ before removal. Row $`i`$ still has at least $`\lambda_{i+1}`$ natural entries after removal, so strictness at the boundary survives. Repeat to the prescribed gaps.

The fixed shape and off-diagonal counts determine each tableau, hence both maps are injective. By the Weyl dimension formula the number of tableaux on any shape $`\mu`$ with this alphabet is

```math
\prod_{a\lt b}\left(1+\frac{\mu_a-\mu_b}{b-a}\right).
```

It follows that the number on the clipped shape lies within dimension-dependent constant factors of $`\prod_{a\lt b}(1+\min(k,h_{ab}))`$. This also works inside a single cluster after relabeling its consecutive alphabet from one.

For instance, clipping $`(8,8,1)`$ at two gives $`(2,2,0)`$, since the original first gap is zero. The dimension is six. On energies $`(0,1,2)`$ the original shape has just 24 vectors through excitation eight. Replacing both gaps by two would predict 27 vectors there, exceeding the true capacity. The [finite checks](../verification/README.md#closing-population-gaps) reconstruct these counts by interlacing.

### Two counts in the same sector

Write $`I`$ for the pairs in a common cluster and $`Q=R-R_0`$ for the number of other pairs. In a shape satisfying the boundary conditions, clip globally at $`r`$ and embed back. This gives a set of target vectors of size at least

```math
N_{\rm out}\ge c_1 r^Q
  \prod_{(a,b)\in I}(1+\min(r,h_{ab})).
```

All pairs from distinct clusters have $`h_{ab}\gt r`$. The clipped shape contains at most $`Rr`$ boxes, so every target has excitation at most $`(E_d-E_1)Rr`$ after embedding.

For the typical input count, first fix all cross-cluster entries in at most $`(1+J)^Q`$ ways by specifying their counts. Delete these symbols from the ends of their rows. The remaining rows of each cluster form a tableau on its own alphabet. Indeed, a retained lower entry has a smaller symbol above it, still in the cluster if those two rows belong to the cluster. This ensures weakly decreasing remaining lengths and strict columns. Row lengths have changed by at most $`J`$, and the remaining off-diagonal count is at most $`K`$. Clipping separately at $`K`$ gives

```math
\begin{aligned}
N_{\rm in}&\le C(1+J)^Q\prod_{(a,b)\in I} F_{ab},\\
F_{ab}&=1+\min(K,h_{ab}+J).
\end{aligned}
```

Each $`F_{ab}`$ is at most $`(1+J)(1+K/r)(1+\min(r,h_{ab}))`$, by splitting at $`h_{ab}=r`$. Thus *the same small-gap factors cancel*. The ratio of the counts is at most a constant times

```math
L^{\epsilon R+2\epsilon R_0-(1-\epsilon)Q}=o(1),
```

since $`Q\gt0`$ and $`\epsilon=Q/(8R)`$. No lower bound on a gap internal to a cluster is needed.

### The closed unitary

In each suitable sector, pair each typical input outside the target set with a distinct target outside the typical set. The counts guarantee these pairs exist for all sufficiently large $`n`$. Swap each pair, fixing every other vector. Act identically on the permutation multiplicities and take the direct sum over sectors. This is one allowed ensemble unitary.

Typical inputs finish at excitation $`O(r)`$. Exceptional inputs that move land at excitation $`O(K)`$, so they cost $`O(K L^{-2\epsilon})`$ on average. Those left fixed cost at most $`O(L^{1-\epsilon})`$ by Cauchy–Schwarz and the second moment of $`X`$. These terms prove the claimed residual estimate. The construction uses no measurement or entropy sink. It bounds mean energy with unrestricted commuting controls and gives no circuit depth or power bound.

## The isolated pair crossover

Suppose only gap $`i`$ closes. Write $`c=p_i^*=p_{i+1}^*`$ and $`\omega=\omega_i`$. When $`\sqrt n\,\delta_i\to u\lt\infty`$,

```math
\begin{aligned}
W_n^{\mathrm{sym}}/\sqrt n &\longrightarrow \omega F_c(u),\\
F_c(u)&=\mathbb E\max_{0\le t\le1}
  (\sqrt{2c}\,B_t-ut),
\end{aligned}
```

where $`B`$ is standard Brownian motion. Let $`a=u/\sqrt{2c}`$, and write $`\phi,\Phi`$ for the standard normal density and distribution function. Then for $`u\gt0`$,

```math
\begin{aligned}
F_c(u)&=\sqrt{2c}\,\phi(a)-u\Phi(-a)\\
&\quad+\frac c u(2\Phi(a)-1),\\
F_c(0)&=2\sqrt{c/\pi}.
\end{aligned}
```

For $`\delta_i\to0`$ with $`\sqrt n\,\delta_i\to\infty`$, the equivalent is $`W_n^{\mathrm{sym}}\sim\omega c/\delta_i`$.

**Proof.** The tuples $`A,A'`$ used for the lower bound are the first two in coordinatewise order. Every remaining tuple dominates $`A'`$ and loses a fixed positive mean relative to it for all large $`n`$. Indeed it must omit an index before $`i`$ or include one beyond $`i+1`$, crossing a separated gap. Once reached, those tuples occupy a suffix. Replacing that suffix by $`A'`$ loses at most a bounded amount in expectation by the suffix estimate. Therefore $`\mathbb E D_i=\mathbb E M_n+O(1)`$, where $`M_n`$ is the maximum of the reversed walk including time zero. A step is $`+1`$ on symbol $`i+1`$, $`-1`$ on symbol $`i`$ and zero otherwise. All other row surpluses have bounded means.

Scale time by $`n`$ and space by $`\sqrt n`$ in the finite-$`u`$ regime. The invariance principle for bounded independent increments gives the displayed drifted Brownian motion, since the step variance tends to $`2c`$. The maximum is continuous in the uniform norm, and the second-moment estimate gives convergence of its mean. For $`x\ge0`$, drifted reflection gives the tail of the limiting maximum,

```math
\Phi\!\left(-\frac{x+u}{\sqrt{2c}}\right)
+e^{-ux/c}\Phi\!\left(\frac{u-x}{\sqrt{2c}}\right).
```

Integrating the first term yields the first two terms of $`F_c(u)`$. Integration by parts in the second gives the remaining term. At zero drift the maximum has the half-normal law. In particular $`c=1/5`$ and $`\omega=1`$ give $`2/\sqrt{5\pi}=0.5046265044\ldots`$, agreeing with the [tied qutrit](tied_qutrit_feedback.md) and its finer residual analysis.

In the large-drift regime scale time by $`\delta_i^{-2}`$ and multiply the walk by $`\delta_i`$. On each fixed time interval the limit has drift $`-1`$ and variance rate $`2c`$. The available scaled time tends to infinity. Beyond scaled time $`T\ge1`$, the positive maximum has scaled second moment at most $`C\sum_{j\ge0}2^jT\exp(-c_0 2^j T)`$ by the dyadic suffix estimate. This tends to zero as $`T`$ increases. The infinite-horizon Brownian maximum has tail $`e^{-x/c}`$ by letting time grow in the reflection formula, hence mean $`c`$.

The same walk argument applies to each of several disjoint tied pairs separated by positive limiting gaps. Their leading contributions add with error $`o(L)`$ when each scaled gap has a limit in $`[0,\infty]`$. Linearity of expectation suffices. For three or more consecutive tied populations, several tuples compete on the same scale. The sector-floor formula and its uniform order bound still apply.

[Science overview](README.md) · [Verification](../verification/README.md#closing-population-gaps) · [Related work](../references/RELATED_WORK.md#preparation-and-spectrum-assumptions)
