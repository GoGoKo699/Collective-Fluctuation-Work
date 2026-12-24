# When every population approaches equality

How far should a passive source be tilted away from the uniform distribution to maximize the work available to permutation-invariant controls? Along any fixed strictly ordered nonthermal direction, **the most productive tilt is of order one over the square root of the copy count**. Below this scale, even unrestricted controls yield less than square-root order work. Above this scale, the fraction of unrestricted work recovered by symmetric controls tends to zero.

Use the [closed cyclic work model](model_and_main_theorem.md) with fixed dimension $`d`$ and strictly increasing energies $`E_i`$. Center the energies so that $`\sum_i E_i=0`$. Subtracting a common constant does not change work. Fix a direction $`a_1>\cdots>a_d`$ with $`\sum_i a_i=0`$ and set

```math
p_i(h)=\frac{\exp(h a_i)}{\sum_j\exp(h a_j)},\qquad h\ge0.
```

The Hamiltonian and populations are known. There are no baths, feedback messages or auxiliary systems. Each allowed unitary commutes with every permutation of the copies. As in the [finite-sector optimization](schur_tableau_spectrum.md), an arbitrary unitary on each representation factor acts identically across all its permutation multiplicities. Work means the decrease in mean energy. The result gives no bound on the time or gate count to implement these unitaries.

If $`h=0`$ or $`a`$ is proportional to $`-E`$, the source is Gibbs and no work is available at any copy count. Exclude these cases below. They include every passive qubit along this family.

## Work at the three scales

Let $`h=h_n>0`$ tend to zero, write $`t_n=h_n\sqrt n`$ and $`R=\binom{d}{2}`$, and define

```math
\begin{aligned}
D&=\frac{a\cdot E+\Vert a\Vert_{2}\Vert E\Vert_{2}}{d},\\
b_{ij}&=\frac{E_j-E_i}{a_i-a_j}\quad (i\lt j),\\
K&=\sum_{i\lt j}b_{ij}-R\left(\prod_{i\lt j}b_{ij}\right)^{1/R}.
\end{aligned}
```

