---
title: "Tính trị riêng của các toán tử bị nhiễu loạn"
source: content/N12-spectral-theory/07-perturbation-theory/09-krel-computing.md
source_hash: "0f233a38"
translator: agent
reviewed_by: ""
---

Trong cơ sở Hermite $g_n$ của @ex:sadj-oscillator, $x = (a + a^*)/\sqrt2$ với $a g_n = \sqrt n \, g_{n-1}$, nên $x$ là ma trận ba đường chéo với $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$. Khi đó $x^2 g_i$ nằm trong không gian sinh bởi $g_{i-2}, \ldots, g_{i+2}$ và $x^4 g_i$ nằm trong không gian sinh bởi $g_{i-4}, \ldots, g_{i+4}$. Vậy các khối $n \times n$ của những lũy thừa của ma trận $(n + 4) \times (n + 4)$ của $x$ là chính xác. Vì $-\frac{d^2}{dx^2} = H_{osc} - x^2$ và $H_{osc} g_i = (2i + 1) g_i$, ta suy ra ma trận của $-\frac{d^2}{dx^2} + c_2 x^2 + c_4 x^4$.

::: algorithm alg:krel-hermite-matrix (Dao động tử phi điều hòa trong cơ sở Hermite)
1. đầu vào: cỡ $n$ và các hệ số $c_2$, $c_4$
2. gọi $X$ là ma trận $(n + 4) \times (n + 4)$ với $X_{m-1, m} = X_{m, m-1} = \sqrt{m/2}$, và đặt $X_2 = X X$, $X_4 = X_2 X_2$
3. đặt $h_{ij} = (c_2 - 1) (X_2)_{ij} + c_4 (X_4)_{ij} + (2i + 1) \delta_{ij}$ với $0 \le i, j < n$
4. trả về các trị riêng của $h$, được tính bằng phương pháp Jacobi tuần hoàn
:::

```go file=examples/N12/perturbation/perturbation.go region=hermite-matrix
x := XMatrix(n + 4)
x2 := mul(x, x)
x4 := mul(x2, x2)
h := make([][]float64, n)
for i := range h {
    h[i] = make([]float64, n)
    for j := range h[i] {
        h[i][j] = (c2-1)*x2[i][j] + c4*x4[i][j]
    }
    h[i][i] += float64(2*i + 1)
}
```

Trị riêng nhỏ nhất của $h$ là giá trị nhỏ nhất của dạng trên các vectơ đơn vị của không gian sinh bởi $g_0, \ldots, g_{n-1}$. Vậy nó là một cận trên của năng lượng trạng thái cơ bản, và nó không tăng khi $n$ tăng. Thêm một hàm lẻ $g_{2j+1}$ không làm thay đổi gì, vì ma trận tách thành khối chẵn và khối lẻ.

| $n$ | $-\frac{d^2}{dx^2} + x^2 + x^4$ | $-\frac{d^2}{dx^2} + x^4$ |
| --- | --- | --- |
| $4$ | $1.412602834411$ | $1.071091654200$ |
| $8$ | $1.394907011271$ | $1.065027659535$ |
| $12$ | $1.392566045772$ | $1.060452950654$ |
| $16$ | $1.392355491642$ | $1.060387843121$ |
| $20$ | $1.392353919521$ | $1.060365527703$ |
| $60$ | $1.392351641530$ | $1.060362090484$ |

Tính trung bình, cả hai sai số giảm với tốc độ gần như nhau: cứ thêm bốn hay năm hàm cơ sở thì sai số giảm $10$ lần (@fig:krel-x4).

::: figure fig:krel-x4 {fig=n12-krel-x4 width=0.95}
(a) Trị riêng nhỏ nhất của ma trận $n \times n$ trong @alg:krel-hermite-matrix với $-\frac{d^2}{dx^2} + x^4$ theo $n$, giảm tới $1.0603620905$ (đường đứt nét). (b) Sai số của nó theo $n$ trên thang lôgarit, cùng với sai số với $-\frac{d^2}{dx^2} + x^2 + x^4$.
:::

## Chuỗi

