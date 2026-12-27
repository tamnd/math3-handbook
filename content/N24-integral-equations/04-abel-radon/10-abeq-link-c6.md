---
title: "Link: tomography"
---

This section connects the chapter with the pictures of C6. Nothing later depends on it.

## Filtered back-projection {#sec:abeq-link-back-projection link=C6}

C6, Section 8.8 has the same transform @def:imgp-radon, with $s$ for our $p$. The angle $\varphi$ and the Fourier transform are the same. Its slice theorem @thm:imgp-fourier-slice is @eq:abeq-slice, and its formula @eq:imgp-polar with $|\sigma|$ is the step to @eq:abeq-stability.

C6 computes $f$ from $Rf$ by [[filtered-back-projection|filtered back-projection]] (@thm:imgp-filtered-back-projection): multiply $\hat g(\varphi, \sigma)$ by $|\sigma|$, transform back, and integrate over all lines through $x$. Radon's formula @eq:abeq-radon does the two steps in the other order. It first takes the mean over the lines at each distance from $x$, and then it filters with $-\frac{1}{\pi q} \frac{d}{dq}$. For one point $x$ the second order needs one sum over $q$. For a whole picture the first order is faster, because the filter acts only once on each angle.

The factor $|\sigma|$ is not a mistake against the factor $|\sigma|^{1/2}$ of @thm:abeq-stability. The integral over the lines through $x$ is itself smoothing, and it gives the other half back.

## How many lines? {#sec:abeq-link-sampling link=C6}

Let $f$ be 0 for $|x| > b$, and let $\hat f$ be small for $|\xi| > N$. On each angle a function with frequencies up to $N$ needs samples with the distance $d \le \frac{1}{2N}$. By @eq:abeq-slice the angles $\varphi_k = \frac{\pi k}{M}$ give $\hat f$ on $M$ lines through 0. On the circle $|\xi| = N$ two neighbors have the distance of about $\frac{\pi N}{M}$. Since $f$ is 0 outside a disc with the diameter $2b$, samples of $\hat f$ should have a distance of at most $\frac{1}{2b}$. This gives the rule
$$ M \ge 2\pi b N . $$ {#eq:abeq-angles}
The picture of C6 has $b = 1$ and $d = \frac{1}{64}$, so $N = 32$ and $2\pi b N \approx 201$. C6 takes 180 angles, which is a little less. The rule is a guide for the size and not a theorem.

## A missing sector of angles {#sec:abeq-link-missing-sector link=C6}

Suppose that the scanner cannot reach the angles with $|\varphi| < \delta$. By @eq:abeq-slice we then do not know $\hat f$ in a double sector around the first axis. If $f$ has compact support, $\hat f$ is an entire function of two complex variables, and its values outside the sector still determine it. So there is only one $f$.

But the solution is not stable. Take the wave of @ex:abeq-wave with $N = 16$ and $\delta = 10^\circ$. By @eq:abeq-wave all known line integrals have a size of at most $e^{-\pi N^2 \sin^2 \delta} \approx 3 \cdot 10^{-11}$, while the wave has the height 1. No instrument sees this. In a picture from such data the edges with a normal in the missing sector are blurred. The planned volume Inverse Problems treats such questions in general: what can be found in a stable way, and what a method adds from outside the data.
