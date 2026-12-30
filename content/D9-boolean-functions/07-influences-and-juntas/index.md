---
title: The theorems of Kahn, Kalai and Linial and of Friedgut
---

Chapter 2 proved that every Boolean function $f$ on $n$ bits has a coordinate with influence at least $\operatorname{Var}(f)/n$. This chapter shows that the true bound is larger by a factor of order $\ln n$. The theorem of Kahn, Kalai and Linial gives a coordinate with influence at least $\operatorname{Var}(f) \ln n / (n \ln 81)$, and the tribes function shows that the order $\ln n / n$ cannot be improved. The proof applies the hypercontractive inequality of Chapter 6 to the derivatives $D_i f$, which are $0$ on most of the cube. The same method gives Talagrand's inequality and the theorem of Benjamini, Kalai and Schramm on noise sensitivity. It also gives Friedgut's theorem: a function with small total influence is close to a function of few bits, and the number of these bits does not depend on $n$. @fig:kkln-influences compares the largest influence of two families of functions with the two bounds.

::: figure fig:kkln-influences {fig=d9-kkln-influences width=0.85}
The largest influence of $\mathrm{Tribes}_{w, s}$ with $s = s_w$ for $w = 3, \dots, 14$ (filled dots) and of $\mathrm{Maj}_n$ for $n = 2^k + 1$, $k = 1, \dots, 17$ (hollow dots), against the number $n$ of bits, on logarithmic scales. The dashed line is $1/n$, the bound of Poincaré for a balanced function, and the solid line is $\ln n / n$. The influences of tribes stay between $0.74$ and $0.82$ times $\ln n / n$. Those of the majority are between $1$ and $1.09$ times $\sqrt{2/(\pi n)}$, much larger for large $n$.
:::

## Goals

After this chapter you can:

- prove that every Boolean $f$ on $n$ bits has a coordinate with influence at least $\operatorname{Var}(f) \ln n / (n \ln 81)$, and the sharper bound $\operatorname{MaxInf}[f] \ge 9 \, I'^{-2} \, 9^{-I'}$ with $I' = \mathbf{I}[f]/\operatorname{Var}(f)$;
- prove Talagrand's inequality for real functions on the cube, and get from it the theorem of Kahn, Kalai and Linial with the constant $\frac{1}{8}$;
- prove that a sequence of Boolean functions with $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ is noise sensitive;
- find the best function of a given set $J$ of bits, and bound its distance from $f$ above and below by the Fourier weight outside $J$;
- prove Friedgut's theorem with the bound $27^{\mathbf{I}[f]/\varepsilon}$ on the number of bits, and show with tribes that the number must grow exponentially with $\mathbf{I}[f]$.

## Prerequisites

You need Chapter 1: the Fourier expansion (@thm:wcub-expansion), Parseval's identity (@thm:wcub-parseval), the [[fourier-weight|weights]] (@def:wcub-weight), the means over coordinates (@prop:wcub-averaging) and the distance of two functions (@prop:wcub-distance). You need from Chapter 2 the [[influence-of-coordinate|influence]] and the [[discrete-derivative-cube|derivative]] (@def:infl-influence, @def:infl-derivative, @prop:infl-fourier, @prop:infl-monotone), the inequality of Poincaré (@thm:infl-poincare) and the [[tribes-function|tribes function]] (@def:infl-tribes, @prop:infl-tribes). From Chapter 3 you need the sensitivity (@def:dsen-sensitivity, @eq:dsen-mean-sensitivity, @thm:dsen-sensitivity, @thm:dsen-nisan-szegedy). You need the noise sensitive sequences of Chapter 4 (@def:nstb-sensitive, @prop:nstb-sensitive), and the distance and the spectral concentration of Chapter 5 (@def:tlrn-distance, @prop:tlrn-influence). From Chapter 6 you need the [[hypercontractive-inequality|hypercontractive inequality]] in two forms, @thm:hypc-two-four and @thm:hypc-main; this chapter does not prove them again. From analysis you need Hölder's inequality (@thm:lsp-holder). From probability you need the inequalities of Jensen (@thm:jensen) and of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation), and from D1 the inequalities of Bonferroni (@thm:bonferroni). Single places use @prop:lsp-inclusions, @thm:hoeffding, @def:gnp-monotone and @thm:tlrn-low-degree.
