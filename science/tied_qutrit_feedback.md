# A tied population changes the value of one bit

Consider $`n`$ copies of the passive qutrit $`p=(0.6,0.2,0.2)`$ with $`H=\mathrm{diag}(0,1,2)`$. Every applied battery unitary commutes with every permutation of the copies. Write $`W_{0,n}`$ for the optimum with zero messages. In the feedback extension, the controller measures the full purifier and sends one classical bit. In either branch the battery applies a permutation-commuting unitary. The reset costs $`\tau h(q)`$, where $`q`$ is the unconditional probability of bit 1, $`h`$ is binary entropy in nats, and $`\tau=k_BT`$ is fixed.

The optimal reset-paid increment above $`W_{0,n}`$ obeys

```math
\Delta_n(\tau)=C(1-2^{-1/3})n^{1/6}+o(n^{1/6}),\qquad C=2.676592353952\ldots .
```

Its leading coefficient is $`0.552179594775\ldots`$. The zero-message work itself grows faster, with $`W_{0,n}/\sqrt n\to0.504626504404\ldots`$. For the strictly ordered comparison source $`p=(0.60,0.26,0.14)`$, the zero-message optimum and the incremental feedback gain both remain bounded. The exact finite-copy comparison for both sources and the strict-source limiting reset curve are in [Quantum-Feedback-Work](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/main/science/permutation_symmetric_qutrits.md).

