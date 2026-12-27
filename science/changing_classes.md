# How quickly can changing the groups unlock work?

A logarithmic number of binary partitions can assign every copy a distinct sequence of labels. Even when a controller can entangle both groups at each step, those labels alone cannot unlock extensive work in that many steps.

Keep the [strictly ordered, full-rank passive fuel](control_classes.md) and fixed energies. Use $`r`$ layers on the same closed ensemble. In each layer select a predetermined partition and apply any joint unitary commuting with the independent permutations inside its classes. The partition can change arbitrarily between layers. There are no extra registers, measurements, resets or feedback. Only the net mean energy decrease counts as work. Each layer can have arbitrary duration and interaction order.

## Bound for any sequence of partitions

Let $`\beta_{\min}=\min_i\log(p_i/p_{i+1})/(E_{i+1}-E_i)`$. For the list of class sizes $`m`$ across **all** layers, including repeats, put

```math
J=\sum_{\text{layer classes}}\log\binom{m+d^2-1}{d^2-1}.
```

Let $`X`$ be the energy decrease in a two-point energy measurement on the initial and final ensemble. The initial state commutes with the Hamiltonian, so $`\mathbb E X`$ is the same work $`W`$ as for the unmeasured operation. Then

```math
W\le J/\beta_{\min},
\qquad
\Pr\{X\ge w\}\le e^{J-\beta_{\min} w}.
```

At fixed dimension, binary partitions give $`J=O(r\log n)`$. A positive asymptotic work density thus requires $`\Omega(n/\log n)`$ layers. With $`O(\log n)`$ such partitions, even the probability of obtaining a fixed positive density is exponentially small in $`n`$.

The bound is useful when the partition changes. For a single fixed partition, repeated layers collapse to one allowed unitary and the [static formula](control_classes.md) is stronger.

## From one layer to a sum of rotations

For one layer take the compact group $`G`$ with one factor $`\mathrm U(d)`$ per class. Its representation $`R(g)`$ rotates every site of a class by the same local matrix. On [Schur representation spaces](schur_tableau_spectrum.md), the inequivalent irreducible representations $`R_\lambda`$ are indexed by tuples of class labels and have dimensions $`d_\lambda`$. A permitted unitary $`V`$ acts on those spaces by arbitrary unitary blocks $`V_\lambda`$. Both actions are the identity on permutation multiplicities.

With normalized Haar measure define

```math
f(g)=\sum_\lambda d_\lambda
\mathrm{Tr}\!\left(V_\lambda R_\lambda(g)^\dagger\right).
```

Averaging $`R_\lambda(g) A R_\nu(g)^\dagger`$ gives an intertwiner. By Schur's lemma it vanishes for different labels, and for equal labels it is $`\mathrm{Tr}(A) I/d_\lambda`$ by trace preservation. Applying this identity to matrix units yields

```math
V=\int_G f(g)R(g)\,dg,\qquad
\left\|f\right\|_1^2\le\left\|f\right\|_2^2=\sum_\lambda d_\lambda^2.
```

The last sum is the dimension of the permutation commutant. In each class invariant matrices are constant on orbits of tensor products of matrix units. An orbit records the counts of the $`d^2`$ types among $`m`$ sites. Counting weak compositions gives the binomial factor in $`J`$, and dimensions multiply across classes.

Multiply the layer integrals in the actual order of application. Every integrand now contains a product $`\bigotimes_i V_i`$ of one-site rotations, even when the partitions differ. The integral of the absolute coefficient is at most $`e^{J/2}`$. The coefficients can have phase, so interference still matters.

## Work from the complete operation

Let $`U`$ be the product of all layers and $`t=\beta_{\min}`$. The energy transition probabilities give the exact identity

```math
\mathbb E e^{tX}
=\left\|e^{-tH_n/2}U
(\rho^{\otimes n}e^{tH_n})^{1/2}\right\|_{\mathrm{HS}}^2 .
```

Here the Hilbert–Schmidt norm squares and sums all matrix entries in the product energy basis. For a product rotation the squared norm factors. A single-site factor is

```math
\sum_{a,b} e^{-tE_a}|(V_i)_{ab}|^2 p_b e^{t E_b}\le 1.
```

Both $`e^{-tE_a}`$ and $`p_b e^{t E_b}`$ decrease weakly with their indices by the choice of $`t`$. Doubly stochastic mixing cannot increase their aligned inner product, which is one. Apply the triangle inequality **before squaring** to the integral for the entire operation. This bounds the moment by $`e^J`$. Jensen's and Markov's inequalities give the two assertions. The proof requires passivity only for the initial product fuel. Intermediate layers can raise its energy or change its correlations.

## What two classes can achieve

For every fixed non-Gibbs source some finite block size gives positive symmetric work by the [single-class theorem](fluctuation_limit.md). Select one fresh block as the first class and leave its complement untouched as the second. Repeat on disjoint blocks. This gives positive work density in $`O(n)`$ layers. For the [qutrit example](qutrit_example.md#two-copies-already-allow-extraction) a new pair in each layer yields $`33/400`$ per pair by swapping two symmetric vectors. The gap between $`\Omega(n/\log n)`$ and $`O(n)`$ layers remains open. These are counts of collective operations, with no gate-count or power guarantee.

[Fixed classes](control_classes.md) · [Verification](../verification/README.md#groups-of-copies) · [Science overview](README.md)
