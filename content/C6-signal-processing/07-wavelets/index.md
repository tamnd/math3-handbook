---
title: "Wavelets and multiresolution analysis"
---

A record has $1024$ samples. The first $341$ are $0$ and the others are $1$. One number describes it, the place of the jump. But all $1024$ values of its discrete Fourier transform are different from $0$, and the $11$ largest values miss $14$ percent of the record in norm. Which basis can describe a signal with a jump by few numbers?

The idea is a picture of the signal at several scales. We replace each pair of neighbors by its average and write down the difference. Then we do the same with the averages, and so on (@fig:wvlt-haar). Where the signal is constant the differences are $0$. The record with one jump has $10$ nonzero differences and one average, so $11$ numbers give it exactly.

::: figure fig:wvlt-haar {fig=c6-wvlt-haar width=0.95}
The block signal $(3, 5, 4, 8, 13, 11, 7, 5)$ (top left) and its averages over $2$, $4$ and $8$ samples (left, going down). Right: half the difference of the two neighbors that each average replaces. The averages of one row and the differences beside them give back the row above.
:::

Averages and differences make steps, and steps are a rough tool for a smooth signal. This chapter replaces them by better functions. A filter with a few taps takes the place of the average, and a second filter takes the place of the difference. We find out which filters give an orthonormal basis of $L^2(\mathbb{R})$, and we construct the famous ones of Daubechies. From four taps on their functions are continuous. They vanish outside a bounded interval, and the wavelets are orthogonal to all polynomials of low degree, as the Haar wavelet is to constants.

## Goals

After this chapter you can:

- compute the Haar transform of a record and read its jumps from it;
- define a multiresolution analysis and find the filter of its scaling function;
- build an orthonormal wavelet basis from a filter, and prove that it is one;
- transform a record in linear time, and get it back;
- decide when a filter with finitely many taps gives a scaling function, and draw the function;
- bound the wavelet coefficients of a smooth function, and prove Daubechies's theorem on the shortest filters;
- transform integers to integers by lifting, and transform an image.

## Prerequisites

From N8 you need the Fourier transform with its rules (@prop:ftr-rules, @prop:ftr-derivative), Plancherel's theorem (@thm:plch-plancherel), and the uniqueness of Fourier coefficients (@thm:fser-uniqueness). From N7 you need complete orthonormal systems (@thm:hilb-parseval) and the Haar system on $[0, 1]$ (@prop:hilb-haar-complete). From N6 you need Fatou's lemma and dominated convergence (@thm:mct-fatou, @thm:mct-dominated), and from N3 the Hölder condition (@def:mcont-holder). From this volume you need the transform of a sequence (@def:ltis-frequency-response), the change of the sampling rate (@def:smpl-resampling), and the theorem of Fejér and Riesz (@thm:ztrf-fejer-riesz).

As before, $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \xi} \, dx$ for a function and $\hat h(\omega) = \sum_n h[n] \, e^{-in\omega}$ for a sequence, and $\langle f, g \rangle = \int \overline{f} g$. For a function $f$ on $\mathbb{R}$ and integers $j$, $k$ we write
$$ f_{j, k}(x) = 2^{j/2} f(2^j x - k) . $$ {#eq:wvlt-jk}
The factor $2^{j/2}$ keeps the norm. A large $j$ means a fine scale: if $f$ lives on $[0, 1]$, then $f_{j, k}$ lives on $[k 2^{-j}, (k + 1) 2^{-j}]$.
