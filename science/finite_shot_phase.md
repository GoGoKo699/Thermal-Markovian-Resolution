# The shot cost of predicting one-contact thermal backaction

## Result

Fix `β,B,T>0` and `0<c<τ`, with `d=τ−c`. Normalize the **symmetrized** spectral measure `μ=coth(βω/2)J` to mass one on `(0,B]`. One shot is a free binary Ramsey trial at a time selected from `[0,T]` on a fresh bath. No controlled phase observations enter the estimator. Let `N_*(ε)` be the smallest shot budget giving additive phase error at most `ε` with probability at least 3/4 uniformly over the class. The same statement holds with circular error and at any fixed confidence greater than one half. Define
```math
a=\pi/\beta,\qquad \rho=\exp[2\operatorname{asinh}(a/B)],\qquad L=\log(1/\varepsilon).
```
Then
```math
\boxed{\log N_*(\varepsilon)=\frac{4}{\log\rho}L\log L+O(L).}
```
Equivalently, the minimax radius `R_N` satisfies
```math
\lim_{N\to\infty}\frac{\log(1/R_N)}{\log N/\log\log N}=\frac{\log\rho}{4}.
```
Constants in the remainder may depend on the fixed model parameters and confidence. For `β=1,B=2π,T=1,τ=0.8,c=0.4`, the leading shot coefficient is `4/log ρ=4.15617384247`, with `ρ=(3+√5)/2`. If either contact-side interval has length zero, the phase vanishes identically.

## Ramsey law and the phase

In the longitudinal model `H=I⊗H_B+Z⊗B_bath`, the probe begins independent of the free thermal bath. Under free evolution, the coherence multiplier and a canonical binary readout are
```math
\begin{aligned}
\Gamma(t)&=4\int\frac{1-\cos(t\omega)}{\omega^2}\,d\mu(\omega),\\
V(t)&=e^{-\Gamma(t)},\qquad \Pr(X_t=-1)=\frac{1-V(t)}{2}.
\end{aligned}
```
For the contact witness the histories coincide with `Z=+1` on `[0,c]` and have opposite signs on `[c,τ]`. Its complex coherence is `V(d)e^{iΦ}`, where the reference branches fix the sign convention and
```math
\begin{aligned}
\Phi &=4\int_c^\tau dt\int_0^c ds\int\sin(\omega(t-s))\,dJ(\omega)\\
&=\int f(\omega^2)\,d\mu(\omega),\\
f(x)&=4\tanh(\beta\sqrt{x}/2)\frac{\sin(c\sqrt{x})+\sin(d\sqrt{x})-\sin(\tau\sqrt{x})}{x}.
\end{aligned}
```
The free decay and controlled phase follow from the symmetric covariance and the KMS response, respectively. The definition of `f` extends to zero by continuity with value zero. The two odd factors in its numerator make its continuation single-valued in `x`.

The basic uniform bounds are `0≤Γ(t)≤2t²` and `|Φ|≤4cd`. At the benchmark `V(T)≥e⁻²` and `V(d)≥exp(−0.32)≈0.7261`. Also `Φ∈[0,0.64]`: the numerator is `2 sin(cω)[1−cos(cω)]≥0` throughout the band for this c and d. Ordinary and circular errors agree on this range after projecting the estimator into the range. For other fixed parameters the real-valued estimator can be reduced modulo `2π`. The lower-bound phase gaps tend to zero, so they eventually equal the circular distances as well. For two controlled coherences, the exact squared separation is
```math
\begin{aligned}
|V_+e^{i\Phi_+}-V_-e^{i\Phi_-}|^2
&=(V_+-V_-)^2\\
&\quad+4V_+V_-\sin^2[(\Phi_+-\Phi_-)/2].
\end{aligned}
```
If `d≤T`, the visibility of the predicted controlled coherence can itself be estimated by free Ramsey at time `d` using order `ε⁻²` additional shots for fixed confidence.

## Positive finite baths and a uniform adaptive converse

For integer `k≥1`, let `M=2k`, `θ_j=(j+1/2)π/M`, `ω_j=B cos(θ_j/2)`, and `s_j=√2 cos(kθ_j)∈{+1,−1}` for `0≤j<M`. The sign pattern repeats `+ − − +`. There are exactly k of each sign. Set `ω_* = min(B,π/(2T))` and
```math
\mu_\pm=\tfrac12\delta_{\omega_*}+\tfrac1{2k}\sum_{j:s_j=\pm1}\delta_{\omega_j}.
```
All the frequencies are strictly positive. Finite oscillator baths realize these measures by assigning `|g_j|²=μ_j tanh(βω_j/2)` at each distinct frequency. The moments `∫ω^{2r}dμ` agree through `r=k−1` because each moment is a polynomial of degree r in `cos θ_j`, and the midpoint cosine harmonics are orthogonal below M.

