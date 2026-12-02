# Work under approximate permutation symmetry

How much work can a small error in collective control unlock? Keep the [closed cyclic model](model_and_main_theorem.md), with fixed strictly passive, full-rank iid fuel, fixed nondegenerate one-copy Hamiltonian, and no auxiliary systems. The new control resource is the operator-norm distance of the applied unitary from the group of permutation-invariant unitaries. This compares entire joint controls and is independent of their physical implementation.

## Sharp work law

Write $`R_n=\rho^{\otimes n}`$ and $`\mathcal G_n=\{V:[V,P_\pi]=0\text{ for all }\pi\in S_n\}`$. For a tolerance $`a\in[0,2]`$, let $`W_n(a)`$ be the maximum work over unitary controls with $`\min_{V\in\mathcal G_n}\Vert U-V\Vert_\infty\le a`$. Thus $`W_n(0)=W_n^{\mathrm{sym}}`$. Let $`\gamma=e^{-\beta H}/\mathrm{Tr}(e^{-\beta H})`$ be the unique positive-temperature Gibbs state with $`S(\gamma)=S(\rho)`$. Put $`e_\rho=\mathrm{Tr}(\rho H)`$, $`e_\gamma=\mathrm{Tr}(\gamma H)`$ and $`\Delta e=e_\rho-e_\gamma`$. The relative entropy identity $`D(\rho\Vert\gamma)=\beta\Delta e`$ makes $`\Delta e\gt0`$ for non-Gibbs fuel.

Define $`f(a)=a^2(1-a^2/4)`$ for $`0\le a\le\sqrt{2}`$ and $`f(a)=1`$ for $`\sqrt{2}\le a\le2`$. Then

```math
W_n(a)=W_n^{\mathrm{sym}}+n f(a)\bigl(\Delta e+o(1)\bigr).
```

Uniformity means that the absolute remainder is bounded by $`n f(a)\eta_n`$ for all $`a`$, with $`\eta_n\to0`$ depending only on the fixed source and Hamiltonian. In particular, for $`a_n=c/\sqrt{n}`$ with fixed $`c\ge0`$,

```math
\lim_{n\to\infty} W_n(a_n)=W_\infty+c^2\Delta e.
```

This identifies the tolerance at which departures from exact symmetry produce an order-one change in total work. An error smaller in order preserves the collective limit. A fixed nonzero tolerance admits positive work per copy off Gibbs. For Gibbs fuel every unitary gives nonpositive work, and the identity gives zero at every tolerance.

## Upper bound: twirling separates the small part of the control

Let $`\mathcal E(X)=(n!)^{-1}\sum_{\pi\in S_n}P_\pi X P_\pi^\dagger`$ be the permutation average. Put $`A=\mathcal E(U)`$, $`B=U-A`$, and $`D=I-A^\dagger A`$. The averaging map fixes the commutant, preserves adjoints and has the bimodule property for factors in the commutant. Applying it to $`U^\dagger U=I`$ gives $`D=\mathcal E(B^\dagger B)\ge0`$. In the energy objective both cross terms between $`A`$ and $`B`$ vanish. For example, $`H_n`$, $`A`$ and $`R_n`$ commute with permutations, so averaging $`\mathrm{Tr}(H_n A R_n B^\dagger)`$ gives zero. Consequently,

```math
\mathrm{Tr}(H_n U R_n U^\dagger)
=\mathrm{Tr}(H_n A R_n A^\dagger)+\mathrm{Tr}(H_n B R_n B^\dagger).
```

For $`a\le\sqrt{2}`$, choose a symmetric $`V`$ within distance $`a`$. From $`(U-V)^\dagger(U-V)\le a^2 I`$ and $`U^\dagger U=V^\dagger V=I`$,

```math
\mathrm{Re}(V^\dagger U)\ge (1-a^2/2)I,
\qquad
\mathrm{Re}(V^\dagger A)\ge (1-a^2/2)I.
```

For a unit vector $`x`$, Cauchy–Schwarz gives $`\Vert V^\dagger Ax\Vert\ge\mathrm{Re}\langle x,V^\dagger Ax\rangle\ge1-a^2/2`$. The lower bound is nonnegative on the indicated interval, so squaring proves $`A^\dagger A\ge(1-f(a))I`$. For larger $`a`$ the same inequality is positivity. Also $`\Vert B\Vert_\infty\le2a`$ by averaging $`U-V`$, and always $`\Vert B\Vert_\infty\le2`$. Together these imply

