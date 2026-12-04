# Simultaneous tracking with imperfect counting

A dark click can make one receiver reverse a correct guess. A genuine change in the signal can make many receivers temporarily wrong together. These two mechanisms set different detector requirements when every receiver must predict the same terminal measurement correctly.

## Model and main result

Keep the driven qubit, total dephasing rate $`\Gamma`$ and terminal projective $`Z`$ test of the [source model](model.md). Each of $`R`$ downstream receivers uses the same one-bit policy. A receiver displaces its output using its current guess and flips the guess after each registered click. All detectors have efficiency $`\xi\in(0,1]`$, common positive real relative displacement $`\beta`$, and independent dark counts of rate $`d\ge0`$. The detected branch strengths $`\gamma_i\gt0`$ satisfy $`\sum_i\gamma_i\le\xi\Gamma`$. Lost output still contributes to $`\Gamma`$.

Let $`E_R`$ be the infimum of the stationary probability that at least one guess is wrong, over these fixed allocations. Let $`H_R=\sum_{j=1}^R j^{-1}`$. For fixed positive $`\xi`$, the small-error law is

```math
\boxed{
E_R=(1+o(1))\left[
\frac{\Omega^2 R H_R}{16\xi\Gamma^2}
+\frac{d R^2}{4\xi\Gamma}
+\frac{R(\beta-1)^2}{4}
\right].
}
```

The bracket tends to zero along the parameter sequence. Take stationarity at each parameter setting before this limit. The sequence may have growing $`R`$. Equal splitting of the full available output attains the leading law. The proof permits every fixed allocation, including extremely unequal ones, and gives an exact stationary recurrence at finite parameters.

