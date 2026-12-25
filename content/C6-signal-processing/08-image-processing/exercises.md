---
title: Exercises
---

::: exercise exr:imgp-mean {level=1}
Apply the mean of $3 \times 3$ pixels to the image
$$ \begin{pmatrix} 0 & 0 & 9 & 9 \\ 0 & 0 & 9 & 9 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} $$
with the nearest pixel outside. Use two passes, first along the rows and then along the columns.
:::

::: exercise exr:imgp-median-rows {level=1}
An image has the rows $(1, 1, 5, 5)$, $(1, 9, 5, 5)$ and $(1, 1, 5, 5)$. Compute the median of the $3 \times 3$ window for the two inner pixels of the middle row. Compute the mean of the same windows too.
:::

::: exercise exr:imgp-binomial {level=1}
Is the mask with the rows $(1, 2, 1)$, $(2, 4, 2)$, $(1, 2, 1)$ separable? By which number must you divide it to keep constant images?
:::

::: exercise exr:imgp-separable {level=2}
Prove @prop:imgp-separable. Show that the second part holds also at the border, with the nearest pixel outside in both passes.
:::

::: exercise exr:imgp-ramp {level=2}
Let $f[i, j] = \alpha j + \beta i + \gamma$. Compute both outputs of the masks @eq:imgp-sobel at an inner pixel. What does the first mask give in the first column?
:::

::: exercise exr:imgp-equalization {level=2}
Prove part 2 of @prop:imgp-equalization. Give an image and a $t$ for which the share is less than $t$.
:::

::: exercise exr:imgp-median {level=2}
Prove @prop:imgp-median. Show with an example that part 1 fails for a decreasing function in place of a nondecreasing one when the window has an even number of pixels and the lower middle value is taken.
:::

::: exercise exr:imgp-square {level=2}
Let $f$ be $1$ on the square $|x_1| \le \frac12$, $|x_2| \le \frac12$, and $0$ outside. Compute the projections at the angles $0^\circ$ and $45^\circ$. Check that both have the same integral.
:::

::: exercise exr:imgp-two-pixels {level=2}
Let $X = (X_1, X_2)$ have the covariance matrix with the rows $(1, \rho)$ and $(\rho, 1)$, where $0 < \rho < 1$. Find the Karhunen-Loève transform and its coding gain. Compare it with the cosines for $N = 2$, and compute the gain for $\rho = 0.95$ in dB.
:::

::: exercise exr:imgp-ramp-kernel {level=2}
Compute $K(s) = \int_{-1/(2d)}^{1/(2d)} |\sigma| \, e^{2\pi i s \sigma} \, d\sigma$ at the points $s = ld$, and derive @eq:imgp-ramp-kernel.
:::

::: exercise exr:imgp-dct {level=3}
Prove @prop:imgp-dct.
:::

::: exercise exr:imgp-gradient-norm {level=3}
Let $D$ be the map of @def:imgp-total-variation.

1. Show that $\lVert Du \rVert^2 \le 8 \lVert u \rVert^2$ for every image $u$.
2. Use @prop:imgp-dct to find the smallest constant for images with $N \times N$ pixels, $N \ge 2$.
:::

::: exercise exr:imgp-box {level=3}
Let $f$ be one row with $n_1$ zeros, then $w$ entries $h > 0$, then $n_2$ zeros. Find the solution of @eq:imgp-rof for small $\lambda > 0$, and say how small $\lambda$ must be. Compute it for $n_1 = n_2 = 4$, $w = 2$, $h = 3$ and $\lambda = 1$.
:::

::: exercise exr:imgp-wiener {level=3}
Prove @prop:imgp-wiener-deconvolution in these steps.

1. Show that $\mathbb{E} \, \overline{\hat f[k]} \, \hat f[k']$ is $0$ for two different frequencies, and $MN \, S_f[k]$ for equal ones.
2. Let $V$ be the convolution with $v$. Show that $\mathbb{E} \, (Vg - f)[x] \, g[y] = 0$ for all pixels $x, y$.
3. Deduce $\mathbb{E} \lVert Bg - f \rVert^2 = \mathbb{E} \lVert (B - V) g \rVert^2 + \mathbb{E} \lVert Vg - f \rVert^2$, and finish the proof.
:::

::: exercise exr:imgp-zero-crossings {level=4 source=marrhildreth1980}
Marr and Hildreth look for edges at the zeros of $\Delta (G_s * f)$. Write a report.

1. Compute $\Delta G_s$, and show that its integral is $0$.
2. Why does one filter $\Delta G_s$ suffice, where the gradient needs two? Is it separable?
3. Compare the zeros with the largest slope for a step along a line and for a disc of radius $R$. How far apart are they for the disc?
4. A zero of $\Delta u$ need not be an edge. Give an example in one dimension.
:::

::: exercise exr:imgp-scale-axioms {level=4 source=witkin1983}
Which properties force the Gaussian on one line? Let $k$ be a probability density on $\mathbb{R}$ with mean $0$ and variance $1$, and let $k_t(x) = \frac{1}{\sqrt t} k(\frac{x}{\sqrt t})$ for $t > 0$. Suppose that $k_s * k_t = k_{s+t}$ for all $s, t > 0$.

1. Show that $k$ is the density of the standard normal law.
2. Which of the assumptions says that all widths are treated alike, and which one says that smoothing twice is smoothing once?
3. Read in Witkin's paper how he follows the zeros of the second derivative through all widths.
:::

::: exercise exr:imgp-compute {level=2 compute=true}
Compute the projections of the ellipses `Phantom` in `examples/C6/imaging` at $8$, $16$, $32$, $64$ and $180$ angles. Rebuild the picture with @alg:imgp-back-projection on $64 \times 64$ pixels, and print the root of the mean square error. From how many angles on does the error nearly stop falling?
:::

::: exercise exr:imgp-lean {level=2 lean=true}
Prove in Lean that $e^{-x^2} e^{-y^2} = e^{-(x^2 + y^2)}$ for real $x$ and $y$. Does this belong to @thm:imgp-gaussian or to its converse?
:::

::: lean exr:imgp-lean
:::

## Talk about it

- Explain to a friend why the program that finds the disc first makes the picture less sharp.
- Discuss with your group: a photograph of a page of text has noise. Which filters of this chapter would you try, and what would each do to the thin strokes?
- Teach someone how a scanner sees the inside of a body. Use the shadows of a cup and a pencil from three directions.
- Project: take a photograph in gray, and run the steps of @alg:imgp-jpeg on all its blocks for several scales. Plot the number of coefficients that are not $0$ against the error.
