---
title: Compressing a picture
---

A gray picture of $m \times n$ pixels is an $m \times n$ matrix of numbers from 0 (black) to 255 (white). This section compresses one with the SVD and measures what the theorem of Eckart and Young promises.

The test picture is a $128 \times 128$ drawing of a house, a tree and the sun over a striped field. It is made by a formula, so that you can rebuild it without any download. The rows run from top to bottom, and $i$ and $j$ count from 0. The sky gets darker downward, the field rises in a soft hill, and each later rule paints over the earlier ones:

```go file=examples/A1/svd/svd_test.go region=pixel
v := 150 + 70*i/90 // sky
if (i-26)*(i-26)+(j-98)*(j-98) <= 13*13 {
    v = 250 // sun
}
if h := 88 - j*(127-j)/512; i >= h { // field
    v = 70 + (i-h)/2
    if (i/3)%2 == 0 {
        v += 18
    }
}
if 60 <= i && i < 100 && 14 <= j && j < 56 {
    v = 205 // wall
}
if 34 <= i && i < 60 && abs(2*j-69) <= 2*(i-34)+4 {
    v = 55 // roof
}
if 76 <= i && i < 100 && 28 <= j && j < 38 {
    v = 35 // door
}
if 68 <= i && i < 80 && 42 <= j && j < 51 {
    v = 120 // window
}
if 74 <= i && i < 104 && 98 <= j && j < 104 {
    v = 45 // trunk
}
if (i-62)*(i-62)+(j-101)*(j-101) <= 17*17 { // crown
    v = 75
    if (i*7+j*3)%5 == 0 {
        v += 30
    }
}
return float64(v)
```

The package stores the picture in the file `testdata/picture.pgm`, in the binary PGM format. A PGM file is a short text header `P5`, the width, the height and the largest value 255, followed by one byte per pixel, row by row. The functions `ReadPGM` and `WritePGM` of `compress.go` read and write it, and many image viewers show it.

The rank-$k$ approximation is the partial sum $A_k$ of @thm:eckart-young. It needs only the first $k$ columns of $U$ and $V$ and the first $k$ singular values:

```go file=examples/A1/svd/compress.go region=compress
m, n := len(u), len(v)
b := zeros(m, n)
for t := 0; t < k && t < len(sigma); t++ {
    for i := 0; i < m; i++ { // add σ_t u_t v_t^T, one row at a time
        c := sigma[t] * u[i][t]
        for j := 0; j < n; j++ {
            b[i][j] += c * v[j][t]
        }
    }
}
return b
```

The test computes the SVD of the picture, the approximations for $k = 1, 5, 20, 50$ and their errors in both norms. It also checks the spectral part of @thm:eckart-young: the spectral norm of $A - A_k$, computed by a second SVD, must equal $\sigma_{k+1}$.

```go file=examples/A1/svd/svd_test.go region=picture
u, sigma, v, sweeps := SVD(a)
rank := 0
for _, s := range sigma {
    if s > 1e-10*sigma[0] {
        rank++
    }
}
total := 0.0 // the squared Frobenius norm of a
for _, s := range sigma {
    total += s * s
}
t.Logf("%d sweeps, rank %d, sigma1 = %.1f", sweeps, rank, sigma[0])
for _, k := range []int{1, 5, 20, 50} {
    b := Compress(u, sigma, v, k)
    e := zeros(128, 128) // the error a - b
    frob := 0.0
    for i := range a {
        for j := range a[i] {
            e[i][j] = a[i][j] - b[i][j]
            frob += e[i][j] * e[i][j]
        }
    }
    _, se, _, _ := SVD(e) // se[0] is the spectral norm of the error
    t.Logf("k = %2d: spectral %.4f, Frobenius %.4f, numbers stored %5d",
        k, se[0]/sigma[0], math.Sqrt(frob/total), k*(128+128+1))
    // Eckart-Young: the spectral error is sigma_{k+1}.
    if !near(se[0], sigma[k], 1e-9*sigma[0]) {
        t.Fatalf("k = %d: error %g, sigma_{k+1} = %g", k, se[0], sigma[k])
    }
}
```

