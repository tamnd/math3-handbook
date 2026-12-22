---
title: "Link: the isoperimetric inequality"
---

## The isoperimetric inequality {#sec:esm-n20-link}

This optional section links the chapter to N20 Geometric Measure Theory. The rest of the book does not depend on it.

@prop:esm-isoperimetric turns Sobolev's inequality for $p = 1$ into an inequality for sets. The way back works too, and the constant is the same. Let $\kappa$ be a number with $|E|^{(n-1)/n} \le \kappa \, S(\partial E)$ for all bounded open sets $E$ with a smooth boundary. Let $u \ge 0$ be a test function. (For a general test function use mollifications of $|u|$, since $|u|$ has the same two norms as $u$.) For almost every $t > 0$ the set $E_t = \{ u > t \}$ has a smooth boundary, by Sard's theorem. The coarea formula of N20 says that
$$ \int_{\mathbb{R}^n} |\nabla u| \, dx = \int_0^\infty S(\partial E_t) \, dt . $$ {#eq:esm-coarea}
So $\kappa \lVert \nabla u \rVert_{L^1} \ge \int_0^\infty |E_t|^{(n-1)/n} \, dt$. The last integral is at least $\lVert u \rVert_{L^{n/(n-1)}}$: write $u = \int_0^\infty 1_{E_t} \, dt$, and use that the norm of an integral is at most the integral of the norms.

So the best constant for functions is the best constant for sets. That it belongs to the ball, as in @eq:esm-ball-quotient, is the isoperimetric inequality. N20 proves it for all sets of finite perimeter, a class that contains the Lipschitz domains. Talenti's proof of @eq:esm-best-constant starts from it (@exr:esm-talenti).