The signed difference applied to `cos(nθ)` vanishes unless `n≡±k (mod 4k)`. This follows by product-to-sum and the midpoint average of `cos(nθ_j)`, which vanishes unless `4k|n`, in which case it equals `(−1)^{n/(4k)}`. For `n=k` the signed average is `1/√2`, and every allowed alias has that magnitude.

The nearest pole of `f` occurs at `x=−a²` and is simple, of residue
```math
R=\frac{16}{\beta a}[\sinh(ca)+\sinh(da)-\sinh(\tau a)]\ne0.
```
The bracket is strictly negative because both intervals are positive and `sinh(u+v)=sinh(u)cosh(v)+cosh(u)sinh(v)`. In the Laurent coordinate `x=B²[1+(z+z⁻¹)/2]/2`, the first outer pole is `z=−ρ`. If `b_n` are the symmetric Laurent coefficients, deforming the coefficient contour across this simple pole to a fixed radius below the second outer pole gives `b_n=A(−ρ)^{-n}+O(s^{-n})` for some `A≠0` and `s>ρ`. In the physical angle expansion the nth positive harmonic coefficient is `2b_n`. The discrete pair therefore has signed phase gap `√2 b_k+O(ρ^{-3k})`, so the absolute gap `G_k` is `Θ(ρ^{-k})`.

