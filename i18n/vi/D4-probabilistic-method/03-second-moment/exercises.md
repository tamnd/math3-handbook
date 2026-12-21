---
title: Bài tập
source: content/D4-probabilistic-method/03-second-moment/exercises.md
source_hash: "b66e00be"
translator: agent
reviewed_by: ""
---

::: exercise exr:smm-triangle-variance {level=1}
Gọi $T$ là số tam giác trong $G(n, p)$.

1. Với $n = 4$, chứng minh rằng hai tam giác bất kỳ trong 4 tam giác của $K_4$ có chung một cạnh. Tính $\mu$, $\Delta$ và $\operatorname{Var} T$ với $p = 1/2$, với quan hệ “có chung một cạnh”.
2. Làm tương tự với $n = 5$ và $p = 1/2$.
3. So sánh $\operatorname{Var} T$ với cận $\mu + \Delta$ của @prop:smm-variance-indicators trong cả hai trường hợp. Cận của @thm:smm-second-moment có hữu ích ở đây không?
:::

::: exercise exr:smm-fixed-points-small {level=1}
Liệt kê 6 hoán vị của $\{1, 2, 3\}$ cùng với số điểm bất động của chúng. Tính $\mathbb{E} F$, $\mathbb{E}[F^2]$ và $\mathbb{P}(F \ge 1)$, và đối chiếu chúng với @prop:smm-fixed-points và giá trị $1 - D_3/3!$.
:::

::: exercise exr:smm-clique-f100 {level=1}
Cho $n = 100$. Tính $f(k) = \binom{100}{k} 2^{-\binom{k}{2}}$ với $k = 8$, 9 và 10, và tìm $k_0$. Kiểm tra tỉ số của @eq:smm-clique-ratio giữa $f(9)$ và $f(10)$. Mômen bậc nhất nói gì về $\mathbb{P}(\omega(G(100, 1/2)) \ge 10)$?
:::

::: exercise exr:smm-binomial-zero {level=1}
Cho $X$ có phân phối nhị thức $B(100, 0.05)$. Tính các cận của @eq:smm-second-moment và @eq:smm-pz-zero cho $\mathbb{P}(X = 0)$, và so sánh chúng với giá trị thực $0.95^{100}$.
:::

::: exercise exr:smm-zero-bound {level=2}
Cho $X \ge 0$ với $0 < \mathbb{E}[X^2] < \infty$.

1. Viết $X = X \mathbf{1}[X > 0]$, và dùng bất đẳng thức của Cauchy và Schwarz để chứng minh trực tiếp $\mathbb{P}(X > 0) \ge (\mathbb{E} X)^2 / \mathbb{E}[X^2]$.
2. Chứng minh rằng cận này là một đẳng thức khi $X$ chỉ nhận các giá trị 0 và $a > 0$.
3. Suy ra $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\operatorname{Var} X + (\mathbb{E} X)^2)$, và so sánh nó với @eq:smm-second-moment.
:::

::: exercise exr:smm-pz-fourth {level=2}
Cho $a_1, \dots, a_m$ là các số thực không đồng thời bằng 0, và cho $\varepsilon_1, \dots, \varepsilon_m$ là các dấu độc lập, mỗi dấu bằng $+1$ hoặc $-1$ với xác suất $1/2$. Đặt $S = \sum_i \varepsilon_i a_i$ và $s^2 = \sum_i a_i^2$.

1. Chứng minh rằng $\mathbb{E}[S^2] = s^2$ và $\mathbb{E}[S^4] \le 3 s^4$.
2. Áp dụng @thm:smm-paley-zygmund cho $S^2$ và chứng minh rằng $\mathbb{P}(\lvert S \rvert > s/2) \ge 3/16$.
:::

::: exercise exr:smm-two-cycles {level=2}
Gọi $C$ là số chu trình độ dài 2 của một hoán vị ngẫu nhiên đều của $[n]$, với $n \ge 4$.

1. Chứng minh rằng $\mathbb{E} C = 1/2$ và $\mathbb{E}[C (C - 1)] = 1/4$.
2. Dùng @thm:smm-paley-zygmund để chứng minh $\mathbb{P}(C \ge 1) \ge 1/3$. @thm:smm-second-moment cho gì?
:::

::: exercise exr:smm-triangle-threshold {level=2}
Gọi $T$ là số tam giác trong $G(n, p)$. Chứng minh rằng $T = 0$ whp khi $np \to 0$, và $T > 0$ whp khi $np \to \infty$. Chặn $\Delta / \mu^2$ như trong chứng minh của @thm:smm-k4-threshold.
:::

::: exercise exr:smm-lambda-best {level=2}
Trong chứng minh của @thm:smm-subset-sums, để $\lambda > 1$ tự do.

1. Chứng minh rằng $n \ge \bigl( 2^k (1 - 1/\lambda^2) - 1 \bigr) / (\lambda \sqrt{k})$.
2. Chứng minh rằng hàm $(1 - 1/\lambda^2)/\lambda$ đạt cực đại tại $\lambda = \sqrt{3}$, nên lựa chọn trong chứng minh là tốt nhất khi $k$ lớn.
:::

