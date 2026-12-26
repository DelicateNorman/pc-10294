---
title: "The sharp energy-level horizontal estimate for geometric kinetic Fokker–Planck"
author: "Xinglang Zhang and Zhiqing Cui"
date: "26 December 2026"
geometry: margin=23mm
fontsize: 11pt
---

# The endpoint theorem

Let $M$ be any smooth compact Riemannian manifold without boundary, with $\mu$ the normalized base volume times the standard Gaussian measure in the tangent fibers. Let $\xi$ be the geodesic spray. Use the Gaussian Sobolev spaces of Villani [1, (8.8)–(8.9)] and write
$$
 \mathcal H=L^2(TM,\mu),\qquad
 P=I-\Delta_H,\qquad A=P^{1/3},\qquad B=I-\Delta_V^\mu .
$$
The horizontal Laplacian and the vertical Ornstein–Uhlenbeck operator are nonpositive. The positive operators $P,B$ are self-adjoint and bounded below by the identity. In particular $V=H^{0,1}(\mu)$ is the form domain of $B$, with
$$
 \|f\|_V^2=\|f\|^2+\|\nabla_V f\|^2 ,
 \qquad V'=H^{0,-1}(\mu).
$$
The dual uses the pivot $\mathcal H$. The form defines $B:V\to V'$ isometrically. Unsubscripted norms are in $\mathcal H$.

