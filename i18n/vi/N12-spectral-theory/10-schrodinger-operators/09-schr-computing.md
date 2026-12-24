---
title: "Tính các trị riêng của toán tử xuyên tâm"
source: content/N12-spectral-theory/10-schrodinger-operators/09-schr-computing.md
source_hash: "7e44f376"
translator: agent
reviewed_by: ""
---

Theo @thm:schr-hydrogen, các trị riêng của $\tau_\ell$ với $v(r) = -1/r$ là $-1/(4n^2)$ với $n \ge \ell + 1$. Ta kiểm tra điều này bằng tính toán. Cắt ngắn $(0, \infty)$ còn $(0, R)$, đặt $u(0) = u(R) = 0$, và thay $-u''$ tại $r_j = jh$ bằng tỉ sai phân $(2u_j - u_{j-1} - u_{j+1})/h^2$. Ta được một ma trận đối xứng ba đường chéo, và phép đếm Sturm của @sec:essp-computing tìm ra các trị riêng của nó.

::: algorithm alg:schr-radial-eigen (Các trị riêng xuyên tâm của hiđrô)
1. đầu vào: $\ell \ge 0$, bước $h$, độ dài $R$ và chỉ số $k \ge 0$
2. đặt $N = R/h - 1$, $r_j = jh$, $a_j = 2/h^2 + \ell(\ell + 1)/r_j^2 - 1/r_j$ với $j = 1, \ldots, N$, và $b = -1/h^2$
3. tìm trị riêng số $k$ của ma trận ba đường chéo có đường chéo $a_j$ và các phần tử $b$ bằng @alg:essp-box-eigenvalues
4. trả về nó làm giá trị gần đúng của $-1/(4(k + \ell + 1)^2)$
:::

```go file=examples/N12/schrodinger/schrodinger.go region=radial
for j := range d {
    r := float64(j+1) * h
    d[j] = 2/(h*h) + c/(r*r) - 1/r
}
```

Với $h = 0.01$ và $R = 200$:

| $n$ | $-1/(4n^2)$ | $\ell = 0$ | $\ell = 1$ | $\ell = 2$ |
| --- | --- | --- | --- | --- |
| $1$ | $-0.2500000000$ | $-0.2499984375$ | | |
| $2$ | $-0.0625000000$ | $-0.0624999023$ | $-0.0625000326$ | |
| $3$ | $-0.0277777778$ | $-0.0277777585$ | $-0.0277777928$ | $-0.0277777791$ |
| $4$ | $-0.0156250000$ | $-0.0156249939$ | $-0.0156250077$ | $-0.0156250012$ |

Mức $n$ xuất hiện trong cột $\ell$ với mọi $\ell < n$, đúng như định lý khẳng định. Các giá trị trong cùng một hàng khớp với nhau tới $2 \cdot 10^{-7}$ và khớp với $-1/(4n^2)$ tới $2 \cdot 10^{-6}$. Với $\ell = 0$, sai số giảm theo cỡ $h^2$, và nó khớp với $h^2/(64 n^4)$ tới ba chữ số (@fig:schr-computing). Với $n$ lớn hơn, hàm riêng, có cỡ $r^n e^{-r/(2n)}$, không nhỏ tại $r = 200$, và bức tường tại $R$ làm trị riêng tăng lên (@exr:schr-compute-radial).

::: figure fig:schr-computing {fig=n12-schr-computing width=0.95}
Sai số của trị riêng sai phân hữu hạn theo bước $h$, với $\ell = 0$, $R = 200$ và $n = 1, 2, 3$, trên các thang lôgarit, với $h = 0.2, 0.1, 0.05, 0.025, 0.0125$. Các đường chấm là $h^2/(64 n^4)$.
:::

Các hàm Hermite của @eq:schr-hermite có chứa $2^n n!$ và các đa thức với hệ số lớn. Một hệ thức truy hồi tránh được cả hai. Vì $x = (a + a^*)/\sqrt 2$ trên $\mathcal{S}(\mathbb{R})$ nên @prop:schr-ladder cho $x \varphi_k = (\sqrt{k} \, \varphi_{k-1} + \sqrt{k + 1} \, \varphi_{k+1})/\sqrt 2$.

::: algorithm alg:schr-hermite (Các hàm Hermite bằng truy hồi)
1. đầu vào: $n \ge 0$ và một điểm $x$
2. đặt $\varphi_0 = \pi^{-1/4} e^{-x^2/2}$
3. với $k = 0, \ldots, n - 1$, đặt $\varphi_{k+1} = (\sqrt 2 \, x \varphi_k - \sqrt k \, \varphi_{k-1}) / \sqrt{k + 1}$, với $\varphi_{-1} = 0$
4. trả về $\varphi_0(x), \ldots, \varphi_n(x)$
:::

```go file=examples/N12/schrodinger/schrodinger.go region=hermite
for k := 0; k < n; k++ {
    next := math.Sqrt2 * x * p[k]
    if k > 0 {
        next -= math.Sqrt(float64(k)) * p[k-1]
    }
    p[k+1] = next / math.Sqrt(float64(k+1))
}
```

Phép kiểm thử của gói chương trình lấy tổng $\varphi_m \varphi_n$ bằng một tổng Riemann với bước $0.01$ trên $[-14, 14]$, và tìm được ma trận đơn vị với $m, n \le 30$, với độ chính xác $10^{-12}$. Tổng này chính xác như vậy vì các hàm dưới dấu tích phân trơn và rất nhỏ ở hai đầu.

::: check chk:schr-computing
1. Vì sao $R$ phải tăng theo cỡ $n^2$ để tính mức $n$ với một độ chính xác cố định?
2. Tính $\varphi_1(1)$ và $\varphi_2(1)$ bằng @alg:schr-hermite, và so sánh với @ex:schr-first-hermite.
:::
