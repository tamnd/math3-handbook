---
title: Summary
---

- A digital image is a table of gray values (@def:imgp-image). If the mask has rank $1$, two passes suffice (@def:imgp-separable, @prop:imgp-separable).
- The Gaussians are the only continuous integrable functions in the plane, up to a factor, that are products and do not change under rotations (@thm:imgp-gaussian). Smoothing at all widths solves the heat equation and never exceeds the old bounds (@prop:imgp-scale-space).
- The gradient of a smoothed step is largest on the edge and points across it (@def:imgp-gradient, @prop:imgp-edge). Canny's detector keeps the largest values across the edge and uses two thresholds (@alg:imgp-canny).
- Histogram equalization spreads the gray values (@prop:imgp-equalization). The median filter removes single wrong values and keeps monotone rows, so it keeps edges (@prop:imgp-median).
- Division by $\hat h$ undoes a blur but magnifies the noise (@def:imgp-blur). The filter of Wiener has the least mean error among all linear maps (@prop:imgp-wiener-deconvolution).
- Total variation denoising subtracts from $f$ its projection onto a convex set (@def:imgp-total-variation, @thm:imgp-chambolle, @alg:imgp-chambolle).
- The cosines of type II are the eigenvectors of the second difference with reflecting ends (@prop:imgp-dct). The Karhunen-Loève transform keeps the most mean energy in $k$ coefficients for every $k$ (@thm:imgp-karhunen-loeve). JPEG rounds the coefficients of blocks with steps from a table (@alg:imgp-jpeg).
- The transform of a projection is $\hat f$ on a line through $0$ (@def:imgp-radon, @thm:imgp-fourier-slice). Filtered back-projection returns $f$, or $f$ smoothed by a known function (@thm:imgp-filtered-back-projection, @alg:imgp-back-projection).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G_s$ | the Gaussian of width $s$ in the plane, with the integral 1 | @sec:imgp-gaussian |
| $\nabla f[i,j]$ | the pair of the central differences at a pixel | @sec:imgp-edges |
| $\hat f$ | the Fourier transform in the plane, and in @sec:imgp-deblurring the DFT of an image | @sec:imgp-deblurring |
| $S_f$ | the power spectrum of a random image | @sec:imgp-deblurring |
| $D$ | the map to the forward differences along rows and columns | @sec:imgp-total-variation |
| $\operatorname{TV}(u)$ | the discrete total variation of an image | @sec:imgp-total-variation |
| $c_k$ | the vectors of the cosine transform of type II | @sec:imgp-jpeg |
| $Rf$ | the Radon transform, the integrals over all lines | @sec:imgp-radon |
| $\theta^\perp$ | the direction of the lines at the angle $\varphi$ | @sec:imgp-radon |
