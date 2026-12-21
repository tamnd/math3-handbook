---
title: Notes
---

## History

H. Robbins and S. Monro started the subject in 1951 [@robbins1951]. They called their method stochastic approximation. J. Kiefer and J. Wolfowitz adapted it in 1952 to find the maximum of a regression function from noisy values, with differences in the place of derivatives [@kiefer1952]. J. Blum proved in 1954 that the method converges with probability $1$, and H. Robbins and D. Siegmund gave in 1971 the theorem on almost supermartingales that proves this for many methods of the kind.

In the 1970s A. Nemirovski and D. Yudin studied the complexity of convex problems with noisy gradients, and showed that the order $1/\sqrt{k}$ of @thm:sgd-convex-rate is the best possible [@nemirovski1983]. B. Polyak and A. Juditsky proved in 1992 that averaging the iterates gives the best asymptotic covariance [@polyak1992], and D. Ruppert found the same result independently. A. Nemirovski, A. Juditsky, G. Lan and A. Shapiro showed in 2009 that steps of the order $1/\sqrt{k}$ with averaging are more reliable than the steps $1/(\mu k)$, which depend on an estimate of $\mu$ [@nemirovski2009].

Machine learning made the method central. L. Bottou argued that, for a large data set, a cheap step wins against a fast rate [@bottou2018]. N. Le Roux, M. Schmidt and F. Bach found in 2012 that a finite sum allows a linear rate with cheap steps, with SAG; [@schmidt2017] is the journal version. R. Johnson and T. Zhang gave SVRG in 2013, with a shorter proof and no table of gradients [@johnson2013], and A. Defazio, F. Bach and S. Lacoste-Julien gave SAGA in 2014 [@defazio2014].

J. Duchi, E. Hazan and Y. Singer published AdaGrad in 2011, in the setting of online learning with sparse data [@duchi2011]. D. Kingma and J. Ba proposed Adam in 2014, and it became the default method for neural networks [@kingma2015]. In 2018 S. Reddi, S. Kale and S. Kumar found an error in the proof of convergence of Adam and gave the counterexample of @sec:sgd-adaptive [@reddi2018].

## Where it goes

Chapter 12 treats nonconvex functions, such as the losses of neural networks. There SGD finds a point with a small gradient, with $\mathbb{E} \lVert \nabla f \rVert^2 = O(1/\sqrt{k})$ in place of a bound on $f - f^*$. A proximal step after each stochastic step handles a penalty such as the 1-norm of Chapter 10. The volumes C5 Data Analysis and C12 Mathematics of Machine Learning fit their models with these methods.

## Other books

The survey [@bottou2018] treats SGD, mini-batches, variance reduction and second-order ideas for machine learning, with proofs. J. Nocedal and S. Wright [@nocedal2006] treat the deterministic methods that SGD replaces. Y. Nesterov [@nesterov2018] gives the lower bounds and the rates of first-order methods.