::: exercise exr:smm-subset-sums-search {level=2 compute=true}
Viết một phép tìm kiếm tìm, với $k = 1, \dots, 7$, số $n$ nhỏ nhất sao cho một tập con $k$ phần tử nào đó của $[n]$ có các tổng tập con phân biệt, như trong @alg:smm-subset-sums. In ra một tập với mỗi $k$, và kiểm tra rằng các phần tử lớn nhất là 1, 2, 4, 7, 13, 24 và 44. Có bao nhiêu tập có 5 phần tử với phần tử lớn nhất bằng 13?
:::

::: exercise exr:smm-lean-chebyshev {level=2 lean=true}
Dùng bất đẳng thức Chebyshev của Mathlib, `ProbabilityTheory.meas_ge_le_variance_div_sq`, để chứng minh khẳng định thứ nhất của @thm:smm-second-moment.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsFiniteMeasure μ]
    {X : Ω → ℝ} (hX : MemLp X 2 μ) (hpos : 0 < μ[X]) :
    μ {ω | X ω = 0} ≤ ENNReal.ofReal (variance X μ / (μ[X]) ^ 2) := by
  sorry
```
:::

::: exercise exr:smm-prime-set {level=3}
Cho $P$ là một tập các số nguyên tố sao cho $S(x) = \sum_{p \in P, \, p \le x} 1/p$ dần tới vô cùng, chẳng hạn các số nguyên tố $p \equiv 1 \pmod 4$. Gọi $\omega_P(n)$ là số các số nguyên tố của $P$ chia hết $n$. Chứng minh rằng, với mọi $g(N) \to \infty$, mọi số trong các $n \le N$, trừ $o(N)$ số, thỏa mãn $\lvert \omega_P(n) - S(N) \rvert \le g(N) \sqrt{S(N)}$. Dùng sự kiện $S(N) - S(N^{1/10})$ bị chặn, điều này suy ra từ @eq:smm-mertens.
:::

::: exercise exr:smm-subset-vectors {level=3}
Cho $v_1, \dots, v_k$ là các vectơ trong $\{0, 1, \dots, n\}^d$ có $2^k$ tổng tập con đôi một khác nhau. Điều chỉnh chứng minh của @thm:smm-subset-sums: áp dụng bất đẳng thức Chebyshev cho mỗi tọa độ của một tổng tập con ngẫu nhiên, dùng một hộp đóng, và dùng cận hợp. Chứng minh rằng $2^{k - 1} \le (\sqrt{2d k} \, n + 1)^d$.
:::

::: exercise exr:smm-c4-threshold {level=3}
Gọi $Y$ là số chu trình độ dài 4 trong $G(n, p)$. Chứng minh rằng $n^{-1}$ là ngưỡng cho $Y > 0$. Liệt kê các cách mà hai chu trình độ dài 4 phân biệt có thể có chung cạnh, và chặn phần của $\Delta$ đến từ mỗi cách.
:::

::: exercise exr:smm-clique-p {level=3}
Cho $0 < p < 1$ cố định, và cho $f_p(k) = \binom{n}{k} p^{\binom{k}{2}}$ là số trung bình các clique có $k$ đỉnh trong $G(n, p)$. Gọi $k_0$ là $k$ lớn nhất với $f_p(k) \ge 1$. Điều chỉnh @prop:smm-clique-k0, @lem:smm-clique-variance và @thm:smm-clique-two-point để chứng minh rằng $\omega(G(n, p))$ nhận một trong hai giá trị whp, và $\omega(G(n, p)) / (2 \log_{1/p} n) \to 1$ theo xác suất.
:::

::: exercise exr:smm-longest-run {level=3}
Tung một đồng xu cân đối $n$ lần, và gọi $R_n$ là độ dài của chuỗi mặt ngửa liên tiếp dài nhất. Cho $\varepsilon > 0$.

1. Dùng mômen bậc nhất để chứng minh rằng $R_n \le (1 + \varepsilon) \log_2 n$ whp.
2. Đặt $k = \lfloor (1 - \varepsilon) \log_2 n \rfloor$. Đếm các vị trí $i$ mà một mặt sấp tại $i$ được theo sau bởi $k$ mặt ngửa. Dùng mômen bậc hai để chứng minh rằng $R_n \ge k$ whp.
:::

::: exercise exr:smm-normal-order {level=4 source=turan1934}
Chứng minh cận của Turán
$$ \sum_{n \le N} \bigl( \omega(n) - \ln \ln N \bigr)^2 = O(N \ln \ln N) $$
với mọi $N \ge 3$, với tổng lấy trên mọi số nguyên tố $p \le N$ và không cắt tại $N^{1/10}$. Khai triển bình phương. Chặn trên $\sum_{n \le N} \omega(n)^2$ bằng một tổng kép trên các số nguyên tố, chặn dưới $\sum_{n \le N} \omega(n)$, và dùng @eq:smm-mertens ở dạng yếu.
:::

::: exercise exr:smm-clique-k0 {level=4 source=bollobaserdos1976}
Đặt $d(n) = 2 \log_2 n - 2 \log_2 \log_2 n + 2 \log_2 (e/2) + 1$. Chứng minh rằng $f(d(n) + \varepsilon) \to 0$ và $f(d(n) - \varepsilon) \to \infty$ với mọi $\varepsilon > 0$ cố định, trong đó $f$ được mở rộng cho các đối số thực bằng hàm Gamma. Suy ra $k_0 = \lfloor d(n) + o(1) \rfloor$, và kiểm tra điều này với $n = 100$, 200, 1000 và $10^6$.
:::
