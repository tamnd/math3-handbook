---
title: Summary
---

- The logarithmic derivative $f'/f$ turns products into sums (@def:argp-log-derivative, @eq:argp-log-rules). At a zero of order $m$ it has the residue $m$, and at a pole of order $m$ the residue $-m$ (@prop:argp-log-derivative-residues).
- The argument principle: if $\gamma$ runs once around $D$, and $f$ is meromorphic with no zero or pole on $\gamma^*$, then $\frac{1}{2\pi i} \oint_\gamma f'/f \, dz$ is the number of zeros minus the number of poles in $D$. It is the index of $f \circ \gamma$ about $0$ (@thm:argp-argument-principle, @eq:argp-winding).
- Rouché's theorem: if $|f - g| < |f|$ on the curve, then $f$ and $g$ have the same number of zeros inside (@thm:argp-rouche). It counts zeros in discs and annuli, and shows that roots depend continuously on the coefficients (@cor:argp-roots-continuous).
- Near a zero of order $m$ of $f - f(a)$, $f = f(a) + \varphi^m$ with $\varphi'(a) \ne 0$ (@thm:argp-local-form). A nonconstant holomorphic function on a region is an open map (@thm:argp-open-mapping). A univalent function has $f' \ne 0$ and a holomorphic inverse (@def:argp-univalent, @prop:argp-univalent-derivative, @thm:argp-inverse).
- Hurwitz's theorem: if $f_n \to f \not\equiv 0$ locally uniformly, the zeros of $f_n$ tend to those of $f$ (@thm:argp-hurwitz). Limits of univalent functions are univalent or constant (@cor:argp-univalent-limits).
- The integrals of $z^p f'/f$ are the power sums of the zeros, and Newton's identities give the polynomial with these zeros (@thm:argp-power-sums, @eq:argp-newton, @alg:argp-power-sums). Small changes of argument add up to the count of zeros in a polygon (@alg:argp-count).
- A real polynomial is stable when its zeros lie in the left half plane. The change of argument of $p(iy)$ is $\pi (L - R)$ (@prop:argp-imaginary-axis). The criteria of Routh and Hurwitz and of Nyquist decide stability (@thm:argp-routh-hurwitz, @thm:argp-nyquist).
