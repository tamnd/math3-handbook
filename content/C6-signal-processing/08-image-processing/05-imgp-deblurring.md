---
title: Undoing a blur
---

A camera moves while its shutter is open, and each point marks several pixels in a row. If we know the movement, can we compute the sharp picture?

To keep the algebra exact, we let the indices wrap around in this section. So $i$ is taken modulo $M$ and $j$ modulo $N$. Let $\omega_n$ be the number $e^{-2\pi \mathrm{i}/n}$. The DFT of an image is
$$ \hat f[k, l] = \sum_{i=0}^{M-1} \sum_{j=0}^{N-1} f[i, j] \, \omega_M^{ki} \, \omega_N^{lj} . $$ {#eq:imgp-dft}

::: definition def:imgp-blur (Model of a blurred image)
A blurred image with noise is
$$ g = h * f + w , \qquad (h * f)[i, j] = \sum_{k=0}^{M-1} \sum_{l=0}^{N-1} h[k, l] \, f[i - k, \, j - l] , $$ {#eq:imgp-blur}
where $f$ is the sharp image, $h$ is a known real mask, the *blur*, and $w$ is the noise. The indices wrap around.
:::

::: lean def:imgp-blur
:::

The convolution theorem (@thm:tgi-convolution), used in both indices, turns this into $\hat g = \hat h \hat f + \hat w$, one equation for each frequency. **Deconvolution** is the task to find $f$ from $g$ and $h$. The first idea is to divide by $\hat h$. The result is $\hat f + \hat w / \hat h$. For white noise with standard deviation $\sigma$ the mean of its squared error is
$$ \sigma^2 \cdot \frac{1}{MN} \sum_{k, l} \frac{1}{|\hat h[k, l]|^2} $$ {#eq:imgp-plain-error}
per pixel, if no $\hat h[k, l]$ is $0$.

For example, let $h$ be the mean of $7$ pixels in a row, on a picture with $64$ columns. The smallest $|\hat h|$ is $0.0164$, and the root of the mean in @eq:imgp-plain-error is $19.5$. So noise of $0.01$, which nobody sees, becomes noise of $0.195$.

## The filter of Wiener

As in @sec:fltr-wiener we describe the image and the noise by their mean behavior. Let $f$ and $w$ be random images with mean $0$ whose entries have finite second moments. Suppose that the covariance of $f$ depends only on the difference of the pixels,
$$ \mathbb{E} \, f[i, j] \, f[i + k, \, j + l] = r_f[k, l] \qquad \text{for all } i, j , $$ {#eq:imgp-stationary}
and the same for $w$ with $r_w$. Suppose also that every entry of $f$ is uncorrelated with every entry of $w$. The transforms $S_f = \hat r_f$ and $S_w = \hat r_w$ are the *power spectra*. They are real and at least $0$, because $\mathbb{E} |\hat f[k, l]|^2 = MN \, S_f[k, l]$. For white noise $S_w = \sigma^2$.

::: proposition prop:imgp-wiener-deconvolution (Deconvolution by Wiener's filter) {lean="none: the least mean error among linear maps needs the two-dimensional discrete Fourier transform of random images with the power spectra of the model, which Mathlib does not combine"}
In this model let $S_w[k, l] > 0$ for all $k, l$. Among all linear maps $B \colon \mathbb{R}^{M \times N} \to \mathbb{R}^{M \times N}$ the mean error $\mathbb{E} \lVert Bg - f \rVert^2$ is least for exactly one, the convolution with the mask $v$ that has
$$ \hat v = \frac{\overline{\hat h} \, S_f}{|\hat h|^2 S_f + S_w} . $$ {#eq:imgp-wiener}
The least mean error per pixel is $\displaystyle \frac{1}{MN} \sum_{k, l} \frac{S_f S_w}{|\hat h|^2 S_f + S_w}$.
:::

The idea is the one of the [[orthogonal-projection|orthogonal projection]]. The best $Bg$ makes the error uncorrelated with every entry of $g$. This condition is again a convolution, and the DFT solves it frequency by frequency. You carry this out in @exr:imgp-wiener. For $h = \delta$, no blur, $\hat v = \frac{S_f}{S_f + S_w}$ is the filter of @sec:fltr-wiener.

Where $|\hat h|^2 S_f$ is much larger than $S_w$, the filter nearly divides by $\hat h$. Where it is much smaller, the factor $\hat h \hat v$ on the image is nearly $0$.

Suppose that we know nothing on the spectra and set the ratio $S_w / S_f$ to a constant $\lambda^2 > 0$. Then
$$ \hat v = \frac{\overline{\hat h}}{|\hat h|^2 + \lambda^2} . $$ {#eq:imgp-tikhonov}
This is [[tikhonov-regularization|Tikhonov's method]] (@def:svdc-tikhonov) for the matrix $A$ of the map $f \mapsto h * f$. The DFT diagonalizes $A$ with the numbers $\hat h[k, l]$, so its singular values are the $|\hat h[k, l]|$. The factor $\hat h \hat v = \frac{|\hat h|^2}{|\hat h|^2 + \lambda^2}$ is the one in @thm:svdc-filter.

@fig:imgp-deblurring compares the filter of Wiener with the plain division.

::: figure fig:imgp-deblurring {fig=c6-imgp-deblurring width=0.95}
From left to right: a test picture of $64 \times 64$ pixels, the picture blurred over $7$ pixels in each row with noise of $0.01$, the division by $\hat h$, and the filter of Wiener.
:::

The values of the test picture lie between $0$ and $1$. The error is the root of the mean square over all pixels. It is $0.120$ for the blurred picture and $0.196$ after the division, close to the prediction. So the division makes the picture worse.

For the filter of Wiener we subtract the mean and take a model for the covariance. It is $v_0 \, 0.95^{|k| + |l|}$, summed over all copies of $(k, l)$ modulo $64$, with the variance $v_0$ of the picture. The error falls to $0.070$. The method of Tikhonov with the best of seven values $\lambda^2$ from $10^{-4}$ to $10^{-1}$ gives $0.072$. But a linear filter that removes the noise also removes high frequencies. So a sharp edge becomes soft or gets waves beside it. The next section leaves the linear filters.

::: check chk:imgp-deblurring
1. Let $\hat h[k, l] = 0$ for one frequency. What is $\hat v[k, l]$ in @eq:imgp-wiener there, and why is this sensible?
2. What happens to $\hat v$ if the noise tends to $0$ and no $\hat h[k, l]$ is $0$?
3. In the example the noise grows from $0.01$ to $0.02$. How does the error of the plain division change?
:::