The run takes 13 sweeps and finds the rank 66: the picture has many repeated rows and columns, in the sky and in the stripes, and so it has less than full rank. The largest singular value is $\sigma_1 = 18710.6$, close to $\lVert A \rVert_F = 19429.1$, because the first piece carries the average brightness: $\sigma_1^2$ is 93% of $\lVert A \rVert_F^2$. The output, with the storage of $A_k$ as $k(m + n + 1)$ numbers:

| $k$ | spectral error $\sigma_{k+1}/\sigma_1$ | Frobenius error | numbers stored | share of $128^2$ |
|---|---|---|---|---|
| 1 | 0.1628 | 0.2694 | 257 | 1.6% |
| 5 | 0.0534 | 0.1053 | 1285 | 7.8% |
| 20 | 0.0129 | 0.0421 | 5140 | 31.4% |
| 50 | 0.0034 | 0.0069 | 12850 | 78.4% |

@fig:compression-ranks shows the pictures. With $k = 1$ only the brightness pattern of rows and columns survives, a sum of one product $\mathbf{u}_1\mathbf{v}_1^{\mathsf T}$. With $k = 5$ the house and the sun appear, with stripes of error along their edges. With $k = 20$ the picture is close to the original. The error that remains sits at the round edges of the sun and the tree, which a few rows and columns do not describe well. All entries are clipped to the range 0 to 255 before drawing, as @pit:low-rank-entries asks.

::: figure fig:compression-ranks {fig=a1-compression-ranks width=1.0}
The test picture (left) and its best approximations $A_k$ of rank $k = 1, 5, 20, 50$. The relative spectral errors are $0.163$, $0.053$, $0.013$ and $0.003$. A picture of rank 20 stores 5140 numbers in place of 16384.
:::

Why do pictures compress well? @fig:singular-value-decay compares the singular values of the picture with those of a $128 \times 128$ matrix of random gray values. The singular values of the picture keep falling: $\sigma_{21}$ is 1.3% of $\sigma_1$, because neighbouring rows of a picture are similar. For the noise, $\sigma_2$ is about 10% of $\sigma_1$, which carries the average gray, and after that the values fall slowly: $\sigma_{51}$ is still half of $\sigma_2$. No small set of pieces describes noise, so no approximation of low rank is good for it.

::: figure fig:singular-value-decay {fig=a1-singular-value-decay width=0.7}
The singular values $\sigma_k/\sigma_1$ on a logarithmic scale, for the test picture and for a $128 \times 128$ matrix of random values from 0 to 255, labelled noise. The picture has rank 66, so its curve stops there. The noise has full rank, and its values decrease slowly.
:::

::: remark rem:jpeg
The JPEG format does not use the SVD. It cuts the picture into blocks of $8 \times 8$ pixels and writes each block in a fixed basis of cosines, the subject of the volume on Fourier analysis. A fixed basis needs no storage, while the vectors $\mathbf{u}_i$ and $\mathbf{v}_i$ of the SVD must be stored with the picture. The SVD gives the best basis for one matrix; it is the tool of choice when the data have no fixed structure, as in the next chapter.
:::

For large matrices even one SVD is expensive, about $mn^2$ operations. Randomized methods find the first $k$ singular values and vectors with about $mnk$ operations. They multiply $A$ by a few random vectors, and the products lie mostly in the span of the first left singular vectors [@halko2011]. @exr:svd-randomized tries this with the function `Randomized` of the package.

::: check chk:svd-picture
1. A $128 \times 128$ picture has the full rank 128. How many numbers does $A_{10}$ store, and what fraction of the picture is that?
2. A picture is the same in every row. What is its rank, and how good is $A_1$?
3. Why does $\sigma_1$ carry most of $\lVert A \rVert_F$ for a picture whose gray values are all between 35 and 250?
:::