Relative to the ideal joint counting law with the same detection loss, retaining its leading coefficient requires dark counts negligible on the scale $`[\Omega^2/(4\Gamma)]H_R/R`$, with an analogous requirement that the real displacement contribution be negligible. The dark-count scale is tighter than the [single-observer scale](imperfections.md#3-what-consumes-the-accuracy-budget) by order $`R/\log R`$. The law treats detector efficiency, independent dark counts and a common static real amplitude error. Different switching policies, complex or time-dependent offsets and detector dead time have their own performance questions.

## The finite stationary recurrence

For bit vector $`\boldsymbol g`$ let $`\rho_{\boldsymbol g}`$ be the unnormalized qubit density matrix. Let $`\boldsymbol g^{(i)}`$ denote the vector with bit $`i`$ reversed. The signal jump at bit value $`g_i`$ is $`J_{i,g_i}=\sqrt{\gamma_i}(Z-g_i\beta I)`$. The block equation is

```math
\dot\rho_{\boldsymbol g}
=\mathcal L\rho_{\boldsymbol g}
+\sum_i\left[
J_{i,-g_i}\rho_{\boldsymbol g^{(i)}}J_{i,-g_i}^{\dagger}
-J_{i,g_i}\rho_{\boldsymbol g}J_{i,g_i}^{\dagger}
+d(\rho_{\boldsymbol g^{(i)}}-\rho_{\boldsymbol g})
\right].
```

Here $`\mathcal L\rho=-i[\Omega X/2,\rho]+\Gamma\mathcal D[Z]\rho`$. Summing the bit blocks cancels each click flow and leaves the same source generator.

For a subset $`S`$, use the terminal agreement moments $`A_S`$ and odd-set coherences $`C_S`$ of the [ideal joint calculation](unanimity.md#1-an-exact-stationary-law-for-arbitrary-splitting). With $`g_S=\prod_{i\in S}g_i`$, these moments are

```math
A_S=\sum_{\boldsymbol g}g_S\operatorname{Tr}(Z^{|S|}\rho_{\boldsymbol g}),
\qquad
C_S=\sum_{\boldsymbol g}g_S\operatorname{Tr}(Y\rho_{\boldsymbol g})
\quad (|S|\text{ odd}).
```

Define the reset rate $`b_i`$, its signed part $`c_i`$ and the coherence coefficient $`w_S`$ by

```math
b_i=2\gamma_i(1+\beta^2)+2d,
\qquad
c_i=4\gamma_i\beta,
\qquad
w_S=\Gamma+\sum_{i\in S}\gamma_i(\beta^2-1)+|S|d.
```

Writing $`J=J_{i,g_i}`$, the three products determining the click terms are

```math
\begin{aligned}
J^\dagger J &=\gamma_i[(1+\beta^2)I-2g_i\beta Z],\\
J^\dagger ZJ&=\gamma_i[(1+\beta^2)Z-2g_i\beta I],\\
J^\dagger YJ&=\gamma_i(\beta^2-1)Y.
\end{aligned}
```

A click inside $`S`$ reverses $`g_S`$. Clicks outside $`S`$ cancel in these moments. Dark clicks inside $`S`$ contribute $`-2d`$ to each corresponding diagonal coefficient. Together with the source generator, this gives

```math
\begin{aligned}
\dot A_S&=\sum_{i\in S}c_i A_{S\setminus\{i\}}
-\left(\sum_{i\in S}b_i\right)A_S
&& (|S|\text{ even}),\\
\dot A_S&=\sum_{i\in S}c_i A_{S\setminus\{i\}}
-\left(\sum_{i\in S}b_i\right)A_S+\Omega C_S
&& (|S|\text{ odd}),\\
\dot C_S&=-\Omega A_S-2w_S C_S
&& (|S|\text{ odd}).
\end{aligned}
```

The empty moment is one. All $`b_i`$ are positive and $`w_S\ge\Gamma\min\{1,\beta^2\}\gt0`$. For a nonempty even subset the homogeneous equation decays. For an odd subset the homogeneous pair has negative trace and positive determinant, so it also decays. Induction on $`|S|`$ gives convergence from any physical initial state. Eliminating $`C_S`$ gives the stationary recurrence

```math
A_\varnothing=1,
\qquad
A_S=\frac{\displaystyle\sum_{i\in S}c_i A_{S\setminus\{i\}}}
{\displaystyle\sum_{i\in S}b_i+
\frac{\Omega^2}{2w_S}\mathbf 1_{\{|S|\text{ odd}\}}}.
```

Expand the product of the indicators that each sign is positive to obtain the all-correct probability

```math
P_{\mathrm{all}}=2^{-R}\sum_{S}A_S.
```

For $`R=1`$, the mean agreement is $`c_1/[b_1+\Omega^2/(2w_{\{1\}})]`$, recovering the [marginal formula](imperfections.md#2-exact-stationary-error) for real $`\beta`$. At $`\beta=1`$ and $`d=0`$, $`b_i=c_i=4\gamma_i`$ and all $`w_S=\Gamma`$, giving the ideal unanimity recurrence.

## Comparison with noisy resets

Let $`\lambda=\Omega^2/(4\Gamma)`$, and write $`x_+=\max\{x,0\}`$. Uniform bounds on the rate in the odd-set denominator are

```math
\nu_-
=\frac{\Omega^2}{4\left[\Gamma+\xi\Gamma(\beta^2-1)_++Rd\right]}
\le \frac{\Omega^2}{4w_S}
\le
\frac{\Omega^2}{4\left[\Gamma-\xi\Gamma(1-\beta^2)_+\right]}
=\nu_+.
```

Each coefficient $`c_i`$ is positive. By induction, replacing all odd-set rates by the same constant $`\nu_-`$ raises all stationary moments, and using $`\nu_+`$ lowers them. Let $`F_\nu`$ denote the failure probability in the constant-rate recurrence. The quantum failure for the same allocation lies between $`F_{\nu_-}`$ and $`F_{\nu_+}`$.

The constant-rate recurrence is realized by a classical process. One common Poisson clock of rate $`\nu`$ flips every sign, and independent rate-$`b_i`$ clocks reset sign $`i`$ to the wrong sign with probability

```math
p_i=\frac{b_i-c_i}{2b_i}
=\frac{\gamma_i(1-\beta)^2+d}{2\gamma_i(1+\beta^2)+2d}.
```

Indeed, a reset replaces the sign by a random sign of mean $`1-2p_i=c_i/b_i`$, while the common flip reverses products of odd size. This process computes the comparison moments at the terminal test.

Let $`Q=\prod_i(1-p_i)`$ and let $`P_0`$ denote the probability that the common flip count is even since the last reset for every receiver. The reset ages are independent exponentials. Condition on those ages and the common flips. Each receiver with odd parity contributes a factor $`p_i`$ where an even one would contribute $`1-p_i`$. With $`u=\max_i p_i/(1-p_i)`$, averaging gives

```math
(1-Q)+Q(1-u)(1-P_0)\le F_\nu\le(1-Q)+Q(1-P_0).
```

The two failure mechanisms therefore add to leading order when the error is small. A uniform allocation argument controls that small-error limit even when some branch strengths tend to zero.

## Optimizing the fixed split

The largest $`Q`$ is its value $`Q_*`$ at equal full-use splitting, with $`\gamma_*=\xi\Gamma/R`$. To see this, write

```math
\log(1-p_i)=
\log\left([2(1+\beta^2)+4\beta]\gamma_i+2d\right)
-\log\left(2(1+\beta^2)\gamma_i+2d\right)-\log 2.
```

For $`d\gt0`$ the first logarithm has a larger first derivative and a more negative second derivative than the second logarithm. The displayed function is increasing and concave. For $`d=0`$ it is constant. Jensen's inequality gives the bound on $`Q`$.

For $`P_0`$, the problem is the [ideal rate allocation](unanimity.md#3-equal-splitting-is-exactly-optimal-for-these-receivers) at common flip rate $`\nu`$ and reset rates $`b_i`$. Their sum is at most $`B_*=2(1+\beta^2)\xi\Gamma+2Rd`$. Thus

```math
P_0\le P_*(\nu):=\prod_{j=1}^R\frac{jb_*+\nu}{jb_*+2\nu},
\qquad
b_*=\frac{B_*}{R}.
```

Equal full-use splitting attains $`Q_*`$ and $`P_*(\nu)`$ together. Write $`T`$ for the bracket in the main result and consider sequences with $`T\to0`$. Then $`\beta\to1`$ and $`Rd/\Gamma\to0`$, so $`b_*=(1+o(1))4\xi\Gamma/R`$ and $`\nu_\pm=(1+o(1))\lambda`$. With $`p_*`$ evaluated at $`\gamma_*`$,

```math
\begin{aligned}
1-Q_* &=(1+o(1))R p_*\\
&=(1+o(1))\left[\frac{dR^2}{4\xi\Gamma}+\frac{R(\beta-1)^2}{4}\right],\\
1-P_*(\nu_\pm)&=(1+o(1))\frac{\nu_\pm H_R}{b_*}
=(1+o(1))\frac{\Omega^2 R H_R}{16\xi\Gamma^2}.
\end{aligned}
```

The first expansion follows from $`R p_*\to0`$. For the second, sum $`\log[(jb_*+2\nu)/(jb_*+\nu)]`$ and use that $`\nu H_R/b_*\to0`$. Terms with zero numerators vanish exactly.

Apply the upper comparison with $`\nu_+`$ at the equal allocation to obtain quantum failure at most $`(1+o(1))T`$. For the converse it suffices to examine allocations with quantum failure $`O(T)`$, since the equal split already reaches that order. Setting the odd-set rate to zero raises every stationary moment and gives all-correct probability $`Q`$. Thus such an allocation must have $`1-Q=O(T)`$, so $`Q=1-O(T)`$ and $`p_i\le1-Q`$ for each $`i`$. The lower comparison with $`\nu_-`$ now gives uniformly over the competitive allocations

```math
E\ge(1-Q_*)+(1-O(T))(1-P_*(\nu_-)).
```

The two expansions give the required lower bound and finish the optimization to leading order.

## Reading the accuracy budget

The drive contribution contains $`H_R`$ because the last receiver to catch up takes the longest. The dark contribution is quadratic in $`R`$ because equal sharing weakens the signal available to correct each false reversal and the score counts a failure anywhere in the group. The static real displacement contributes a per-receiver error of order $`(\beta-1)^2`$ even when the drive vanishes.

For a group-error budget $`\epsilon`$, the separate dark and calibration ceilings at leading order are $`R\lesssim\sqrt{4\xi\Gamma\epsilon/d}`$ and $`R\lesssim4\epsilon/(\beta-1)^2`$ when the corresponding terms dominate. When two or more effects are comparable their contributions share the budget. The finite recurrence can be evaluated in $`R+1`$ moments for equal branches because it then depends only on subset size. The [verification script](../verification/verify_joint_imperfections.py) compares it to the full quantum generator for small systems and follows a numerical three-way crossover at larger $`R`$.

For example, the equal-split run at $`R=512,\ \xi=0.74`$ uses one third of the leading budget for each term. The recurrence gives group failure 0.01525 compared with 0.01547 from the leading law.
