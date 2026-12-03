# Thermal Markovian Resolution

**How many interventions reveal the memory of a thermal environment whose uncontrolled channels exactly reproduce a Markov dephasing semigroup?** This project gives a matching contact–temperature law for a stationary Gaussian bosonic bath with linear longitudinal coupling, together with physical finite-cutoff approximations.

The bath starts thermal for its free Hamiltonian and independently of the probe. Exact calibration at every time fixes its coupled spectrum. Over a horizon $`\tau=1/\gamma`$, the largest final-event probability discrepancy from the Markov process obeys

```math
\boxed{
c\min\{1,N\gamma\beta\}
\le d_N\le\min\{1,N\gamma\beta\},
\qquad
c=\frac{e^{-1}}{4\pi\sinh\pi}.
}
```

Here $`\mathcal L_\gamma(\rho)=\gamma(Z\rho Z-\rho)`$, $`\beta`$ is inverse temperature in units $`\hbar=k_B=1`$, and $`N\ge1`$ counts interior probe contacts. The distance optimizes over **preassigned contact times**, protected quantum memories of arbitrary finite dimension, instruments, retained outcomes and feedback operations at those times. One protected qubit suffices to attain the order. With no intervention, the uncontrolled channels agree exactly and $`d_0=0`$.

The qualitative distinction between a free semigroup and a process with memory, the response-phase mechanism, and Gaussian perturbation methods are [established ingredients](references/RELATED_WORK.md). The result here is the matched operational contact law for the calibrated thermal class. When $`\gamma\beta\ll1`$, obtaining any fixed discrepancy between zero and $`c`$ requires and permits order $`1/(\gamma\beta)`$ contacts.

## What finite-window calibration fixes

Matching the free semigroup through time $`T`$ leaves multiple compatible thermal spectra. For a controlled experiment ending at $`\tau\le T`$, the largest difference from the all-time-calibrated thermal reference at the same temperature and rate has order

```math
\gamma\beta\,e^{-\pi(T-\tau)/\beta},\qquad \tau=1/\gamma,\quad \beta\le\tau.
```

The upper bound is uniform over the number of contacts and the size of protected memory. An explicit thermal frequency comb attains the order with one contact. The [finite-window theorem](science/finite_window.md) separates the uncertainty due to the calibration window from the reference bath's discrepancy from Markov dephasing.

## Predicting a one-contact phase from finite shots

With a known inverse temperature and a normalized symmetrized spectrum supported in $`(0,B]`$, fresh free Ramsey trials up to time $`T`$ determine the one-contact KMS response phase to arbitrary accuracy. For fixed positive $`\beta,B,T`$ and a fixed interior contact, the minimax shot count for phase error $`\epsilon`$ at 75% confidence obeys

```math
\log N_{\min}(\epsilon)
\sim
\frac{2}{\operatorname{arsinh}(\pi/(\beta B))}
\log(1/\epsilon)\log\log(1/\epsilon).
```

The [finite-shot theorem](science/finite_shot_phase.md) gives moment-matched positive oscillator spectra and a constructive estimator using the Ramsey likelihoods. [Thermal Fisher Time Resolution](https://github.com/GoGoKo699/Thermal-Fisher-Time-Resolution) develops the related short-time approximation strategy for an equilibrium autocorrelation and a Gibbs Fisher target.

## Read the science

Start with the [model and exact claims](science/model.md). The proof route follows calibration, the operational upper bound, the matching witness and physical regularization.

| Question | Authoritative account |
|---|---|
| What is calibrated, and what can the tester do? | [Model, resources and main theorem](science/model.md) |
| Why does all-time calibration fix the spectrum? | [Spectral uniqueness and the finite-window boundary](science/calibration.md) |
| How much does a finite window leave uncertain? | [Operational bound and attaining frequency comb](science/finite_window.md) |
| How many free shots predict a controlled phase? | [Finite-shot minimax law and benchmark](science/finite_shot_phase.md) |
| Why does the upper bound allow arbitrary protected memory? | [Gaussian influence and the complete operational bound](science/operational_bound.md) |
| Which experiment reaches the contact scaling? | [Protected-reference witness](science/witness.md) |
| How is the singular white model approached physically? | [Cutoff theorem and finite-mode approximation](science/regularization.md) |
| What changes in the validity of a controlled Markov model? | [Physical interpretation](science/interpretation.md) |
| Which mechanisms and methods are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Which finite calculations can be reproduced? | [Verification guide](verification/README.md) |

The [LLM reading guide](llms.txt) maps questions to these scientific sources.

## Learning route

The educational source for the contact law is **Milz and Modi, *Quantum Stochastic Processes and Quantum non-Markovian Phenomena* (2021), arXiv version 2**. The [source bridge](learning/milz_modi_bridge.md) translates its operational framework into this thermal model and works through one complete contact experiment, including the final binary measurement.

The [30-milestone map](learning/milestones.md) develops 14 background milestones and 16 milestones through the result. It connects the quantum-process foundations to the microscopic thermal calculation, then joins the contact law, finite-window theorem and physical approximation. The map ends each phase with a synthesis of the full argument.

The [finite-shot learning bridge](learning/finite_shot_phase_bridge.md) uses Chapters 3 and 8 of Lloyd N. Trefethen’s *Approximation Theory and Approximation Practice*, Extended Edition, for Chebyshev series and analytic approximation.

## Physical approximation

Exact free-semigroup behavior requires an ultraviolet process limit. For its explicit positive-frequency cutoff family, the free-channel error tends to zero uniformly in time as the mode-frequency cutoff grows. An explicit process bound also controls every fixed contact budget. Consequently the finite-cutoff family retains a nonzero controlled discrepancy while its free-channel calibration becomes arbitrarily accurate.

At finite cutoff and temperature, the Hamiltonians are semibounded. Finite-mode approximations with normalized thermal density matrices reproduce the process on a fixed observation horizon. A mode-frequency cutoff is not a bound on the full oscillator Hamiltonian or interaction norm, and finite modes still have infinite-dimensional Hilbert spaces.

## Reproduce the convention checks

From the repository root, run:

```bash
python -m pip install -r verification/requirements.txt
python verification/check_witness.py
python verification/check_finite_window.py
python verification/check_finite_shot_phase.py
```

The deterministic checks compare direct oscillator-matrix evolution with the Gaussian influence factor, check cutoff phase integrals in frequency and time, compare the comb witness in its two representations, and reproduce the moment-matched finite-shot benchmark. The analytical proofs give the uniform bounds.

## Scope

The reference is calibrated for all times in the limiting process. The finite-window theorem uses exact calibration at every point of its stated window. The calibrated spectrum changes with temperature to preserve the same target rate. The initial state is thermal for the free bath Hamiltonian and independent of the probe. Contact times are preassigned and operations are instantaneous. Control work, bath preparation cost and optimal mode or occupation resources are uncharged.

The finite-cutoff consequence concerns approximants of the specified spectra. The finite-shot theorem treats free binary Ramsey measurements with fresh baths and a bandlimited symmetrized spectrum of known unit mass. The [model](science/model.md#5-resources-and-limiting-order) specifies the limiting order.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
