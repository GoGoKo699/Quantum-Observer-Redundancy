# Why every receiver pays for the slowest observers

Suppose all observers must be right on the same test. A single wrong guess costs the whole group. The [stationary counting law](unanimity.md) exhibits a logarithmic penalty compared with one observer's error. Could better quantum receivers synchronize their mistakes and avoid that penalty?

## Result and access

Use the [driven source and terminal test](model.md). There are $`R`$ observers with fixed positive rates $`\gamma_i`$ summing to at most $`\Gamma`$. Each observer processes its own field causally and gives a binary answer. There is no communication, joint optical processing across observers or feedback to the source. Arbitrarily large local quantum memories are allowed. The lower bound also permits an initially shared ancillary state, including entanglement. Future incident fields are fresh independent vacuum.

Let $`E_R^{\mathrm Q}`$ be the infimum over these receivers and allocations of

```math
\limsup_{L\to\infty}\frac1L\int_0^L
\Pr\{\exists i:\ g_i(t)\ne Z_t^{\mathrm{test}}\}\,dt .
```

Each probability uses one terminal test. Take this long-run criterion at fixed parameters first. With natural logarithms,

```math
s=\Omega/\Gamma\to0,\qquad R\to\infty,\qquad
s^2R\log R\to0
```

imply

```math
\boxed{E_R^{\mathrm Q}\sim\frac{s^2R\log R}{16}.}
```

**Attainment.** Give every observer $`\Gamma/R`$ and use [one-bit displaced counting](counting.md). Its exact joint law gives group error asymptotic to $`s^2R H_R/16`$, where $`H_R\sim\log R`$. The argument below establishes the matching lower bound, uniformly over splits. Exact finite-parameter optimality over general quantum receivers is not asserted.

## A local decision inequality

Consider two possible pure product inputs, one field per observer. Write $`u_i`$ for the modulus of the local overlap. The observers also have arbitrary shared memory in a state common to both alternatives and independent of the product inputs. They must all identify the same alternative, without communication.

For observer $`i`$, evaluate its binary measurement against local input zero for decision zero and against input one for decision one. This leaves two effects $`A_i,B_i`$ on its memory. For each local memory state the sum of these two success probabilities is at most the equal-prior Helstrom success multiplied by two. Thus, as an operator inequality,

```math
A_i+B_i\le c_i I,\qquad c_i=1+\sqrt{1-u_i^2}.
```

In particular

```math
\sqrt{A_i}B_i\sqrt{A_i}\le c_iA_i-A_i^2\le c_i^2 I/4 .
```

