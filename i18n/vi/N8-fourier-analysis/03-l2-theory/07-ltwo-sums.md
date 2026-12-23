---
title: "Đa thức Bernoulli và các giá trị zeta tại số chẵn"
source: content/N8-fourier-analysis/03-l2-theory/07-ltwo-sums.md
source_hash: "6efd68d4"
translator: agent
reviewed_by: ""
---

Đẳng thức Parseval đã cho $\zeta(2)$ ở Mục 3.1 và $\zeta(4)$ ở @cor:ltwo-zeta-four. Mỗi bước cần một hàm mới. Một họ đa thức cho tất cả các giá trị $\zeta(2k)$ cùng một lúc, thông qua một chuỗi Fourier hội tụ từng điểm.

Các đa thức Bernoulli được định nghĩa bởi $B_0(x) = 1$ và, với $k \ge 1$,
$$ B_k'(x) = k B_{k-1}(x) , \qquad \int_0^1 B_k(x) \, dx = 0 . $$ {#eq:ltwo-bernoulli-polynomials}
Đạo hàm xác định $B_k$ sai khác một hằng số, và tích phân xác định hằng số đó. Bốn đa thức đầu tiên là
$$ B_1(x) = x - \tfrac12 , \quad B_2(x) = x^2 - x + \tfrac16 , \quad B_3(x) = x^3 - \tfrac32 x^2 + \tfrac12 x , \quad B_4(x) = x^4 - 2x^3 + x^2 - \tfrac{1}{30} . $$
Với $k \ge 2$, $B_k(1) - B_k(0) = k \int_0^1 B_{k-1} = 0$. Hàm $z e^{xz} / (e^z - 1)$ có khai triển $\sum_k B_k(x) z^k / k!$. Đạo hàm theo $x$ của nó bằng $z$ nhân với chính nó, và tích phân của nó trên $[0, 1]$ bằng $1$, nên các hệ số của nó thỏa mãn @eq:ltwo-bernoulli-polynomials. Tại $x = 0$, nó là chuỗi của @prop:laur-bernoulli. Vậy $B_k(0)$ là số Bernoulli $B_k$.

