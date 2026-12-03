# Reproducing the witness checks

The deterministic checks compare the influence-functional phase against independent oscillator, frequency and time-domain calculations. The analytical [witness proof](../science/witness.md), [regularization bounds](../science/regularization.md) and [finite-window theorem](../science/finite_window.md) provide the uniform claims.

## Run

Use Python 3.12 and install the verification dependencies.

```bash
python -m pip install -r verification/requirements.txt
python verification/check_witness.py
python verification/check_finite_window.py
python verification/check_finite_shot_phase.py
```

The oscillator and comb checks use deterministic inputs and print JSON reports. Their reference environment was Python 3.12.14, NumPy 2.3.5, and SciPy 1.17.0. The finite-shot check uses mpmath 1.3.0. A failed comparison exits nonzero. `check_witness.py` also treats numerical integration warnings as failures.

## 1. Independent finite-oscillator evolution

For one mode, construct the matrices

```math
H_\pm=\omega a^\dagger a\pm g(a+a^\dagger)
```

and a truncated thermal density matrix. The parameters are $`\omega=1`$, $`g=0.3`$, $`\beta=1`$, and $`h=0.4`$. Direct matrix exponentials produce the two histories

```math
U_0=e^{-ihH_+}e^{-ihH_+},
\qquad
U_1=e^{-ihH_-}e^{-ihH_+}.
```

The trace $`\mathrm{Tr}(U_0\rho_\beta U_1^\dagger)`$ is compared with the exact oscillator influence factor

```math
\exp\left[
-\frac{4g^2}{\omega^2}\coth\left(\frac{\beta\omega}{2}\right)
(1-\cos\omega h)
+i\frac{4g^2}{\omega^2}(2\sin\omega h-\sin2\omega h)
\right].
```

The expected phase is approximately $`0.02213301373840017`$. Both the 60-level error against this expression and the change from 40 to 60 levels must be below $`2\times10^{-11}`$. The matrices do not implement the influence formula, so the comparison checks the phase factor, sign, operator ordering, and real exponent independently. Two cutoffs are a stability check at these parameters, not a rigorous bound on every Fock truncation.

## 2. Finite-cutoff phase in two representations

Set $`\gamma=1`$, $`\beta=0.4`$, $`\tau=1`$, and $`h=1/2`$. At $`\Omega=16`$, compare the frequency integral

```math
\Phi_{1,\Omega}
=4\int_0^\Omega J_\beta(\omega)
\frac{2\sin\omega h-\sin2\omega h}{\omega^2}\,d\omega
```

with the independently nested time-domain calculation

```math
4\int_0^h u\eta_{\beta,\Omega}(u)\,du
+4\int_h^{2h}(2h-u)\eta_{\beta,\Omega}(u)\,du,
\qquad
\eta_{\beta,\Omega}(u)
=\int_0^\Omega J_\beta(\omega)\sin\omega u\,d\omega.
```

The absolute difference must be below $`2\times10^{-8}`$. Each quadrature uses absolute and relative tolerance $`10^{-11}`$. The nested integration's reported error estimate is not a certified enclosure of the whole calculation; the explicit cross-representation tolerance is the acceptance check.

The script also reports the phase, modulus, and final-event discrepancy at $`\Omega=16,64,256`$, together with the limiting $`\mathrm{csch}`$-kernel answer. It uses the full complex coherence at finite cutoff: its modulus is not exactly $`e^{-1}`$. Hard-cutoff errors need not decrease monotonically, so monotonic convergence is not a test condition. The free-channel exponent deficit at the horizon is checked against the analytical bound $`8\gamma/(\pi\Omega)`$.

The limiting phase is approximately $`0.3873488773`$ and the limiting witness discrepancy is $`0.0708042574`$. The reference calculation gives the following rounded values. All distances are half trace distances of the two-dimensional witness outputs.

| Cutoff $`\Omega`$ | Distance to Markov output | Distance to limiting thermal output | Free exponent deficit at $`\tau=1`$ |
|---:|---:|---:|---:|
| 16 | 0.0748105590 | 0.0171643957 | 0.0787470342 |
| 64 | 0.0714498297 | 0.0037580472 | 0.0201761452 |
| 256 | 0.0709969675 | 0.0009224248 | 0.0049541871 |

In the reference environment, the finite-oscillator coherence error was below $`4\times10^{-16}`$ and the two finite-cutoff phase representations differed by less than $`3\times10^{-16}`$. These observed errors are smaller than the acceptance tolerances; bit-for-bit equality across numerical-library builds is not required.

## 3. Finite-window frequency comb

`check_finite_window.py` compares two representations of the one-contact phase from the [frequency-comb witness](../science/finite_window.md#a-thermal-frequency-comb-attains-the-scale). The direct oscillator sum uses $`\omega_m=(2m+1)\pi/T`$, symmetrized weights $`2\gamma/T`$ and coupled weights $`(2\gamma/T)\tanh(\beta\omega_m/2)`$. It independently checks the free exponent at $`T/3`$, $`\tau`$ and $`T`$. The time-image computation adds the all-time reference phase to the alternating echo contribution, using the positive odd-exponential series of the thermal kernel after summing the images.

The script keeps 100,000 terms in each representation. The omitted tails are bounded using the integral upper bound $`1/(2(2M-1))`$ for the sum of inverse squared odd integers from index $`M`$. The phase comparison uses the sum of the two analytic tail bounds plus a rounding allowance of $`10^{-12}`$. The script also checks that the one-contact event distance is positive and below the operational upper bound. With $`\gamma=\tau=1`$, the following are rounded results.

| Inverse temperature $`\beta`$ | Calibration window $`T`$ | Difference between computed phases | Reference-to-comb event distance |
|---:|---:|---:|---:|
| 0.2 | 1.0 | $`8.11\times10^{-7}`$ | 0.03670355 |
| 0.4 | 1.4 | $`8.11\times10^{-7}`$ | 0.00247616 |
| 0.5 | 2.0 | $`1.01\times10^{-6}`$ | 0.00012720 |

The row with $`\tau=T`$ tests the calibration endpoint. The finite comb approaches exact free calibration as the cutoff grows. The theorem gives exact equality for the full comb including its infinite spectral tail.

## 4. Bandlimited Ramsey benchmark

`check_finite_shot_phase.py` reproduces the moment-matched finite positive spectra and phase gaps from the [finite-shot theorem](../science/finite_shot_phase.md). The parameters are $`\beta=1`$, $`B=2\pi`$, $`T=1`$, $`\tau=0.8`$, and contact $`c=0.4`$. The two normalized symmetrized spectra share weight $`1/2`$ at $`\pi/2`$. The phase follows from the KMS response, and the KL bound uses only the free binary Ramsey probabilities. The check evaluates bounds with 60-digit interval arithmetic and tests the estimator with high-precision, noiseless Ramsey means. The analytical KL bound applies over the entire time interval and the adaptive transcript bound follows from the KL chain rule.

## What the checks establish

The checks test the numerical conventions and normalizations at the displayed parameters. The proofs supply the operational bounds, the limiting-process construction and the statements uniform in contact number and protected-memory dimension. The finite-shot proof establishes the matching minimax rate in the separate bandlimited calibration model.