Viết trạng thái cơ bản của $H(\beta)$ dưới dạng $e^{-x^2/2} \sum_k \beta^k P_k$ với $P_0 = 1$. Vì $H(\beta) (e^{-x^2/2} P) = e^{-x^2/2} (L P + P + \beta x^4 P)$ với $L = -\frac{d^2}{dx^2} + 2x \frac{d}{dx}$, các số hạng bậc $\beta^k$ cho
$$ L P_k = \sum_{j=1}^{k} E_j P_{k-j} - x^4 P_{k-1} , \qquad L x^{2m} = 4m \, x^{2m} - 2m(2m - 1) \, x^{2m-2} . $$ {#eq:krel-bender-wu-recursion}
$P_k$ là đa thức chẵn bậc $4k$, và ta chọn nó không có số hạng tự do. Với $P_k = \sum_{m=1}^{2k} c_m x^{2m}$ và vế phải $\sum_m r_m x^{2m} + E_k$, hệ số của $x^{2m}$ cho $4m \, c_m - (2m + 2)(2m + 1) c_{m+1} = r_m$, được giải từ $m = 2k$ trở xuống, và số hạng tự do cho $E_k = -2 c_1 - r_0$.

::: algorithm alg:krel-bender-wu (Công thức truy hồi Bender-Wu)
1. đầu vào: bậc $K$
2. đặt $P_0 = 1$ và $E_0 = 1$
3. với $k = 1, \ldots, K$: lập các hệ số $r_m$ của $\sum_{j=1}^{k-1} E_j P_{k-j} - x^4 P_{k-1}$; đặt $c_{2k+1} = 0$ và $c_m = (r_m + (2m + 2)(2m + 1) c_{m+1}) / (4m)$ với $m = 2k, \ldots, 1$; đặt $E_k = -2 c_1 - r_0$ và $P_k = \sum_m c_m x^{2m}$
4. trả về $E_0, \ldots, E_K$, dưới dạng các số hữu tỉ chính xác
:::

```go file=examples/N12/perturbation/perturbation.go region=bender-wu
for m, c := range p[order-1] {
    rhs[m+2].Sub(rhs[m+2], c)
}
// E_order times P_0 is the unknown part; the other terms are known.
for j := 1; j < order; j++ {
    for m, c := range p[order-j] {
        rhs[m].Add(rhs[m], new(big.Rat).Mul(e[j], c))
    }
}
c := make([]*big.Rat, top+2)
for m := range c {
    c[m] = new(big.Rat)
}
for m := top; m >= 1; m-- {
    v := new(big.Rat).Mul(big.NewRat(int64((2*m+2)*(2*m+1)), 1), c[m+1])
    v.Add(v, rhs[m])
    c[m].Quo(v, big.NewRat(int64(4*m), 1))
}
// The constant term: -2 c_1 = rhs_0 + E_order.
eo := new(big.Rat).Mul(big.NewRat(-2, 1), c[1])
eo.Sub(eo, rhs[0])
e = append(e, eo)
p = append(p, c[:top+1])
```

Kết quả bắt đầu bằng $1, \frac34, -\frac{21}{16}, \frac{333}{64}, -\frac{30885}{1024}, \frac{916731}{4096}$, như trong @eq:krel-anharmonic-series. Các tổng riêng so với $E(\beta)$ chính xác tính từ $80$ hàm Hermite:

| bậc | $\beta = 0.01$ | $\beta = 0.1$ | $\beta = 1$ |
| --- | --- | --- | --- |
| $1$ | $1.0075$ | $1.075$ | $1.75$ |
| $2$ | $1.00736875$ | $1.061875$ | $0.4375$ |
| $3$ | $1.00737395313$ | $1.067078125$ | $5.640625$ |
| $4$ | $1.00737365151$ | $1.06406201172$ | $-24.5205078125$ |
| $6$ | $1.0073736719$ | $1.06430066159$ | $-1800.17$ |
| $8$ | $1.00737367208$ | $1.06392147877$ | $-226712.26$ |
| $10$ | $1.00737367208$ | $1.06239645755$ | $-44781121.4$ |
| chính xác | $1.00737367208$ | $1.06528550954$ | $1.39235164153$ |