The common atom gives `Γ(t)≥8t²/π²` on `0≤t≤T` from `1−cos u≥4u²/π²` on `[0,π/2]`. Hence for a binary probability q in the pair,
```math
q(1-q)\ge\frac{1-e^{-16T^2/\pi^2}}{4T^2}t^2.
```
For a particularly tight finite bound, use
```math
\cos(s\cos(\theta/2))=J_0(s)+2\sum_{n\ge1}(-1)^n J_{2n}(s)\cos(n\theta).
```
The difference of second derivatives of Γ is four times the difference of cosine transforms. Using the midpoint aliases, the Poisson integral bound `|J_n(s)|≤(|s|/2)^n/n!` for real s, and integrating twice gives
```math
\begin{aligned}
|\Delta\Gamma(t)|&\le 4\sqrt2\sum_{\ell\ge0}
\frac{(B/2)^{2(2\ell+1)k}t^{2(2\ell+1)k+2}}{[2(2\ell+1)k+2]!}\\
&\le\frac{4\sqrt2(B/2)^{2k}t^{2k+2}}{(2k+2)!(1-r_k)},\\
r_k&=\left(\frac{BT}{2(2k+3)}\right)^{4k}<1.
\end{aligned}
```
The [Jacobi–Anger expansion](https://dlmf.nist.gov/10.12) and the [Poisson integral representation](https://dlmf.nist.gov/10.9.E4) supply the Bessel identities. The last inequality bounds the successive ratios by `r_k`. Since `|p-q|≤|DeltaΓ(t)|/2`, the chi-square bound for the Bernoulli KL yields
```math
\begin{aligned}
\sup_{0\le t\le T}D_{\rm KL}(p_t\|q_t)&\le K_k,\\
K_k&=
\frac{32 (B/2)^{4k}T^{4k+4}}
{(1-e^{-16T^2/\pi^2})[(2k+2)!]^2(1-r_k)^2}\\
&=\exp[-4k\log k+O(k)] .
\end{aligned}
```
At t=0 the two data laws agree exactly. A free dephasing channel can be viewed as applying either `I` or `Z` with the Bernoulli mixing probability above. Preparing the +X state and measuring X reveals that label. Any other free single-trial binary preparation and analyzer is a stochastic postprocessing of it.

The transcript KL is at most `NK_k` for an adaptive or randomized time/readout policy, by conditioning on the past and applying the KL chain rule. If `ε<G_k/2`, a 3/4-confidence estimator yields a test whose decision distributions have relative entropy at least `(log 3)/2`. Thus `N≥(log 3)/(2K_k)`. Taking `k=L/logρ−O(1)` and using Stirling yields the claimed lower bound.

### Benchmark values

Here `ω_* = π/2`. The per-shot KL column is an upper bound over the entire time window. The last column is a necessary shot budget when `ε<G_k/2`, rounded down.

| k | Phase gap, radians | Per-shot KL upper bound | Necessary shots |
|---:|---:|---:|---:|
| 4 | 0.02141490488 | 2.7270e−4 | 2.014e3 |
| 6 | 0.002955951479 | 4.4832e−9 | 1.225e8 |
| 8 | 0.0004294126642 | 7.8871e−15 | 6.964e13 |
| 10 | 0.00006263615747 | 2.4281e−21 | 2.262e20 |
| 12 | 0.000009138375319 | 1.7896e−28 | 3.069e27 |

## Matching estimator from Ramsey likelihoods

For degree m, set `h=T/(m+1)` small enough that `hB<π`. Estimate the contrast at `h,2h,…,(m+1)h` by the sample mean of the ±1 outcomes at each time. Clip each mean to `[e^{-2T²},1]` and use its negative logarithm as `Γ̂`. These are the estimates from the separate Bernoulli likelihoods with the known uniform contrast floor imposed. Use `Γ̂(0)=0` and extend evenly. The physical second difference is
```math
\begin{aligned}
M_j&=\frac{\Gamma((j+1)h)-2\Gamma(jh)+\Gamma((j-1)h)}{4h^2}
=\int w_h(\omega)\cos(jh\omega)\,d\mu,\\
w_h(\omega)&=\frac{2(1-\cos(h\omega))}{h^2\omega^2},\qquad 0\le j\le m .
\end{aligned}
```
In particular, `M_0=Γ(h)/(2h²)`. This uses only positive times at most T. The frequency map and its inverse are
```math
y_h(\omega)=\frac{2(1-\cos(h\omega))}{\delta_h}-1,\quad
\delta_h=1-\cos(hB),\quad
x_h(y)=h^{-2}\arccos^2\!\left(1-\frac{\delta_h(1+y)}2\right).
```
Expand `f(x_h(y))/w_h(√x_h(y))` in Chebyshev polynomials, keeping degrees zero through m. Denote the polynomial by `P_m` and express it as `P_m(y_h(ω)) = ∑_{j=0}^m a_j cos(jhω)`. Return `∑a_j M̂_j`.

To bound the bias at the exact limiting pole radius, fix a Bernstein ellipse with radius s strictly between the first and second limiting poles. For small h, the inverse map is analytic on a neighborhood of its closure and tends uniformly, with derivatives, to `B²(1+y)/2`. This follows by expanding `arccos²(1-u)=2u+O(u²)` near u=0. The weight has analytic continuation as a function of `x_h`, tends uniformly to one, and is bounded away from zero there. The only pole in the fixed ellipse is simple and occurs at
```math
y_h^*=-1-\frac{2(\cosh(ha)-1)}{1-\cos(hB)} .
```
For a uniform subtraction proof, write `x_h(y)+a²=(y-y_h^*)u_h(y)`, where `u_h` converges uniformly to `B²/2`. Indeed it is the integral of `x_h'` on the segment from `y_h^*` to y, which lies in the ellipse. After factoring out `y-y_h^*`, subtract the numerator's value there. The resulting analytic remainder is uniformly bounded by the same derivative argument on a slightly larger ellipse. The coefficient of the subtracted simple pole stays bounded. Its outer Laurent radius `ρ_h` satisfies `ρ_h≥ρ` because `cosh(ha)-1≥h²a²/2` and `1-cos(hB)≤h²B²/2`. The cosine coefficients of this pole are bounded by `Cρ_h^{-j}`, and those of the analytic remainder by `Cs^{-j}`. The approximation error of `P_m`, and hence its contribution to phase bias, is `O(ρ^{-m})`.

For noise amplification, `y_h` is a Laurent polynomial in `e^{ihω}` with coefficient ℓ1 norm `O(h^{-2})`. The Chebyshev recurrence and submultiplicativity show that `∑|a_j|≤(Cm²)^m`. Write `A_m` for the ℓ1 norm of the resulting coefficients on the estimated Γ values. It is at most `(Cm²)^m/h²`. The norm of the negative log derivative on the clipping interval is at most `e^{2T²}`. With n shots per nonzero time and failure probability δ, Hoeffding and a union bound give the phase radius
```math
C_0\rho^{-m}
+e^{2T^2}A_m\sqrt{\frac{2\log(2(m+1)/\delta)}{n}} .
```
The cost is `(m+1)n`. Taking `m=L/logρ+O(1)` and reducing both terms to `ε/2` gives `log N≤4m log m+O(m)+2L`, as required. The approximation uses known parameters. For implementation, its Chebyshev coefficients can be evaluated to any prescribed precision by ordinary cosine quadrature or the exponentially convergent midpoint cosine grid. Numerical errors in the final linear coefficients can be bounded in ℓ1 and charged to the phase error using `0≤Γ≤2T²`.

## Exact calibration and the normalization boundary

An exact continuum of bounded-band Ramsey contrasts on any nonzero interval determines the spectrum. The exponent is entire, `Γ''(t)=4∫cos(tω)dμ`, and the cosine transform is injective on positive-frequency measures. The resulting exact prediction can coexist with very poor finite-shot precision. The lower-bound spectra share finitely many moments and have close likelihoods throughout the measured window.

Exact white calibration is a different premise. In the repository's unbounded spectral class, exact `Γ(t)=2γt` for all `t≥0` fixes `μ=(γ/π)dω` and KMS fixes `J=(γ/π)tanh(βω/2)dω`, so the contact phase is determined at known γ and β. For example it is `(4γ/β)∫_c^τ∫_0^c csch(π(t-s)/β)dsdt` in that reference. The white measure has infinite total mass. In the normalized bounded-band class `Γ(t)=2t²+O(t⁴)` near zero. Consequently a positive-rate white law is infeasible even on a positive window containing zero. In the unbounded class, exact white calibration on only a finite window is the separate finite-window result of Thermal Markovian Resolution.

If normalized instead means `J((0,B])=1` with no lower cutoff or bound on μ mass, there is **no uniformly consistent estimator**. Place common J-mass 1/2 at η approaching zero, and the other half at one of two fixed positive frequencies with distinct phase filters and a circular gap greater than zero. The common atom makes `Γ(t)≥C t²/η` on the free time window, while the difference of the fixed atoms' exponents is `O(t²)`. Thus the binary KL is bounded by a constant times `t⁴/(e^{2Ct²/η}−1)`, uniformly `O(η²)`. The common part cancels from the phase gap. For any finite N the transcript divergence can be made arbitrarily small, so the minimax radius stays bounded away from zero under this normalization.

## Relation to the source projects

See the [Thermal Fisher Time Resolution companion bridge](https://github.com/GoGoKo699/Thermal-Fisher-Time-Resolution/blob/main/science/ramsey-phase-bridge.md) for the transfer from direct cosine data to the Ramsey exponent. Reproduce the finite bounds with the [numerical verifier](../verification/check_finite_shot_phase.py).

The phase, observable visibility and white calibration conventions come from [Thermal Markovian Resolution, calibration](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/625efa199956277040a6c2d5da3c9fcd3af26f4c/science/calibration.md) and its [contact witness](https://github.com/GoGoKo699/Thermal-Markovian-Resolution/blob/625efa199956277040a6c2d5da3c9fcd3af26f4c/science/witness.md). The approximation and moment-matching strategy comes from [Thermal Fisher Time Resolution, finite bandwidth](https://github.com/GoGoKo699/Thermal-Fisher-Time-Resolution/blob/895f6b0bb67de27ec1d3268fa3460b0d4ef7cf0f/science/finite-bandwidth.md), whose binary records directly measure a cosine transform and whose Fisher response has a double thermal pole. Here clipping the likelihood and differencing Γ provide the weighted cosine data. The one-contact phase has a simple pole and the finite witness consists of genuine oscillator modes.

Related primary work includes [Wang and Clerk on quench phases and response spectroscopy](https://arxiv.org/abs/2104.02047), [Vezvaee et al. on Fourier reconstruction from free induction decay](https://www.nature.com/articles/s41534-024-00841-w), and [Batenkov, Demanet and Mhaskar on entire-function extrapolation](https://arxiv.org/abs/1806.09749). For the shared approximation tools, see Lloyd N. Trefethen, *Approximation Theory and Approximation Practice*, Extended Edition, [Chapter 3](https://doi.org/10.1137/1.9781611975949.ch3) and [Chapter 8](https://doi.org/10.1137/1.9781611975949.ch8). The operational mechanism and the general approximation tools are inherited. The joint statistical result concerns predicting this KMS phase, at sharp minimax cost, under the free binary likelihood and fixed contact and calibration windows.
