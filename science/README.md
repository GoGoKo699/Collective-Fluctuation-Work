# The science of collective fluctuation work

A passive source stores energy that a single cyclic unitary cannot extract. For a non-Gibbs source, unrestricted control across many copies can activate an extensive work supply. This project determines the work accessible under exact permutation symmetry and at a prescribed distance from symmetric joint controls.

The restriction conserves the Schur-sector label. For a fixed strictly ordered spectrum, within a typical sector, the source lies only a finite energy above its lowest state. Its remaining spectrum approaches a fixed collection of geometric oscillator modes. The central theorem identifies the full optimized work of those fluctuations, including the optimization and the unbounded-energy tails.

When two or more populations approach a tie within a nonuniform full-rank limit, the mean energy above the sector floors grows. The [closing-gap theorem](closing_population_gaps.md) proves that closed collective control can now recover a fraction tending to one of this energy. Read it after the finite tableau spectrum. It uses random words and low-energy counts directly.

When all the populations approach equality together, the sector floor alone no longer predicts work. The [near-uniform law](near_uniform.md) sorts the limiting energy and population distributions inside each sector. It gives the tilt at which a supplied family of sources yields the most work and the strict loss relative to unrestricted sorting.

## Proof route

| Question | Authoritative account |
|---|---|
| What is the exact task, allowed unitary class and result? | [Model and main theorem](model_and_main_theorem.md) |
| How do tableaux give the exact finite-sector state and energy spectra? | [Schur sectors and the tableau spectrum](schur_tableau_spectrum.md) |
| Why does sorting an infinite spectrum define attainable work, and how is its error bounded? | [Passive rearrangement](passive_rearrangement.md) |
| How do the sector bound and typical-sector limit give the many-copy theorem? | [Fluctuation-work limit](fluctuation_limit.md) |
| When is the limit positive, and what do fixed control classes change? | [Control consequences](consequences.md) |
| When do pairs or larger groups give the full work density? | [The first unequal moment](control_classes.md) and [bounded total error](class_sorting.md) |
| Can a short sequence of different binary partitions release extensive work? | [Changing the groups](changing_classes.md) |
| How much extra work can a small control asymmetry unlock? | [Approximate permutation symmetry](approximate_permutation_symmetry.md) |
| What can symmetry-compatible reversible classical operations extract? | [Classical comparison](classical_comparison.md) |
| What does the theorem predict for an explicit three-level source? | [Qutrit example and certified calculations](qutrit_example.md) |
| How fast does work grow as populations approach each other? | [Closing population gaps](closing_population_gaps.md) and the [isolated pair crossover](closing_population_gaps.md#the-isolated-pair-crossover) |
| Which tilt from uniformity maximizes symmetric work along a fixed strictly ordered nonthermal direction? | [Three work regimes](near_uniform.md#work-at-the-three-scales), [conditional sorting](near_uniform.md#the-sector-integral) and [optimal tilt](near_uniform.md#choosing-the-tilt) |
| What changes when the two smaller populations coincide and the purifier sends one bit? | [Tied-qutrit residual work](tied_qutrit_feedback.md) and [exact feedback optimization](https://github.com/GoGoKo699/Quantum-Feedback-Work/blob/main/science/permutation_symmetric_qutrits.md) |

## Attribution and verification

The [primary source locators](theorem_source_locators.md) identify the Schur, tableau and concentration results used in the proof. The [related-work account](../references/RELATED_WORK.md) compares the operational models and credits the established fluctuation-state description and classical stabilizer mechanism.

The [verification route](../verification/README.md) reconstructs the finite-size values and the limiting-work enclosure with exact arithmetic, supplemented by independent low-dimensional tensor-space projector identities. Numerical agreement supports the example; the preceding analytical pages establish the arbitrary fixed dimension and source result.

The oscillator limit and the control-tolerance law retain the fixed strict spectrum of the [model](model_and_main_theorem.md). The closing-gap theorem varies the source while retaining exact symmetry. The oscillator limit is a mathematical spectral representation, with no added physical bath or work source.