For strictly ordered directions both $`D`$ and $`K`$ are strictly positive by the strict forms of Cauchy–Schwarz and the arithmetic–geometric mean inequality. Let $`C(t)`$ be the [sector integral](#the-sector-integral) below.

| Population tilt | Optimal permutation-invariant work | Optimal unrestricted work |
|---|---|---|
| $`t_n\to0`$ | $`W_n^{\mathrm{sym}}\sim nh_n C(0)`$ | $`W_n^{\mathrm{all}}\sim nh_nD`$ |
| $`t_n\to t\in(0,\infty)`$ | $`W_n^{\mathrm{sym}}\sim\sqrt n\,t C(t)`$ | $`W_n^{\mathrm{all}}\sim nh_nD`$ |
| $`t_n\to\infty`$ | $`W_n^{\mathrm{sym}}\sim K/h_n`$ | $`W_n^{\mathrm{all}}\sim nh_nD`$ |

For each finite $`t\ge0`$, the limiting fraction $`C(t)/D`$ lies **strictly between zero and one**. In the last regime that fraction goes to zero. The first two rows and the strict fraction also hold for a fixed nonconstant, nonincreasing direction with ties. The ratios $`b_{ij}`$, the expression for $`K`$ and the last row require strict ordering.

For example, consider a qutrit with $`E=(-1,0,1)`$ and $`a=(2,1,-3)`$. Its three ratios are $`1,2/5,1/4`$. Thus $`D=(\sqrt{28}-5)/3`$ and $`K=33/20-3/\sqrt[3]{10}`$. Already at five copies and $`h=\log 2`$, pooling different symmetry sectors changes the answer. For $`p=(32,16,1)/49`$ the exact work values under symmetric and unrestricted control are respectively

```math
\frac{25\,769\,984}{49^5}
\quad\text{and}\quad
\frac{26\,294\,272}{49^5}.
```

The [finite check](../verification/check_near_uniform.py) recovers the first number from the eigenvalues of a sum of exchanges and independently by tableau sorting.

This result complements the [law for a nonuniform limiting spectrum with ties](closing_population_gaps.md). There, sectors have enough low-lying states to recover almost all the initial excitation above their floors. In the present critical window, the entire excitation scale can be of order $`\sqrt n`$ even for a uniform source with zero work. The energy remaining after sorting matters at leading order.

## The sector integral

Draw $`L=(L_1,\ldots,L_d)`$ on $`L_1\gt\cdots\gt L_d`$ in the trace-zero hyperplane with density proportional to

```math
\exp\!\left(-\frac d2\sum_i L_i^2\right)
\prod_{i\lt j}(L_i-L_j)^2.
```

Given $`L`$, take a real Gelfand–Tsetlin array with top row $`x^{(d)}=L`$ and uniform Lebesgue measure on the lower entries satisfying

```math
x^{(k+1)}_i\ge x^{(k)}_i\ge x^{(k+1)}_{i+1}
\qquad (1\le i\le k\lt d).
```

The rows have sums $`s_k`$, with $`s_0=0`$. Set $`X_k=s_k-s_{k-1}`$, $`A=a\cdot X`$ and $`B=E\cdot X`$. Draw $`U`$ independently and uniformly on $`(0,1)`$. Let $`Q_{A\mid L}`$ and $`Q_{B\mid L}`$ be increasing quantile functions conditional on the top row. The sorted pair is

```math
A'=Q_{A\mid L}(U),\qquad B'=Q_{B\mid L}(1-U).
```

This pairs the largest populations with the lowest energies within each sector. The integral uses the same distribution of top rows on both sides. Define

```math
\begin{aligned}
g_t(z)&=e^{-t^2\Vert a\Vert_{2}^2/(2d)}
          \frac{e^{tz}-1}{t}\quad(t\gt0),\\
g_0(z)&=z,\\
C(t)&=\mathbb E\!\left[g_t(A)B-g_t(A')B'\right].
\end{aligned}
```

Uniform array measure is a counting reference. The factor in $`g_t`$ includes the change to the physical source distribution. Weighting the top rows again by the tilted probabilities would count that change twice.

### Why conditional sorting survives the limit

At finite $`n`$ count eigenvectors uniformly in the full tensor product, including their permutation multiplicities. Write $`\lambda`$ for the Schur shape and $`w`$ for the vector of letter counts. Put

```math
L_n=\frac{\lambda-(n/d)\mathbf{1}}{\sqrt n},
\qquad X_n=\frac{w-(n/d)\mathbf{1}}{\sqrt n}.
```

Define $`A_n,B_n,A'_n,B'_n`$ as above using $`X_n,L_n`$. Here $`A_n`$ denotes a tilt coordinate, unrelated to the excitation notation in the closing-gap law. Conditional on the shape, each semistandard tableau is equally likely. The relative density of a physical eigenvector compared with uniform counting is

```math
\frac{e^{t_n A_n}}{Z_n},\qquad
Z_n=\left(\frac1d\sum_i e^{h_n a_i}\right)^n.
```

Its centered energy is $`\sqrt n B_n`$. Within each sector, decreasing population paired with increasing energy achieves the minimum. Since $`B_n`$ and $`B'_n`$ have the same marginal law, the contribution of any constant density cancels. The finite work identity is

```math
\begin{aligned}
\frac{W_n^{\mathrm{sym}}}{nh_n}
&=\frac{\mathbb E[f_n(A_n)B_n-f_n(A'_n)B'_n]}{Z_n},\\
f_n(z)&=\frac{e^{t_n z}-1}{t_n}.
\end{aligned}
```

For $`t_n\to t\lt\infty`$, centering $`a`$ gives $`Z_n\to\exp(t^2\Vert a\Vert_{2}^2/(2d))`$.

The top row has the shape law of a uniform random word. The traceless Gaussian unitary ensemble limit is [Johansson’s Theorem 1.6, Eq. (1.24)](theorem_source_locators.md#the-uniform-word-limit). To see the normalization, the exact probability at $`\lambda`$ is

```math
\frac{n!}{d^n}
\frac{\prod_{i\lt j}(\lambda_i-\lambda_j+j-i)^2}
{\prod_i(\lambda_i+d-i)!\,\prod_{i\lt j}(j-i)}.
```

The multinomial factor gives $`\exp(-d\Vert L_n\Vert_{2}^2/2)`$ by Stirling expansion on compact sets. After removing the multinomial probability, the remaining factor tends to a constant times the squared Vandermonde. Here the two powers of each row difference contribute one factor of $`n`$, canceled by the factorial shifts in the denominator. Almost surely the limiting top row is simple, meaning that its entries are distinct.

For any deterministic sequence of these top rows converging to a simple $`L`$, the scaled lower rows of the tableaux are uniform lattice points of mesh $`1/\sqrt n`$ in the interlacing polytope. Indeed, the boxes with labels at most $`k`$ give the row of length $`k`$ in the array, and subtracting $`n/d`$ from every entry preserves interlacing. The successive row sum differences give exactly $`X_n`$. On a common bounded box the defining inequalities converge, and their limiting boundary has volume zero. Strict interlacing gives positive volume. Riemann sums therefore converge to the uniform real-array law, including when the mesh is translated by the centering.

The two conditional marginal laws converge along each such sequence. Their quantiles converge at every continuity point of the limiting quantile, hence almost everywhere on $`(0,1)`$. To see this, bracket the limiting quantile by two continuity points of its distribution function whose probabilities lie on either side of the quantile level. Weak convergence preserves those strict inequalities. By the Skorokhod representation theorem, realize the top rows on a common probability space where they converge almost surely. Apply conditional convergence to bounded continuous test functions, using the same independent $`U`$ for the sorted pair. This proves convergence both before and after conditional sorting.

For the unbounded integrands, $`w`$ under uniform counting has the multinomial law with equal probabilities. Indeed, an entire weight space has dimension equal to the number of product words of those counts, independently of the basis chosen within it. Thus each of $`A_n,B_n`$ has a uniform sub-Gaussian tail by Hoeffding's inequality, also inherited by its sorted counterpart. When $`0\lt t_n\le T`$,

```math
\left|\frac{e^{t_n z}-1}{t_n}\right|\le |z|e^{T|z|}.
```

For any pairing $`(V,W)`$ of these marginals, the second moment of the product is bounded by

```math
\left(\mathbb E[|V|^4 e^{4T|V|}]\right)^{1/2}
\left(\mathbb E[W^4]\right)^{1/2}.
```

This bound is uniform in $`n`$ by the sub-Gaussian tails. This proves uniform integrability and hence the stated limit, even when $`t_n`$ tends to zero arbitrarily fast. The same bound in the limiting integral proves continuity of $`C`$ on every bounded interval.

### Why a strict fraction is recovered

The unconditional pair $`(A,B)`$ has the Gaussian limit of the multinomial projections, with variances $`\Vert a\Vert_{2}^2/d,\Vert E\Vert_{2}^2/d`$ and covariance $`a\cdot E/d`$. Unrestricted sorting uses unconditional quantiles, so the output energy coordinate is $`-\Vert E\Vert_{2} A/\Vert a\Vert_{2}`$. Differentiating the joint Gaussian moment generating function gives

```math
\mathbb E[g_t(A)B]=\frac{a\cdot E}{d},\qquad
\mathbb E[g_t(A)A]=\frac{\Vert a\Vert_{2}^2}{d}.
```

Subtracting the sorted energy gives $`D`$ for every finite $`t`$, including zero.

For two continuous marginals, minimizing the expectation of $`g_t(A)B`$ requires opposite quantiles. For bounded variables, shift each variable to be nonnegative and integrate their joint upper-tail probability over both thresholds. Opposite quantiles simultaneously minimize every such probability by the union bound. Clipping and the moment bounds extend this to the unbounded laws here. For uniqueness, any support points with both coordinates strictly increasing admit an improving exchange between small neighborhoods of equal positive mass, since $`g_t`$ is strictly increasing. A support with no such pair has the opposite-quantile joint distribution. For any thresholds, the events of falling below both and exceeding both cannot simultaneously have positive probability, so the joint distribution function is the lower Fréchet bound.

For a simple top row $`l`$, the support of $`X`$ is the image of the interlacing polytope under row sum differences. It is convex and contains all permutations of $`l`$ by deleting one chosen entry at each step. Hence it has full dimension in the trace-zero hyperplane. The conditional linear marginals have no atoms because a nonconstant linear coordinate on a polytope of positive volume has level sets of volume zero. As $`a`$ and $`E`$ are linearly independent, the unpaired coordinates have two-dimensional support, which contains a strictly improving exchange. This proves $`C(t)>0`$.

If conditional sorting attained the unrestricted value, uniqueness of the opposite-quantile law would force $`B'=-\Vert E\Vert_{2} A'/\Vert a\Vert_{2}`$ almost surely, including conditionally on almost every top row. The maximum of $`A`$ is $`a\cdot l`$ and the minimum of $`B`$ is $`E\cdot l`$. In fact $`s_k\le\sum_{i\le k}l_i`$ by interlacing, all bounds are attained together, and summation by parts gives these extrema. Conditional equality would require

```math
\left(E+\frac{\Vert E\Vert_{2}}{\Vert a\Vert_{2}}a\right)\cdot l=0
```

for almost every ordered, trace-zero $`l`$. Its density is positive in the open chamber. Both vectors are centered, so this forces the excluded Gibbs direction. Therefore $`C(t)\lt D`$.

## Beyond the critical window

Assume now that $`a`$ is strictly decreasing, $`h\to0`$ and $`h\sqrt n\to\infty`$. Use the physical shape distribution at $`p(h)`$. Write $`r_{ij}=a_i-a_j`$ and $`\omega_{ij}=E_j-E_i`$, both positive for $`i\lt j`$.

### Deep sectors dominate

For a sampled tableau let $`D_i=\sum_{j\le i}(\lambda_j-w_j)`$. The [random-word second moment estimate](closing_population_gaps.md#counting-the-initial-excitation) gives $`\mathbb E D_i^2=O(h^{-2})`$, since each adjacent population gap is of order $`h`$. This estimate precedes the nonuniform-limit assumption used for packing in that proof. Consequently the excitation $`Y`$ above the sector floor satisfies

```math
Y=\sum_{i=1}^{d-1}(E_{i+1}-E_i)D_i,
\qquad
\mathbb E[(hY)^2]=O(1).
```

Also $`\lambda_i=w_i+D_i-D_{i-1}`$ with $`D_0=D_d=0`$, and $`w_i`$ has standard deviation at most $`\sqrt n`$. The deterministic row separations in $`np(h)`$ have order $`nh`$, dominating both $`\sqrt n`$ and $`1/h`$. Hence for $`g(\lambda)=\min_i(\lambda_i-\lambda_{i+1})`$,

```math
h g(\lambda)\ \longrightarrow\ \infty
\quad\text{in probability}.
```

We may work along any deterministic sequence of sectors with this property. The sector work is between zero and the conditional mean excitation. In particular, writing $`W_\lambda`$ for conditional work, Jensen's inequality gives

```math
\mathbb E[(h W_\lambda)^2]\le\mathbb E[(hY)^2]=O(1).
```

A common limit for all these deterministic sequences implies convergence in probability. Otherwise, along a subsequence of positive failure probability one could choose failing shapes with $`h g(\lambda)`$ tending to infinity. The second moment bound then allows averaging.

### Sorting two families of simplices

Use the [occupation vectors](schur_tableau_spectrum.md#tableau-occupation-coordinates) $`m\in S_\lambda\subseteq\mathbb N_0^R`$. The conditional population law is proportional to $`e^{-s}`$ with $`s=h\,r\cdot m`$. This is the product of geometric laws with ratios $`e^{-hr_{ij}}`$, conditioned on $`S_\lambda`$. Every vector with $`\sum m_{ij}\le g(\lambda)`$ fits the shape, since all entries larger than their row index can then sit strictly beyond the next row. For any fixed $`M`$, all vectors with $`s\le M`$ eventually fit.

Without conditioning, $`hm_{ij}`$ converge jointly to independent exponentials of rates $`r_{ij}`$, by the geometric tail formula. For a single unrestricted geometric coordinate $`m_k`$ of rate parameter $`r_k`$, the bound $`\Pr(hm_k\gt x)\le e^{-r_k x}`$ for $`x\ge0`$ gives uniform second moments. Thus the conditioning event has probability tending to one, the same limits hold conditionally, and

```math
\mathbb E_\lambda[h\,\omega\cdot m]\to\sum_{i\lt j} b_{ij},
\qquad \mathbb E_\lambda s\to R.
```

For a vector at tilt cost $`s\le M`$, let $`j`$ be its rank starting at one in the increasing list of tilt costs, breaking ties arbitrarily. Write $`e_j`$ for the corresponding increasing target excitation, in the original energy units. For all such vectors,

```math
s^R\le R!\,j h^R\prod_k r_k
          \le\left(s+h\sum_k r_k\right)^R.
```

Here $`k`$ enumerates the pairs. To prove the first inequality, the nonnegative simplex $`r\cdot x\lt s`$ is covered by mesh cubes of side $`h`$ based at points of strictly smaller cost. There are fewer than $`j`$ such points and every one is valid. For the second inequality, the first $`j`$ cubes fit inside the enlarged simplex. The argument allows degeneracies and $`s=0`$.

In every sector and at every $`s`$,

```math
h e_j\le \max_k b_k\, s.
```

Indeed, the first $`j`$ tilt vectors themselves give $`j`$ valid targets below or at this bound. If $`s\le M`$, every competing target has total occupation at most $`M\max_k b_k/(h\min_k \omega_k)`$, eventually below the smallest row gap. Apply the same rank inequalities with $`\omega`$ in place of $`r`$ and $`h e_j`$ in place of $`s`$. Taking roots yields

```math
h e_j=\left(\prod_k b_k\right)^{1/R}s+O(h).
```

On the remaining tail $`s\gt M`$, the expected scaled output energy is at most $`(\max_k b_k)\mathbb E_\lambda[s^2]/M`$, which goes to zero uniformly over sufficiently deep sectors. The limiting scaled final excitation is therefore $`R(\prod_k b_k)^{1/R}`$. Subtracting it from the initial excitation proves the coefficient $`K`$.

### A continuous check on the residual energy

There is another way to predict the coefficient that remains after sorting. In the continuous positive orthant, let $`y_k`$ be independent exponentials of rates $`r_k`$. Set $`c=(\prod_k b_k)^{1/R}`$. The map

```math
z_k=\frac{c r_k}{\omega_k} y_k
```

has determinant one and therefore preserves volume. The output density is proportional to $`\exp(-\omega\cdot z/c)`$. Its mean energy is $`Rc`$. No volume-preserving bijection can do better, because it preserves differential entropy and the output Gibbs density minimizes mean energy at that entropy. Explicitly, any other such output density $`f`$ with finite energy has relative entropy to this Gibbs density equal to $`(\mathbb E_f[\omega\cdot z]-Rc)/c`$, which is nonnegative. The finite lattice still requires the rank and tail argument above.

### Unrestricted comparison

The equal-entropy Gibbs state minimizes energy at fixed entropy. This gives the finite-copy upper bound from [Alicki and Fannes, Eq. (16)](https://arxiv.org/pdf/1211.1209). Their asymptotic theorem treats a fixed source, so a separate lower bound is needed when the tilt varies with $`n`$.

In nats the source entropy is $`\log d-h^2\Vert a\Vert_{2}^2/(2d)+O(h^3)`$. The Gibbs expansion is the same with $`h a`$ replaced by $`-\beta E`$. Matching them gives $`\beta=h\Vert a\Vert_{2}/\Vert E\Vert_{2}+O(h^2)`$. The energy difference per copy is $`hD+O(h^2)`$. For a lower bound, take independent blocks of $`k=\lfloor1/h\rfloor`$ copies, leaving fewer than $`k`$ unused. Then $`k\to\infty`$, $`k/n\to0`$, and $`h\sqrt k\to0`$. The first row of the work table gives unrestricted work $`kh(D+o(1))`$ per block. Summing proves the matching lower bound. Partitioning the copies here uses unrestricted controls.

### Matching the two coefficients

For strict directions, $`t^2 C(t)\to K`$ as $`t\to\infty`$. To see this, take any sequence $`t_j\to\infty`$. For each fixed $`t_j`$, choose a growing copy count $`n_j`$ so large that $`h_j=t_j/\sqrt{n_j}\lt1/j`$ and

```math
\left|h_j W_{n_j}^{\mathrm{sym}}-t_j^2 C(t_j)\right|\lt 1/j.
```

Such a choice exists by the fixed-$`t`$ result. The separated regime along this sequence gives $`h_j W_{n_j}^{\mathrm{sym}}\to K`$, proving the match.

## Choosing the tilt

For any fixed $`h_0\gt0`$ and strictly ordered nonthermal direction,

```math
\lim_{n\to\infty}\max_{0\le h\le h_0}
\frac{W_n^{\mathrm{sym}}(p(h),H)}{\sqrt n}
=\max_{t\gt0}tC(t)\gt0.
```

Every optimizing sequence has $`h=\Theta(n^{-1/2})`$. This statement treats the source as supplied and excludes its preparation cost.

Indeed, on this bounded interval each adjacent population gap is bounded below by a positive constant times $`h`$. The excitation estimate therefore bounds $`W_n^{\mathrm{sym}}\le c/h`$ uniformly for $`h>0`$. Taking $`h=t/\sqrt n`$ shows $`tC(t)\le c/t`$. Continuity and the limit at zero now give an interior maximum. A sequence with $`h\sqrt n\to\infty`$ has vanishing work on the square-root scale by the same estimate. A sequence with $`h\sqrt n\to0`$ also has vanishing scaled work by the first row and the exact uniform case. Every subsequential limit of an optimizing scaled tilt is therefore finite, positive and maximizing by the critical-window result. No uniqueness is assumed.

[Science overview](README.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
