# Verification and alternate argument

26 December 2026 UTC. The public card marked the problem open. We checked equation (12.5) in the third version of Villani's notes, including the endpoint, the zeroth-order term and the vertical negative norm. The input used from the notes is the scalar maximal estimate (12.1). A repository search by problem label did not return another solution.

The first step was to combine the two signs of the transport term, since velocity reflection preserves the horizontal Sobolev norm. This gives a gain of two-thirds of a horizontal derivative for both shifted inverses. The real part of the inverse quadratic form equals the vertical energy of the solution. The paper uses operator square roots to get the required symmetric form bound.

## Independent midpoint argument

Here is a second proof of the crucial bound. Use the paper's notation and complexify the Hilbert space. Both $A R_-$ and $A R_+$ are bounded by $C_0$. Thus $R_- A$, initially on $D(A)$, extends boundedly with the same bound by taking adjoints. Let $u,v$ have bounded spectral support for $A$. Using an inner product linear in its first slot, apply the three-lines theorem to
$$
 z\longmapsto \langle R_- A^{1-z}u,A^{\bar z}v\rangle,
 \qquad 0\le\operatorname{Re}z\le1.
$$
The function is bounded on the strip by the spectral support condition. On the boundary lines move one full power onto either $R_- A$ or $A R_-$, with imaginary powers unitary. The midpoint is therefore bounded by $C_0\|u\|\|v\|$. Taking $u=v=A^{-1/2}g$ for spectrally truncated $g$ gives
$$
 |\langle R_-g,g\rangle|\le C_0\|A^{-1/2}g\|^2 .
$$
Pass to general $g$ by $L^2$ continuity and use (4) of the paper. This route needs no commutator estimate for a fractional horizontal power and gives the same endpoint.

## Domain and sharpness audits

* The range proof uses orthonormal moving frames before local convolution so that the second-order coefficients are constant. The radial cutoff is invariant under the spray. First the chartwise mollification is removed at fixed cutoff radius, then the partition is summed, and finally the radius goes to infinity. No uniform control of chart commutators as velocity grows is required.
* The final duality argument only needs testing against compactly supported smooth functions and density of the shifted adjoint range. We checked the distributional sign and the low-frequency constant mode. Omitting the zeroth-order term would already fail for the constant function.
* In the high-frequency example the radial velocity factor is unchanged by parallel transport. Its velocity derivative carries one inverse power of the scale. The vertical divergence primitive of $v h_\delta$ gains two powers, including the correction for Gaussian rather than Lebesgue measure. Balancing the two terms gives $\delta=k^{-1/3}$. The spectral second-moment argument works without a global phase coordinate.
* The rational diagnostic checked 42 resolvent pairs by exact elimination. It checks positivity of the symmetric part, the two factorizations of that part, the squared and unsquared comparisons, and the dual inequality. False commutation was detected in 36 cases, omission of an adjoint in 42 and a full-power gain in 41. These tests supplement the analytic proof.