::: proposition prop:ltwo-bernoulli (Chuỗi Fourier của các đa thức Bernoulli)
Cho $k \ge 1$, và gọi $g_k$ là hàm tuần hoàn chu kỳ $2\pi$ với $g_k(\theta) = B_k(\theta / 2\pi)$ khi $0 \le \theta < 2\pi$. Khi đó $\hat g_k(0) = 0$ và
$$ \hat g_k(n) = -\frac{k!}{(2\pi i n)^k} \qquad (n \ne 0) . $$
Với $k \ge 2$ và $0 \le x \le 1$, chuỗi
$$ B_k(x) = -\frac{k!}{(2\pi i)^k} \sum_{n \ne 0} \frac{e^{2\pi i n x}}{n^k} $$ {#eq:ltwo-bernoulli-series}
hội tụ tuyệt đối và đều.
:::

::: proof
Đổi biến $\theta = 2\pi x$, ta được $\hat g_k(n) = \int_0^1 B_k(x) e^{-2\pi i n x} \, dx$, và $\hat g_k(0) = 0$ theo @eq:ltwo-bernoulli-polynomials. Cho $n \ne 0$ và lấy tích phân từng phần:
$$ \hat g_k(n) = \Big[ \frac{B_k(x) e^{-2\pi i n x}}{-2\pi i n} \Big]_0^1 + \frac{k}{2\pi i n} \, \hat g_{k-1}(n) . $$
Với $k = 1$, biểu thức trong ngoặc vuông bằng $\frac{-1}{2\pi i n}$ và $\hat g_0(n) = 0$, nên $\hat g_1(n) = -\frac{1}{2\pi i n}$. Với $k \ge 2$, biểu thức trong ngoặc vuông bằng không vì $B_k(1) = B_k(0)$, và $\hat g_k(n) = \frac{k}{2\pi i n} \hat g_{k-1}(n)$. Quy nạp cho công thức. Với $k \ge 2$, $g_k$ liên tục và $\sum_n |\hat g_k(n)| < \infty$, nên @thm:fser-absolute-convergence cho @eq:ltwo-bernoulli-series.
:::

::: lean prop:ltwo-bernoulli
:::

Đặt $x = 0$ trong @eq:ltwo-bernoulli-series. Với $k \ge 3$ lẻ, các số hạng $n$ và $-n$ triệt tiêu nhau, nên $B_k = 0$, như trong phần 3 của @prop:laur-bernoulli. Với $k = 2m$, $(2\pi i n)^{2m} = (-1)^m (2\pi n)^{2m}$, và các số hạng $\pm n$ bằng nhau. Vậy
$$ B_{2m} = (-1)^{m+1} \frac{2 \, (2m)!}{(2\pi)^{2m}} \, \zeta(2m) , \qquad \zeta(2m) = (-1)^{m+1} \frac{2^{2m-1} \pi^{2m}}{(2m)!} \, B_{2m} . $$
Đây là @eq:gz-zeta-even, mà N5 đã thu được từ khai triển phân thức đơn giản của $\pi \cot \pi z$. Ở đó, @prop:gz-zeta-bernoulli còn cho các giá trị $\zeta(-n) = (-1)^n B_{n+1} / (n+1)$. Ở đây, các giá trị tại số chẵn đến từ chuỗi Fourier của một đa thức. @fig:ltwo-bernoulli cho thấy các hàm $g_k$. Với $k \ge 2$, chúng liên tục và có các hệ số nhỏ, còn $g_1$ là một sóng răng cưa có một bước nhảy.

::: figure fig:ltwo-bernoulli {fig=n8-ltwo-bernoulli width=0.8}
Các hàm Bernoulli tuần hoàn chu kỳ $2\pi$, ký hiệu là $g_k$, bằng $B_k(\theta / 2\pi)$ trên $[0, 2\pi)$, với $k = 1, 2, 3, 4$, trên $[-2\pi, 2\pi]$. Hàm $g_1$ nhảy một bước bằng $1$ tại các bội của $2\pi$. Các hàm còn lại liên tục, và $g_2(0) = \frac16$ và $g_4(0) = -\frac{1}{30}$ chính là $\frac{\zeta(2)}{\pi^2}$ và $-\frac{3 \zeta(4)}{\pi^4}$.
:::

Công thức trở thành phép tính chính xác với các số hữu tỉ, và chỉ một phép nhân với một lũy thừa của $\pi$ ở cuối.

::: algorithm alg:ltwo-zeta (Các giá trị zeta tại số chẵn từ các số Bernoulli)
1. đầu vào: $k \ge 1$
2. tính $B_0, \dots, B_{2k}$ dưới dạng phân số chính xác từ $B_0 = 1$ và $\sum_{j=0}^{m} \binom{m+1}{j} B_j = 0$ với $m \ge 1$
3. trả về $(-1)^{k+1} 2^{2k-1} \pi^{2k} B_{2k} / (2k)!$
:::

```go file=examples/N8/parseval/parseval.go region=bernoulli
B := make([]*big.Rat, n+1)
B[0] = big.NewRat(1, 1)
for m := 1; m <= n; m++ {
    // binom(m+1, m) B_m = -sum_{j<m} binom(m+1, j) B_j, and binom(m+1, m) = m+1
    s := new(big.Rat)
    for j := 0; j < m; j++ {
        b := new(big.Rat).SetInt(new(big.Int).Binomial(int64(m+1), int64(j)))
        s.Add(s, b.Mul(b, B[j]))
    }
    B[m] = s.Quo(s.Neg(s), big.NewRat(int64(m+1), 1))
}
```

Thuật toán trả về $B_6 = \frac{1}{42}$ và $B_8 = -\frac{1}{30}$, rồi $\zeta(2) = 1.6449341$, $\zeta(4) = 1.0823232$, $\zeta(6) = \frac{\pi^6}{945} = 1.0173431$ và $\zeta(8) = \frac{\pi^8}{9450}$. Các tổng trực tiếp hội tụ chậm. Theo tiêu chuẩn tích phân (@eq:tech-tail-bounds), phần đuôi $\frac{\pi^2}{6} - \sum_{n \le N} \frac{1}{n^2}$ nằm giữa $\frac{1}{N+1}$ và $\frac{1}{N}$. Tại $N = 10$, nó bằng $0.0952$, như trong @fig:res-basel. N5 đã tìm $\zeta(2)$ bằng thặng dư (@prop:res-basel), và cả $\sum_n \frac{1}{1 + n^2} = \pi \coth \pi \approx 3.1533$ (@eq:res-sum-b với $b = 1$). Chương 7 tìm lại tổng này bằng công thức tổng Poisson.

::: check chk:ltwo-sums
1. Tính $\zeta(6)$ từ $B_6 = \frac{1}{42}$.
2. Vì sao chứng minh của @eq:ltwo-bernoulli-series cần $k \ge 2$? Chuỗi Fourier của $g_1$ cho gì tại $x = 0$?
3. Đặt $x = \frac12$ và $k = 2$ trong @eq:ltwo-bernoulli-series để tìm $\sum_{n \ge 1} \frac{(-1)^n}{n^2}$.
:::