```math
0\le D\le f(a)I,
\qquad
\mu:=\mathrm{Tr}(B R_n B^\dagger)=\mathrm{Tr}(R_n D)\le f(a),
\qquad
\Vert B\Vert_\infty^2\le 8 f(a).
```

### Energy of the symmetric part

In the [Schur decomposition](schur_tableau_spectrum.md), let $`F_n`$ be the operator that equals the lowest energy in each sector. It is central in the commutant. Put $`K_n=H_n-F_n\ge0`$. The existing uniform excitation bound gives $`\mathrm{Tr}(R_nK_n)\le C`$, where $`C`$ is independent of $`n`$. Since $`H_n`$ and $`F_n`$ commute, the product-state energy variance gives

```math
\mathrm{Tr}\bigl(R_n|F_n-ne_\rho I|\bigr)
\le \sqrt{n\,\mathrm{Var}_\rho(H)}+C.
```

Centrality yields $`\mathrm{Tr}(F_n R_n)-\mathrm{Tr}(F_n A R_n A^\dagger)=\mathrm{Tr}(F_n R_nD)`$. The latter is bounded above by $`ne_\rho\mu+f(a)(\sqrt{n\,\mathrm{Var}_\rho(H)}+C)`$. This uses $`- |F_n-ne_\rho I|\le F_n-ne_\rho I\le |F_n-ne_\rho I|`$ and its commutation with both factors, with $`0\le D\le f(a)I`$.

Write $`A=V'Q`$ by polar decomposition in each Schur block, extending the partial isometry to a unitary inside the block when needed. The inequality $`Q^2=A^\dagger A\ge(1-f(a))I`$ implies that the ordered eigenvalues of $`Q R_nQ`$ in each block are at least $`1-f(a)`$ times those of $`R_n`$ there. Indeed, $`Q R_n Q`$ has the spectrum of $`R_n^{1/2}Q^2R_n^{1/2}`$, to which the eigenvalue min–max principle applies. Because $`K_n\ge0`$, passive rearrangement in each block gives

```math
\mathrm{Tr}(K_n A R_n A^\dagger)\ge(1-f(a))m_n,
\qquad
m_n=\min_{V\in\mathcal G_n}\mathrm{Tr}(K_n V R_n V^\dagger)\le C.
```

Here $`W_n^{\mathrm{sym}}=\mathrm{Tr}(K_n R_n)-m_n`$. The positivity of $`K_n`$ is essential when comparing scaled ordered eigenvalues. Applying a square-root trace-distance bound to $`A R_n A^\dagger`$ would lose the quadratic scale.

### Energy of the remaining part

Shift the lowest one-copy energy to zero, which leaves all work differences invariant. For $`u\ge0`$, let $`P_u`$ project onto energies below $`ne_\gamma-u`$ and let $`r_u`$ be its rank. The product Gibbs partition function bounds $`r_u\le\exp(nS(\rho)-\beta u)`$. The positive operator $`B^\dagger P_u B`$ has rank at most $`r_u`$ and norm at most $`\Vert B\Vert_\infty^2`$. By the variational principle for the sum of the largest eigenvalues, $`\mathrm{Tr}(P_u B R_n B^\dagger)`$ is at most $`8 f(a)`$ times the sum of the top $`r_u`$ eigenvalues of $`R_n`$.

Among these eigenvalues, those greater than $`\exp(-nS(\rho)+\beta u/2)`$ have total mass bounded by the probability that the iid sum of $`-\ln p_i`$, sampled at probabilities $`p_i`$, lies at least $`\beta u/2`$ below its mean. The remaining eigenvalues have total mass at most $`\exp(-\beta u/2)`$ by the rank bound. Hoeffding's inequality bounds the first term by $`\exp(-c_0 u^2/n)`$ for some $`c_0\gt0`$. Integrating the two bounds over $`u\ge0`$ controls the expected energy deficit below $`ne_\gamma`$ and gives

```math
\mathrm{Tr}(H_n B R_n B^\dagger)\ge ne_\gamma\mu-O(f(a)\sqrt n).
```

Combining the estimates yields, uniformly over the allowed controls,

```math
W_n(a)\le W_n^{\mathrm{sym}}+n f(a)\Delta e+O(f(a)\sqrt n).
```

## Lower bound: partial swaps recover matching work