The [general closing-gap formula](closing_population_gaps.md#the-isolated-pair-crossover) gives the same zero-message leading coefficient $`2/\sqrt{5\pi}`$ at this tie and determines how it changes when the populations separate. The calculation below resolves the smaller residual energy and hence the effect of one bit at the exact tie.

## Exact spectra and sorting

For $`\lambda=(\lambda_1,\lambda_2,\lambda_3)\vdash n`$, define $`A=\lambda_1-\lambda_2`$ and $`g=\lambda_2-\lambda_3`$. Let $`(\mu_1,\mu_2;\nu)`$ be the lower rows of a Gelfand–Tsetlin pattern. Use coordinates $`a=\lambda_1-\mu_1`$, $`b=\lambda_2-\mu_2`$, and $`c=\mu_1-\nu`$. Interlacing gives

```math
0\le a\le A,\qquad 0\le b\le g,\qquad 0\le c\le A-a+b.
```

The population and excitation relative to the sector floor are

```math
w_\lambda(a,b,c)=p_1^{\lambda_1-a-c}p_2^{\lambda_2+c-b}p_3^{\lambda_3+a+b},
\qquad e(a,b,c)=2a+b+c,
\qquad E_{\mathrm{floor}}(\lambda)=\lambda_2+2\lambda_3.
```

One copy of each pattern is used in the ordering. The Schur multiplicity $`f_\lambda`$ weights the sector contribution, with sector probability $`\pi_n(\lambda)=f_\lambda\sum_{a,b,c}w_\lambda(a,b,c)`$. The [sector sorting](schur_tableau_spectrum.md) used for the strictly passive case applies to this spectrum. A constant sector shift of energy cancels from the work gain even when the branch weights depend on the sector.

For zero messages, assign decreasing populations to increasing excitations $`e_{\lambda,j}`$. For the gross one-bit optimum, assign them to two copies of the same ladder, so the $`j`$-th target is $`e_{\lambda,\lceil j/2\rceil}`$. Let $`R`$ be the state on the representation factor, with $`R_0+R_1=R`$ its two unnormalized conditional marginals after tracing out the multiplicity factor. The concatenated spectra of $`R_0,R_1`$ are majorized by the spectrum of $`R`$ padded with zeros. This follows by pinching the Gram matrix of $`[\sqrt{R_0}\ \sqrt{R_1}]`$ to its two diagonal blocks. Conditional passive rearrangement and this majorization give the replicated-ladder minimum. Assigning the Schmidt vectors to two bins attains it. The controller measures the two bin projectors directly. Each battery unitary is a direct sum of operations on the Schur representation factors, so the bit selects the entire conditional unitary.

Write $`F_{M,n}`$ for the optimized final mean energy above the unchanged average sector floor, with $`M=1,2`$ messages and zero reset charge. Then $`F_{1,n}-F_{2,n}`$ is the gross incremental work. Since $`0\le h(q)\le\ln2`$, a gross-optimal assignment gives the bounds

```math
F_{1,n}-F_{2,n}-\tau\ln2\ \le \Delta_n(\tau)\ \le F_{1,n}-F_{2,n}.
```

The exact reset optimization uses a single shared branch bias and the bit's unconditional probability. See the [exact one-bit optimization](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/main/science/permutation_symmetric_qutrits.md).

## Residual energy in a typical tied sector

Set $`r=p_2/p_1=1/3`$. Within a sector the pattern probabilities are proportional to $`r^{a+c}`$. At shell $`m=a+c`$, for $`m\le A`$, there are $`(m+1)(g+1)`$ equal populations. There are at most this many at any shell. As $`A\to\infty`$, the normalizing sum divided by $`g+1`$ tends to $`\sum_{m\ge0}(m+1)r^m=(1-r)^{-2}`$.

For excitation $`E\le\min(A,g)`$, the energy sublevel count is the unrestricted number of nonnegative integer triples satisfying $`2a+b+c\le E`$. The energy inequality implies all the interlacing bounds in this range. Summing over $`a`$, or comparing with the volume of the simplex, gives $`E^3/12+O((E+1)^2)`$. Consequently, for $`j/(g+1)\to t\gt 0`$ and $`A\ge g\to\infty`$,

```math
\frac{e_{\lambda,\lceil j/M\rceil}}{(g+1)^{1/3}}\longrightarrow (12t/M)^{1/3},
\qquad M=1,2.
```

For each fixed shell $`m`$, its ranks divided by $`g+1`$ fill $`[m(m+1)/2,(m+1)(m+2)/2]`$. Summing the normalized weights against these excitation ranks yields the sector residual law

```math
\frac{F_{M,\lambda}}{(g+1)^{1/3}}\longrightarrow M^{-1/3}K,\qquad
K=12^{1/3}(1-r)^2\sum_{m=0}^\infty r^m
  \int_{m(m+1)/2}^{(m+1)(m+2)/2}t^{1/3}\,dt,
```

where $`F_{M,\lambda}`$ uses the normalized sector input. Numerically $`K=2.727178785517\ldots`$.

For the energy tail, the cumulative rank through shell $`m`$ is at most $`(g+1)(m+1)(m+2)/2`$. If $`m\le g^{1/3}`$, the simplex count bounds the target excitation by $`O((g+1)^{1/3}(m+1)^{2/3})`$ uniformly for $`A\ge g`$ and sufficiently large $`g`$. If $`m\gt g^{1/3}`$, all source states through that shell have excitation at most $`g+2m`$, so that also bounds their sorted target excitation. In the second range, $`g\lt m^3`$. The normalized sector mass in shell $`m`$ is at most $`(m+1)r^m`$, since shell zero already has $`g+1`$ states. These two estimates give a summable bound on the shell contributions after division by $`(g+1)^{1/3}`$, uniform on $`A\ge g`$. This controls both the limiting sum and the sector energy tails.

## Averaging over the Schur law

The gap $`g/\sqrt n`$ converges to $`G=\sqrt{0.4}\,\chi_3`$, with $`\chi_3`$ the length of a three-dimensional standard Gaussian vector. The inhomogeneous-random-word Young-diagram limit gives this distribution as the eigenvalue gap of the tied $`2\times2`$ Gaussian unitary block. The common trace shift cancels from the gap. [Houdré and Xu, Theorem 3.1 and Remark 3.2(ii)](https://arxiv.org/abs/0901.4138)

A direct derivation also gives the moment control for the energy average. Write $`x=0.6`$, $`y=0.2`$, and $`l_i=\lambda_i+3-i`$. The confluent Weyl determinant is

```math
s_\lambda(x,y,y)=\frac{
 x^{l_1}y^{l_2+l_3-1}(l_2-l_3)
 -x^{l_2}y^{l_1+l_3-1}(l_1-l_3)
 +x^{l_3}y^{l_1+l_2-1}(l_1-l_2)}{(x-y)^2}.
```

With $`f_\lambda=n!\prod_{i\lt j}(l_i-l_j)/\prod_i l_i!`$, the Schur law is $`f_\lambda s_\lambda(x,y,y)`$. Compare it with the multinomial point mass at $`(\lambda_1,\lambda_2,\lambda_3)`$ for probabilities $`(x,y,y)`$. On bounded windows centered at $`n(x,y,y)`$ and scaled by $`\sqrt n`$, the ratio is $`(g+1)^2/(ny)`$ times $`1+o(1)`$. The last two terms of the determinant are exponentially small relative to the first on these windows. On a fixed sufficiently small proportional neighborhood of $`n(x,y,y)`$, the ratio is bounded by a constant times $`(g+1)^2/n`$. Outside that neighborhood the Schur law has exponentially small probability by [Keyl–Werner concentration](theorem_source_locators.md#schur-probabilities-and-concentration). The centered and scaled multinomial gap has uniformly bounded moments of every fixed order, from the bounded iid summands. In the multinomial limit it has law $`\mathcal N(0,2y)`$. Restricting to $`g\ge0`$ and applying the likelihood ratio gives the stated $`\sqrt{2y}\,\chi_3`$ law and moment convergence.

The same concentration ensures $`A\ge g`$ except on an event of exponentially small probability. On the exceptional event the sector residual is bounded by $`2n`$. The sector estimate and moment control therefore give

```math
\frac{F_{M,n}}{n^{1/6}}\longrightarrow M^{-1/3}K\,\mathbb E[G^{1/3}],
\qquad
C=K(0.8)^{1/6}\frac{\Gamma(5/3)}{\Gamma(3/2)}.
```

Subtracting the $`M=2`$ residual from the $`M=1`$ residual gives the stated increment. The entropy charge is bounded independently of $`n`$.

The initial mean energy above the floor is $`g/2+3/2+o(1)`$ in the sectors with $`A`$ proportional to $`n`$. Indeed $`b`$ is uniform on $`0,\ldots,g`$ at each shell $`m\le A`$, the limiting $`a,c`$ are independent geometric variables of ratio $`1/3`$, and shells above $`A`$ contribute only exponentially small energy on these sectors. After averaging,

```math
W_{0,n}=\tfrac12\mathbb E_{\pi_n}[g]+\tfrac32
        -C n^{1/6}+o(n^{1/6}),\qquad
\frac{\mathbb E_{\pi_n}[g]}{2\sqrt n}\longrightarrow \sqrt{0.8/\pi}.
```

The zero-message protocol already removes the leading $`\sqrt n`$ excitation. The one-bit protocol reduces its remaining $`n^{1/6}`$ sorting cost by the factor $`2^{-1/3}`$ before reset.

## Relation to earlier results

The representation-theoretic input and the sector floor are shared with the [strict-spectrum theorem](model_and_main_theorem.md) and the Schur-sector thermodynamics of [Yadin, Morris and Brandner](https://doi.org/10.1103/PhysRevResearch.5.033018). [Boeyens, Yadin and Nimmrichter](https://doi.org/10.1088/1367-2630/ada796) optimize within-sector ergotropy after collective two-bath preparation. Here the iid source goes directly into the cyclic extraction stage. The tie introduces a uniform direction of length $`g+1`$ in its sector spectrum. The cubic count of low-lying output states then yields the $`n^{1/6}`$ energy left by optimal sorting.

The fixed-bandwidth steering comparison uses the [finite-feedback majorization result](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/73613ebeee5329fd8642b1f893bb122ae48b1414/science/finite_feedback.md) within each Schur sector. [Bernards et al.](https://doi.org/10.3390/e21080771) give the general daemonic-ergotropy framework and [Simonov et al.](https://doi.org/10.1088/1367-2630/ade5c4) use a two-outcome projective measurement in a qubit activation setting. [Akoramurthy et al.](https://arxiv.org/abs/2609.04730) compare balanced collective and single-ion bits in a collectively charged spin–boson battery. The calculation here compares an optimized global bit with permutation-symmetric zero-message work, with isolated reset and a fixed passive iid source.