**Theorem.** Every $f\in V$ with distributional $\xi f\in V'$ satisfies
$$
 \boxed{\displaystyle
 \|f\|_{H^{1/3,0}(\mu)}=\|A^{1/2}f\|
 \le C_M\|(B+\xi)f\|_{V'}
 \le C_M(\|f\|_V+\|\xi f\|_{V'}).}                                   \tag{1}
$$
This proves the endpoint of [1, conjecture (12.5)] and PC-10294. Every smaller horizontal exponent follows by the spectral theorem. For $\dim M\ge1$ no larger exponent works, even on smooth compactly supported tests. In dimension zero the estimate is immediate.

The input is the known maximal estimate [1, Theorem 12.1(i), (12.1)]. The key observation is that the **symmetric part of the shifted inverse** has two descriptions. Its quadratic form measures vertical energy, while its range has two-thirds of a horizontal derivative. Positivity converts the latter mapping bound into a form bound with half that exponent on each side.

# Shifted inverses

On $\mathcal D=C_c^\infty(TM)$ take $Q_\pm=B\pm\xi$. These are formal adjoints, since geodesic flow preserves volume and speed, hence $\mu$. Thus
$$
 \operatorname{Re}\langle Q_\pm h,h\rangle=\|h\|_V^2,
 \qquad \|h\|\le\|Q_\pm h\|,\qquad h\in\mathcal D .                    \tag{2}
$$
With $L=\xi-\Delta_V^\mu$ we have $Q_+=I+L$. The cited maximal estimate gives
$$
 \|Ah\|\le C(\|Lh\|+\|h\|)\le3C\|Q_+h\|.
$$
The velocity reflection $h(x,v)\mapsto h(x,-v)$ is unitary, preserves horizontal and vertical Laplacians by parallel transport and fiber symmetry, and reverses $\xi$. Consequently
$$
 \|Ah\|\le C_0\|Q_\pm h\|.                                          \tag{3}
$$
All assertions may be read on real Hilbert spaces, or complexified by taking real parts in the energy identities.

## Density of the two ranges

We give details to avoid any extra domain assumption. If $u\in\mathcal H$ is orthogonal to $Q_\pm\mathcal D$, then $Q_\mp u=0$ distributionally. We show that either homogeneous equation has only the zero $\mathcal H$ solution.

Use finitely many base charts with smooth local orthonormal frames and a subordinate nonnegative partition $\psi_i$ of unity with compact chart supports. In the coordinates $(x,z)$ of each frame, the vertical operator is $I-\Delta_z+z\cdot\partial_z$. The remaining differential terms are first order with smooth coefficients. Local convolution by a smooth approximate identity gives smooth $u_\delta$ with
$$
 u_\delta\to u,\qquad Q_\mp u_\delta\to0\quad\text{in }L^2_{\rm loc}.
$$
Here we mollify on slightly larger chart neighborhoods of each compact set. In fact the second-order terms have constant coefficients. The commutator of $b\cdot\partial$ and convolution by $\eta_\delta$ is locally bounded on $L^2$ uniformly in $\delta$ by the Lipschitz bound for $b$ and the uniform $L^1$ norms of $|z'|\,|\nabla\eta_\delta(z')|$ and $\eta_\delta$. This follows by integrating the derivative by parts in the convolution, where $z'$ denotes the full coordinate difference. The commutator tends to zero on smooth functions, hence on local $L^2$ by approximation. On compact sets the coordinate and weighted densities are equivalent.

Choose a smooth radial velocity cutoff $\chi_R$ equal to one through speed $R$, vanishing beyond $2R$, with $|\nabla_V\chi_R|\le C/R$. Then $\xi\chi_R=0$. For a fixed $R$ test the mollified equation of sign $s\in\{-1,1\}$ against $\psi_i\chi_R^2 u_\delta$. Taking real parts, bounding the vertical cross term by half the cutoff gradient energy of $u_\delta$ plus $2\int\psi_i|\nabla_V\chi_R|^2|u_\delta|^2d\mu$, and discarding the remaining nonnegative gradient energy gives in the limit
$$
 \int\psi_i\chi_R^2|u|^2d\mu
 \le 2\int\psi_i|\nabla_V\chi_R|^2 |u|^2d\mu
       +\frac{s}{2}\int\chi_R^2(\xi\psi_i)|u|^2d\mu .
$$
The spray term cancels on summing the chart inequalities. Since the right side after summing is at most $2C^2R^{-2}\|u\|^2$, letting $R\to\infty$ proves $u=0$.

Thus both $Q_\pm\mathcal D$ are dense. By (2) the inverses on these ranges extend uniquely to bounded maps $R_\pm$ on $\mathcal H$. The identity
$$
 \langle R_+ Q_+ h,Q_- k\rangle=\langle Q_+ h,R_- Q_- k\rangle
$$
for $h,k\in\mathcal D$ implies $R_- = R_+^*$ by density. By closedness of $A$ and (3), the ranges of $R_\pm$ lie in $D(A)$ and $\|A R_\pm\|\le C_0$.

# Positivity and duality

Set $S=(R_++R_-)/2$. It is positive and self-adjoint, since on the dense set $g=Q_-h$,
$$
 \langle Sg,g\rangle=\operatorname{Re}\langle h,Q_-h\rangle=\|h\|_V^2.    \tag{4}
$$
We know $\|AS\|\le C_0$. Since $S=(AS)^* A^{-1}$, for all $g\in\mathcal H$,
$$
 \|Sg\|\le C_0\|A^{-1}g\|,\qquad S^2\le C_0^2 A^{-2}.
$$
Taking operator square roots gives
$$
 0\le S\le C_0 A^{-1}.                                               \tag{5}
$$
For clarity, the monotonicity used here follows by integrating $X(X+tI)^{-1}=I-t(X+tI)^{-1}$ against $t^{-1/2}dt/\pi$ for $t>0$. This gives $X^{1/2}$ by scalar spectral calculus for bounded positive $X$. Resolvents reverse order by conjugating a positive operator inequality by the inverse square root of the smaller shifted operator. No commutation between $A$ and $S$ is used.

Let $f$ be as in the theorem and $F=(B+\xi)f\in V'$. For $g=Q_-h$, $h\in\mathcal D$, equations (4) and (5) give
$$
 |\langle f,g\rangle|=|\langle F,h\rangle|
 \le\|F\|_{V'}\|h\|_V
 \le\sqrt{C_0}\,\|F\|_{V'}\|A^{-1/2}g\|.
$$
Both ends are continuous in the $\mathcal H$ norm of $g$, so this holds for every $g\in\mathcal H$. Taking $g=A\mathbf1_{[1,N]}(A)f$ and letting $N\to\infty$ proves $f\in D(A^{1/2})$ with (1). In particular no approximation of $f$ in a transport graph norm has been presumed.

# Optimality on each positive-dimensional manifold

On one coordinate ball take nonzero $a\in C_c^\infty$ and a smooth real phase $\theta$ with $|\nabla\theta|$ bounded below on the support of $a$, for example a coordinate. Write $n=\dim M\ge1$. For integers $k\ge1$, put $\delta=k^{-1/3}$ and take
$$
 b_k=a e^{ik\theta},\qquad
 h_\delta(x,v)=\delta^{-n/2}h(|v|^2/\delta^2),\qquad
 f_k=b_k h_\delta ,
$$
with $h$ smooth, compactly supported and nonzero on some positive interval. Extend by zero outside the chart in the base. Fiber scaling gives $\|f_k\|\asymp1$ and $\|f_k\|_V=O(\delta^{-1})$. The radial factor is horizontally constant, so $\xi f_k=(v\cdot\nabla b_k) h_\delta$.

Define $H(s)=-\frac12\int_s^\infty h(r)dr$ for $s\ge0$ and $H_\delta=\delta^{-n/2}H(|v|^2/\delta^2)$. Then
$$
 v h_\delta=\delta^2\nabla_V H_\delta.
$$
Pair with a vertical energy test and integrate by parts against the Gaussian. The derivative hits the test or produces the multiplier $v$. Both $H_\delta$ and $|v|H_\delta$ have uniformly bounded fiber $L^2$ norm. Hence
$$
 \|\xi f_k\|_{V'}\le C\delta^2\|\nabla b_k\|_{L^2(M)}
 =O(k^{1/3}).
$$

On the horizontal side $P f_k=((I-\Delta_M)b_k)h_\delta$ because parallel transport preserves the radial factor. Thus $\langle P f_k,f_k\rangle\ge c k^2$ for large $k$, and $\|P f_k\|\le C k^2$. The spectral distribution of $P$ on $f_k/\|f_k\|$ has first moment at least $c'k^2$ and second moment at most $C'k^4$. By Cauchy–Schwarz its mass above $c'k^2/2$ is bounded below by a positive constant independent of $k$. Therefore $\|f_k\|_{H^{\alpha,0}(\mu)}\ge c_\alpha k^\alpha$ for $\alpha>0$. This rules out every $\alpha>1/3$ with the stated right side. The complex tests also disprove such a real estimate, which would extend to their real and imaginary parts together.

# Reference

[1] C. Villani, *On the kinetic Fokker–Planck equation in curved geometry*, [arXiv:2608.14904v3](https://arxiv.org/abs/2608.14904v3), (8.8)–(8.9), Theorem 12.1(i) and Remark 12.2(viii), especially (12.5).