Choose a collective optimum $`V_n`$ that sorts the populations in each Schur block, and write $`R'_n=V_n R_n V_n^\dagger`$. Take a common eigenbasis of $`R'_n`$, $`H_n`$ and $`F_n`$, which exist because those operators commute. Suppose $`\Delta e\gt0`$ and fix $`0\lt\delta\lt\Delta e/4`$. Starting with $`\gamma`$, choose a warmer Gibbs state whose one-copy mean energy is $`e_\gamma+\delta/2`$ and whose entropy is $`S(\rho)+\xi`$ for some $`\xi\gt0`$. Such a state exists for sufficiently small $`\delta`$ since the Gibbs energy and entropy increase continuously as positive inverse temperature decreases.

Select the eigenvectors of $`R'_n`$ with sector floors above $`n(e_\rho-\delta)`$ and eigenvalues at least $`\exp[-n(S(\rho)+\xi/4)]`$. Their cardinality is at most $`\exp[n(S(\rho)+\xi/4)]`$ and their $`R'_n`$ mass tends to one. The eigenvalue condition holds with that probability by the iid source spectrum. For the floor condition, $`V_n`$ preserves the distribution of $`F_n`$ and the bound on $`\mathrm{Tr}(R_n|F_n-ne_\rho I|)`$ gives concentration. All selected energies are above $`n(e_\rho-\delta)`$.

The subspace below energy $`n(e_\gamma+\delta)`$ has enough orthogonal vectors for injections from this set. Under the warmer product Gibbs state its typical eigenvectors in that subspace have total mass tending to one and individual probabilities at most $`\exp[-n(S(\rho)+3\xi/4)]`$. Both conditions follow from concentration of its product energy and of its bounded one-copy log probabilities. Thus the low-energy subspace has rank at least $`(1-o(1))\exp[n(S(\rho)+3\xi/4)]`$. Since the high- and low-energy sets are disjoint, pair the selected input eigenvectors with distinct low-energy eigenvectors from the common basis and exchange every pair. This defines a Hermitian unitary $`S_n`$ that fixes the unused vectors. Its extracted work on $`R'_n`$ is at least $`n(\Delta e-2\delta-o(1))`$. The forward swaps gain at least $`n(\Delta e-2\delta)`$ per unit of selected mass. The reverse swaps have total original probability $`o(1)`$ and each costs at most the full spectral width, which is linear in $`n`$.

For a given budget $`a`$, choose $`\theta\in[0,\pi/2]`$ so that $`2\sin(\theta/2)=\min(a,\sqrt{2})`$ and apply $`U_\theta=(\cos\theta I+i\sin\theta S_n)V_n`$. This is a single unitary and its distance to $`V_n`$ is $`2\sin(\theta/2)`$. The cross energy term vanishes because $`[R'_n,H_n]=0`$. The extracted work is therefore exactly

```math
W(U_\theta)=W_n^{\mathrm{sym}}
+\sin^2\theta\,\mathrm{Tr}\!\bigl[H_n(R'_n-S_n R'_n S_n)\bigr].
```

The trigonometric identity $`\sin^2\theta=f(a)`$ gives the lower bound at every radius with the same swap. Letting $`\delta\downarrow0`$ after the large-$`n`$ bound proves the uniform claim. The symmetric sorting and partial swap are abstract global controls. The construction supplies their norm and work costs within this model.

## An operational distance between unitary channels

The same result can be written using $`\epsilon`$, the minimum half-diamond distance between the applied unitary channel and a unitary channel in $`\mathcal G_n`$. For a pair of unitary channels this distance is $`\sqrt{1-r^2}`$, where $`r`$ is the distance of the origin from the convex hull of the relative unitary spectrum. This follows by purifying an input density operator: the two pure outputs have overlap given by its expectation of the relative unitary, and possible expectations in an eigenbasis fill the spectral convex hull. When the channel distance is below one, the spectrum lies in an arc of half-width $`\theta\lt\pi/2`$ with $`r=\cos\theta`$. Rephasing the symmetric reference unitary centers that arc at one, so the smallest operator-norm distance is $`2\sin(\theta/2)`$. The two budgets agree through $`f(a)=\epsilon^2`$. At $`\epsilon=1`$ all unitary channels are feasible and the usual unrestricted work limit gives the same asymptotic endpoint.

The distance measures each applied control. A permutation-covariant averaged channel can still hide strongly asymmetric unitary branches, as discussed in [Related work](../references/RELATED_WORK.md#strong-symmetry-and-channel-covariance). A local error in a Hamiltonian, or an error per gate, needs an additional argument to bound the final joint unitary distance. The law keeps energy, duration, and gate implementation of the control outside the optimization, as in the exact-symmetry task.