Set $`A=\bigotimes_i A_i`$, $`B=\bigotimes_i B_i`$. The sum of the two all-correct probabilities is at most $`\|A+B\|`$ for **any** shared memory state. A standard [positive-operator bound](https://jot.theta.ro/jot/archive/2002-048-001/2002-048-001-006.html) suffices here. For the block row $`V=[\sqrt A,\sqrt B]`$, the norm of $`VV^\dagger`$ equals the norm of $`V^\dagger V`$. The latter has diagonal blocks bounded by the identity and off-diagonal part of norm $`\|\sqrt A\sqrt B\|`$. Consequently

```math
\begin{aligned}
\|A+B\|&\le 1+\prod_i(c_i/2)\\
&\le 1+\exp\left(-\tfrac14\sum_i u_i^2\right).
\end{aligned}
```

We used $`\sqrt{1-x}\le1-x/2`$. These bounded-operator estimates are independent of memory dimension. In particular if the sum of squared local overlaps diverges, the **sum** of the two group error probabilities is at least $`1-o(1)`$. This [simultaneous discrimination](../references/related-work.md#several-observers-and-objectivity) estimate does not multiply marginal error probabilities.

## How to isolate many weak records

Measure time in units of $`1/\Gamma`$ and write $`f_i=\gamma_i/\Gamma`$. Fix $`0\lt b\lt1`$. Keep the $`k`$ smallest shares and use a lookback time $`T`$ given by

```math
k=\lfloor R/(\log R)^2\rfloor,\qquad
T=(1-b)R\log R/4 .
```

Each kept share is at most $`1/(R-k+1)`$, since at least $`R-k+1`$ shares are as large as the largest kept one. The total kept fraction $`\alpha`$ is at most $`k/(R-k+1)=O((\log R)^{-2})`$. Failure on the kept set implies group failure. Tracing out the other laboratories preserves the kept statistics even with shared entanglement, since those laboratories send no messages.

We may postpone each local processing scheme to one measurement on its own stored output and memory. On the discarded output, including any unassigned part, use the [physical projection instrument](quantum_limit.md#2-a-physical-instrument-on-the-inaccessible-output). Its two jumps are proportional to the two $`Z`$ projectors. Their rates sum to $`\nu=2(1-\alpha)`$, independently of the source state. Averaging this operation leaves the target and kept output unchanged. Conditional on event times, the intervening evolutions contain just the Hamiltonian and the kept couplings, since discarded no-count evolution contributes a scalar.

At a test time $`t\ge T`$ use the first such event after $`t-T`$ as a boundary. Reveal its time and outcome and all subsequent event times. The rank-one projection puts the source in a known pointer state independent of every older kept memory. Those memories may be entangled with each other. The next interval starts with fresh vacuum. End the final interval at the terminal projective test. We can omit paths with no boundary event when lower-bounding a nonnegative error.

Write $`d_j`$ for the lengths after the boundary, including the last truncated interval. With probability tending to one over the event times,

```math
\max_j d_j\le C\log R,\qquad
\sum_j d_j^2=(1+o(1))\frac{T}{1-\alpha}.
```

To see this uniformly, grow the Poisson process from the left edge using independent exponential spacings of rate $`\nu`$. For large $`R`$ this rate lies in $`[1,2]`$. The number of complete gaps is between $`\nu T-T^{3/4}`$ and $`\nu T+T^{3/4}`$ with probability tending to one. Round these endpoints outwards. At both deterministic counts the squared spacings have sum within $`O(T^{3/4})`$ of their count times $`2/\nu^2`$ with probability tending to one, by bounded variance and Chebyshev. A union bound on the exponential tails controls all gaps through one beyond the upper count by $`C\log R`$ for sufficiently large $`C`$. Removing the first gap and including the last partial gap changes the sum of squares by $`O((\log R)^2)`$. We restrict the positive error integral to these typical times. An additive bound by the probability of the excluded paths could overwhelm the small error being estimated.

## Field approximation on those times

For each interval of length $`d`$ let the incoming pointer sign be $`a=\pm1`$. A sign that remains fixed gives a normalized product coherent field $`C_a(d)`$ of amplitudes $`a\sqrt{f_i}`$. Let $`C_{a,u}(d)`$ use that sign up to $`u`$ and the opposite sign thereafter. These definitions describe optical vectors.

Denote the exact unnormalized endpoint fields by $`\phi_{a,a}`$ for the same sign and $`\phi_{-a,a}`$ for a changed sign. In the interaction picture of the zero-drive evolution, expand in the bounded Hamiltonian $`sX/2`$. Each insertion flips the sign. Between insertions the pointer displaces a fresh time slice of vacuum, so a fixed sequence of insertion times gives a unit vector in the field with the corresponding piecewise coherent amplitude. The norm at order $`j`$ is at most $`(sd/2)^j/j!`$ by the volume of the ordered simplex. Even and odd terms give, uniformly for $`sd\le1`$,

```math
\begin{aligned}
\phi_{a,a}&=C_a(d)+O(s^2d^2),\\
\phi_{-a,a}&=-\frac{is}{2}\int_0^d C_{a,u}(d)\,du
                  +O(s^3d^3).
\end{aligned}
```

Remainders here are vector norm estimates. Real coherent amplitudes give overlap $`\exp[-2\alpha(d-u)]`$ between the two comparison vectors, hence distance at most $`2\sqrt{\alpha d}`$. The normalized same-sign output differs from $`C_a(d)`$ by $`O(s^2d^2)`$. After removing a phase, the changed-sign field differs from the **same** comparison vector by $`O(\sqrt{\alpha d}+s^2d^2)`$ upon normalization. Indeed, divide the odd expansion by $`-isd/2`$ before normalizing. Its squared norm before that division, the transition probability, satisfies

```math
p(d)=\frac{s^2d^2}{4}
\left[1+O(\sqrt{\alpha d}+s^2d^2)\right].
```

Both $`s\max d_j`$ and $`\alpha\max d_j`$ tend to zero on the typical set. The endpoint probabilities are sign independent by the source and field sign symmetry. Given the times and initial sign, the change indicators are independent Bernoulli variables with these probabilities. Conditional on outcomes the fields form a tensor product over intervals, by the rank-one projections.

For no changes use the constant coherent field throughout. For exactly one change in interval $`j`$ place the comparison sign reversal at that interval's **end**. The error of either normalized field vector, up to phase, is bounded by

```math
O\left(s^2\sum_j d_j^2+\sqrt{\alpha\max_j d_j}\right)=o(1).
```

This follows by telescoping unit-vector products, with at most one changed interval. It bounds the error in any measurement probability, uniformly in the change index and the older shared memory. No expansion in $`sT`$ has been used.

## Pair rare histories before comparing decisions

Put $`p_j=p(d_j)`$, $`r_j=p_j/(1-p_j)`$ and $`P_0=\prod_j(1-p_j)`$. At typical times

```math
\sum_j p_j\sim s^2T/4=o(1),\qquad
P_0\sum_j r_j\sim s^2T/4 .
```

The mass of a sole change in interval $`j`$ is exactly $`P_0r_j`$. Pair it with the same mass of no change, which is possible simultaneously for all indices since $`\sum_j r_j\lt1`$. Equivalently, send the index to all kept observers for a sole change, and send index $`j`$ with probability $`r_j`$ on no change. Reveal the answer on everything unpaired. The two alternatives in a pair have opposite final signs and identical old memory states.

For the coherent comparison inputs the local squared overlaps satisfy $`u_i^2\ge\exp(-4 f_i T)`$, because the signs disagree for at most time $`T`$. Thus

```math
\sum_{i=1}^{k} u_i^2
\ge k\exp\left(-\frac{4T}{R-k+1}\right)
=(1+o(1))\frac{R^b}{(\log R)^2}\to\infty .
```

The local decision inequality and the field norm estimate give a sum of group errors at least $`1-o(1)`$ on every pair. Multiplying by **one copy** of the paired mass gives a total error at least $`(1-o(1))s^2T/4`$. The approximation error is multiplied by this rare mass too. Using an additive $`o(1)`$ error for the entire unconditional experiment would not suffice.

The bound is uniform in the initial sign, older states, typical times and fixed allocation. Integrating over the typical set retains the factor $`1-o(1)`$. It holds at all sufficiently late test times and therefore for the long-run criterion. Divide by $`s^2R\log R/16`$ and let $`b`$ decrease to zero. The upper bound from counting completes the proof.

## Consequence for the observer count

Let $`\epsilon\to0`$ and $`B=16\epsilon/s^2\to\infty`$. The largest group feasible with group error at most $`\epsilon`$ satisfies

```math
R_{\mathrm{joint}}^{\mathrm Q}\sim B/W(B),
\qquad W(B)e^{W(B)}=B .
```

At either rounded count $`(1\pm b)B/W(B)`$ the weak-drive hypothesis holds and the error divided by $`\epsilon`$ tends to $`1\pm b`$. Counting attains the lower count. Larger counts than the upper one are excluded by discarding observers without worsening the remaining group's error. This argument never requires the infimum to be attained at finite parameters.

The obstruction is local access. A joint receiver could use the overlap of the combined field, which is a product of local overlaps and may be tiny. Separate laboratories have to make **every** local answer correct. The distinction persists even though they can each retain their full output coherently.

[Finite checks](../verification/README.md) · [Counting law](unanimity.md) · [Model](model.md)
