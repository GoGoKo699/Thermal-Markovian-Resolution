# Controlled experiments after finite-window calibration

An exactly calibrated free dephasing curve determines the thermal spectrum if it is known at every time. A finite calibration window leaves infinitely many spectra compatible with the same data. Within that window, the corresponding controlled experiments still have a sharp limit on their ambiguity.

## Model and result

Use the centered, stationary Gaussian bosonic bath, longitudinal coupling, free-bath KMS preparation and positive spectral measures of the [model](model.md) and [calibration theorem](calibration.md). Fix the inverse temperature $`\beta>0`$ and the dephasing rate $`\gamma>0`$. The measured premise is exact equality $`\Gamma(t)=2\gamma t`$ at every time in $`[0,T]`$. Compare this bath with the unique **all-time-calibrated thermal reference at the same temperature and rate**. The reference itself can differ from the memoryless Markov process.

Let $`D_N(T,\tau)`$ be the supremum of the final-event probability difference from this thermal reference over compatible baths and over the [permitted testers](operational_bound.md#fixed-schedules-and-recorded-testers) at horizon $`0<\tau\le T`$. Each tester has at most $`N`$ preassigned interior contacts, finite protected memory and arbitrary operations with retained classical feedback at those contacts. Take $`a=\pi/\beta`$.

**Finite-window bound.** For every $`N`$,

```math
D_N(T,\tau)\le \min\left\{1,\,\frac{\gamma\beta}{2}
\left(1+\frac{2}{aT}\right)e^{-a(T-\tau)}\right\}.
```

At $`\tau=1/\gamma`$ and $`0<\beta\le\tau`$, for all $`N\ge1`$ the bound has the sharp order

```math
D_N(T,\tau)=\Theta\!\left(\gamma\beta e^{-\pi(T-\tau)/\beta}\right)
\qquad(T\ge\tau=1/\gamma).
```

The constants in the matching statement are universal. A single probe contact and an explicit positive thermal spectrum suffice for the lower bound. Zero contacts give $`D_0(T,\tau)=0`$ by free calibration. Both claims include the case where the experiment ends at the calibration boundary $`\tau=T`$.

## Positivity limits the unobserved covariance

For an interval $`I`$, write $`F_I`$ for the time-integrated force in the real Hilbert space given by the symmetrized covariance. The [dephasing convention](calibration.md#the-free-coherence-exponent) gives $`\Gamma(t)=2\|F_{[0,t]}\|^2`$. Define the even residual

```math
r(u)=\Gamma(|u|)-2\gamma |u|.
```

It vanishes on $`[-T,T]`$, and the symmetrized covariance difference is $`\Delta R=r''/4`$ in distributions. Endpoint polarization gives the covariance of two integrated forces as a signed sum of four values of $`\Gamma/4`$. In particular, two disjoint intervals whose union fits into an interval of length $`T`$ have zero real cross covariance, and each such interval has variance $`\gamma`$ times its length. These statements also hold when the endpoints span exactly $`T`$.

For $`0\le s\le T`$, split $`[0,T+s]`$ at $`s`$ and $`T`$. The first two intervals have zero real cross covariance, as do the last two. The first and last each have variance $`\gamma s`$, so their cross covariance has magnitude at most $`\gamma s`$. The factor two in $`\Gamma`$ and the two cross terms give $`|r(T+s)|\le4\gamma s`$. For arbitrary $`u>0`$, split into $`m=\lceil u/T\rceil`$ equal intervals. The triangle inequality and stationarity give $`\Gamma(u)\le 2\gamma u m`$. For $`u=T+s\ge2T`$ this implies $`|r(u)|\le2\gamma u^2/T\le4\gamma s(1+s/T)`$. Together the estimates give

```math
|r(T+s)|\le 4\gamma s\left(1+\frac{s}{T}\right),\qquad s\ge 0.
```

This uses positivity of the covariance and the exact calibrated window. It requires no smooth spectral density or bath-specific norm bound.

## KMS localizes the response error

Use the odd principal-value kernel $`K_\beta(x)=1/(\beta\sinh(ax))`$. In the frequency convention of the [calibration proof](calibration.md#what-kms-adds-to-free-calibration) its multiplier is $`-i\tanh(\beta\omega/2)`$. Thus the response is $`\eta=K_\beta*R`$, and the all-time reference has $`\eta_0=\gamma K_\beta`$. This is the time-domain fluctuation–dissipation relation of [Pottier and Mauger](https://arxiv.org/pdf/cond-mat/0004068), Eqs. (2.8) and (2.16), in the present covariance convention.

On the open calibration window, the residual $`r`$ is separated from the pole of the kernel. Distributional integration by parts gives the ordinary convergent integral

```math
\Delta\eta(t)=\frac14\int_{|u|\ge T}K_\beta''(t-u)r(u)\,du,
\qquad |t|\lt T.
```

One can test against a smooth function supported strictly inside the window and cut off the kernel pole before moving the two derivatives onto it. The cutoff terms pair to zero because $`r`$ vanishes there. Exponential decay of the kernel away from the pole and the quadratic growth bound on $`r`$ justify removing the large-time cutoff. The Fourier multiplier formulation gives the same distribution and extends to atomic spectral measures.

For $`x>0`$, $`K_\beta''(x)>0`$. For any $`y>0`$,

```math
\begin{aligned}
\int_0^\infty sK_\beta''(y+s)\,ds&=K_\beta(y),\\
\int_0^\infty s^2K_\beta''(y+s)\,ds&=2\int_y^\infty K_\beta(x)\,dx
\le \frac{2K_\beta(y)}{a}.
\end{aligned}
```

The last inequality follows from $`K_\beta(y+s)\le e^{-as}K_\beta(y)`$. Apply these bounds on the two tails of the residual integral. For $`0\le u\lt T`$ this gives

```math
|\Delta\eta(u)|\le \gamma\left(1+\frac{2}{aT}\right)
\bigl[K_\beta(T-u)+K_\beta(T+u)\bigr].
```

## From response error to an operational bound

Fix a contact schedule with intervals $`I_j`$ inside $`[0,\tau]`$. By endpoint polarization all its real influence coefficients agree with the reference. The response coefficients can differ between different intervals. For $`j>k`$ let

```math
\Delta\eta_{jk}=\int_{I_j}dt\int_{I_k}ds\,\Delta\eta(t-s).
```

Interpolate the two positive spectra at the same temperature. Every interpolation parameter $`\theta\in[0,1]`$ gives a positive KMS spectrum in the same admissible class. The influence kernel therefore satisfies the [physical insertion lemma](operational_bound.md#insertion-lemma) throughout the interpolation. At fixed schedule, physical finite-mode cutoff approximations justify this use: each integrated real or cross-interval imaginary coefficient is an integral with low-frequency bounded integrand and high-frequency weight bounded by $`4/\omega^2`$. The admissibility assumptions are exactly what the coefficient limits require. Same-interval response terms cancel as in [Eq. (O6)](operational_bound.md#conditional-bath-histories).

For histories $`x=(x_j)_j`$ and $`y=(y_j)_j`$, differentiate the interpolation of their influence weights:

```math
\frac{dF_\theta(x,y)}{d\theta}
=iF_\theta(x,y)\sum_{j>k}\Delta\eta_{jk}(x_j-y_j)(x_k+y_k).
```

Each history product on the right is a sum of four monomials with coefficients of magnitude one. The insertion lemma bounds each resulting complete circuit contribution by one in diamond norm at every $`\theta`$. Integrating the derivative and using the half trace norm for a final-event discrepancy bounds the latter by

```math
2\sum_{j>k}|\Delta\eta_{jk}|\le 2\int_0^\tau (\tau-u)|\Delta\eta(u)|\,du.
```

All cross-interval rectangles fit into one time triangle. The bound therefore has no factor for the number of contacts, branches or protected-memory dimensions. No independent approximation is taken for each history.

Expand the positive kernel on $`x>0`$ as $`K_\beta(x)=(2/\beta)\sum_{p\ge0}e^{-\lambda_p x}`$ with $`\lambda_p=(2p+1)a`$. Direct integration gives

```math
\begin{aligned}
&\int_0^\tau(\tau-u)\bigl[K_\beta(T-u)+K_\beta(T+u)\bigr]du\\
&=\frac{2}{\beta}\sum_{p\ge0}
\frac{e^{-\lambda_p(T-\tau)}(1-e^{-\lambda_p\tau})^2}{\lambda_p^2}
\le \frac{\beta}{4}e^{-a(T-\tau)}.
\end{aligned}
```

This proves the bound for $`\tau\lt T`$. At $`\tau=T`$, rescale a fixed schedule into shorter horizons and let the scaling approach one. All integrated coefficients converge by spectral domination, using the bounded low-frequency and $`4/\omega^2`$ high-frequency estimates above. The bound is independent of the schedule and passes to the limit. The same integrability is visible in the time triangle, whose weight vanishes at the calibration boundary.

## A thermal frequency comb attains the scale

Take the positive-frequency symmetrized spectral measure

```math
\omega_m=\frac{(2m+1)\pi}{T},\qquad
\mu=\frac{2\gamma}{T}\sum_{m\ge0}\delta_{\omega_m}.
```

The measure is admissible since the modes have positive frequencies and their inverse squared frequencies are summable. The coupled measure is $`J(d\omega)=\tanh(\beta\omega/2)\mu(d\omega)`$. The frequency weights are positive at the stipulated temperature. Poisson summation gives the real covariance $`R(t)=\gamma\sum_{m\in\mathbb Z}(-1)^m\delta(t-mT)`$. All nonzero images lie outside the open calibration window. At the endpoints the free exponent integrates them with a vanishing triangle weight. The free channel thus agrees with the thermal reference throughout $`[0,T]`$.

For $`0\le u\lt T`$, the first response correction already reaches inside the window. The full correction is

```math
\Delta\eta(u)=\gamma\sum_{m\ge1}(-1)^{m+1}
\bigl[K_\beta(mT-u)-K_\beta(mT+u)\bigr].
```

Use the [one-contact experiment](../learning/milz_modi_bridge.md#a-complete-experiment-with-one-contact): start the probe in the $`Z=+1`$ eigenstate, rotate it to $`|+\rangle`$ at $`c=\tau/2`$, and read it at $`\tau`$. Between the two baths the final coherence phase changes by $`4\int_c^\tau dt\int_0^c ds\,\Delta\eta(t-s)`$. Expanding the kernel, summing the alternating images, and integrating the rectangle gives

```math
\Delta\Phi=\frac{8\gamma}{\beta}\sum_{p\ge0}
\frac{e^{-\lambda_p(T-\tau)}}{1+e^{-\lambda_pT}}
\frac{(1-e^{-\lambda_pc})^2(1-e^{-\lambda_p\tau})}{\lambda_p^2}.
```

Every term is positive. The expansion is absolutely integrable even at $`\tau=T`$, as follows by summing the positive odd exponentials with the rectangle weight. Retaining $`p=0`$ gives

```math
\Delta\Phi\ge \frac{8\gamma\beta}{\pi^2}e^{-a(T-\tau)}
\frac{(1-e^{-a\tau/2})^2(1-e^{-a\tau})}{1+e^{-aT}}.
```

Dropping the dimensionless factors gives the upper bound $`\Delta\Phi\le\gamma\beta e^{-a(T-\tau)}`$. At $`\tau=1/\gamma`$ and $`\beta\le\tau`$, the displayed fraction is bounded below by a universal positive constant and the phase separation is at most one. Both final transverse Bloch vectors have length $`e^{-2\gamma(\tau-c)}=e^{-1}`$. The best binary measurement along their difference yields event distance $`e^{-1}|\sin(\Delta\Phi/2)|`$. This proves the matching lower order without an ancilla or postselection.

Finite truncations of the comb approach the free exponent and the phase uniformly at fixed horizon and schedule by the inverse-square spectral tail. The [verification guide](../verification/README.md#3-finite-window-frequency-comb) gives the independent oscillator-frequency and time-image checks. Exact free calibration from the start of the window is a property of the full limiting bath.

## Relation to the contact law

At $`\tau=1/\gamma`$, the [all-time-calibrated reference](model.md#3-main-theorem) has distance of order $`\min\{1,N\gamma\beta\}`$ from the memoryless process. The finite-window comparison transfers that law uniformly across compatible baths when the error displayed here is below the reference witness margin. In particular, for $`\beta\le1/\gamma`$ a sufficiently large fixed multiple of $`\beta`$ between the test horizon and the calibration boundary suffices for all $`N\ge1`$. This follows by applying the bound to the reference's attaining tester and by a triangle inequality for the upper bound.

The two comparisons answer different questions. The contact law resolves the response of one calibrated thermal reference against Markov dephasing. The finite-window law bounds how much another thermal bath can change that controlled response while preserving the entire measured free channel. A finite set of calibration times or a noisy fit requires separate error analysis.
