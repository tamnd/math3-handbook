---
title: "Bài tập"
source: content/D9-boolean-functions/06-hypercontractivity/exercises.md
source_hash: "f790f4c4"
translator: agent
reviewed_by: ""
---

::: exercise exr:hypc-one-bit {level=1}
Cho $f = a + b x$ trên một bit. Chỉ ra rằng $\mathbb{E}[f^4] = a^4 + 6 a^2 b^2 + b^4$ và $\mathbb{E}[f^4] \le 2 \, \mathbb{E}[f^2]^2$, với dấu bằng khi và chỉ khi $\lvert a \rvert = \lvert b \rvert$. So sánh với hằng số $9$ của @lem:hypc-bonami khi $k = 1$.
:::

::: exercise exr:hypc-degree-zero {level=1}
Kiểm tra @lem:hypc-bonami với $k = 0$. Sau đó theo dõi chứng minh của nó với $n = 1$ và $f = a + b x$. $g$, $h$, $G$ và $H$ là gì? Ở đây, những bất đẳng thức nào của chứng minh trở thành đẳng thức, và những bất đẳng thức nào là ngặt?
:::

::: exercise exr:hypc-largest-rho {level=1}
Theo @thm:hypc-main, giá trị $\rho$ lớn nhất sao cho $\lVert T_\rho f \rVert_6 \le \lVert f \rVert_2$ với mọi $f$ là bao nhiêu? Và sao cho $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_{4/3}$? Với $\rho = \frac{1}{2}$ và $p = 2$, định lý cho phép những $q$ nào?
:::

::: exercise exr:hypc-indicator-norm {level=1}
Cho $A \subseteq \{-1, 1\}^n$ với $\alpha = \mu(A) > 0$. Chỉ ra rằng $\lVert 1_A \rVert_p = \alpha^{1/p}$ với $1 \le p < \infty$, và số này tăng theo $p$ khi $\alpha < 1$, như @prop:lsp-inclusions nói.
:::

::: exercise exr:hypc-point-noise {level=1}
Cho $a \in \{-1, 1\}^n$ và $f = 2^n 1_{\{a\}}$. Chỉ ra rằng $T_\rho f(x) = (1 + \rho)^{n - d} (1 - \rho)^d$, trong đó $d$ là số các $i$ với $x_i \ne a_i$. Chỉ ra rằng $\lVert T_\rho f \rVert_4 \le \lVert f \rVert_2$ đúng khi và chỉ khi $\rho^4 + 6 \rho^2 \le 3$. Tìm $\rho \ge 0$ lớn nhất như vậy, và so sánh nó với $1/\sqrt{3}$.
:::

::: exercise exr:hypc-real-fkn {level=1}
Cho $f = (x_1 + x_2)/\sqrt{2}$. Chỉ ra rằng $W^1[f] = 1$ và $\Pr[f(x) \ne s x_i] = 1$ với mỗi $i$ và mỗi dấu $s$. Những bước nào của chứng minh của @thm:hypc-fkn không còn đúng với $f$ này?
:::

::: exercise exr:hypc-sixth {level=2}
Chỉ ra rằng $\mathbb{E}[f^6] \le 125^k \, \mathbb{E}[f^2]^3$ với mọi $f$ có bậc không quá $k$. Với $\ell = (x_1 + \dots + x_n)/\sqrt{n}$, chỉ ra rằng $\mathbb{E}[\ell^6] = 15 - 30/n + 16/n^2$, và so sánh với $125$.
:::

::: exercise exr:hypc-two-sets {level=2}
Cho $A, B \subseteq \{-1, 1\}^n$ có các độ đo $\alpha$ và $\beta$, cho $0 \le \rho \le 1$, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$. Chỉ ra rằng $\Pr[x \in A, \ y \in B] \le (\alpha \beta)^{1/(1 + \rho)}$. Với những $\alpha$ và $\beta$ nào thì cận này nhỏ hơn cận tầm thường $\min(\alpha, \beta)$?
:::

::: exercise exr:hypc-level-one-sharp {level=2}
Cho $A \subseteq \{-1, 1\}^n$ với $0 < \alpha = \mu(A) < 1$. Chỉ ra rằng $\operatorname{Stab}_\rho[1_A] \ge \alpha^2 + \rho \, W^1[1_A]$ với $0 < \rho \le 1$. Từ @prop:hypc-small-set và $\rho \to 0$, suy ra $W^1[1_A] \le 2 \alpha^2 \ln(1/\alpha)$. Tại sao cận này tốt hơn @prop:hypc-level-k với $k = 1$?
:::

::: exercise exr:hypc-q-moments {level=2 compute=true}
Cho $Q_n = \binom{n}{2}^{-1/2} \sum_{i < j} x_i x_j$ và $S = x_1 + \dots + x_n$. Chỉ ra rằng $Q_n = (S^2 - n) / (2 \binom{n}{2}^{1/2})$. Tính chính xác $\mathbb{E}[Q_n^4]$ với $n = 3, \dots, 12$ từ phân phối của $S$. So sánh với cận $81$ của @lem:hypc-bonami và với giới hạn $15$.
:::

::: exercise exr:hypc-nonzero {level=2}
Cho $f \ne 0$ có bậc không quá $k$. Bằng @lem:hypc-bonami và bất đẳng thức Cauchy-Schwarz, áp dụng cho $f^2$ và $1_{\{f \ne 0\}}$, chỉ ra rằng $\Pr[f(x) \ne 0] \ge 9^{-k}$. Giá trị nào của $\theta$ trong @cor:hypc-anticoncentration cho cùng cận này? So sánh với @lem:dsen-nonzero.
:::

::: exercise exr:hypc-triangles {level=2}
Cho $m \ge 3$. Gán cho mỗi cạnh $e$ của đồ thị đầy đủ có $m$ đỉnh một dấu $x_e$ có phân phối đều, các dấu này độc lập với nhau, và cho $f$ là tổng của $x_{ij} x_{jk} x_{ik}$ trên mọi tam giác $\{i, j, k\}$. Chỉ ra rằng $f$ có bậc $3$ và $\mathbb{E}[f^2] = \binom{m}{3}$. Dùng @prop:hypc-tail để chặn $\Pr[\lvert f \rvert \ge 100 \binom{m}{3}^{1/2}]$, và so sánh với bất đẳng thức Chebyshev.
:::

::: exercise exr:hypc-duality {level=2}
Cho $1 < q < \infty$ và $\rho \in \mathbb{R}$. Chỉ ra rằng $\lVert T_\rho f \rVert_q \le \lVert f \rVert_2$ với mọi $f$ khi và chỉ khi $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{q'}$ với mọi $g$. Suy ra cặp $(\frac{3}{2}, 2)$ với $\rho = 1/\sqrt{2}$ từ cặp $(2, 3)$.
:::

::: exercise exr:hypc-leave-set {level=2}
Cho $\mu(A) = 2^{-20}$, cho $x$ có phân phối đều trên $A$, và cho $y$ là một bản sao của $x$ tương quan với hệ số $\rho$. Chặn $\Pr[y \in A]$ với $\rho = \frac{1}{2}$ bằng @prop:hypc-small-set. Với $\rho$ nào thì cận không vượt quá $\frac{1}{2}$? Khi đó mỗi bit bị lật với xác suất bao nhiêu?
:::

::: exercise exr:hypc-unbounded {level=3}
Cho $1 < p < q$ và $\rho > \sqrt{(p - 1)/(q - 1)}$. Chỉ ra rằng không có hằng số $C$ nào sao cho $\lVert T_\rho f \rVert_q \le C \lVert f \rVert_p$ với mọi $n$ và mọi $f$ trên $\{-1, 1\}^n$. Dùng các tích $\prod_{i \le n} (1 + \varepsilon x_i)$. Với $p = 2$, $q = 4$, $\rho = 0.7$ và $\varepsilon = 0.2$, tỉ số lớn đến mức nào khi $n = 1000$?
:::

::: exercise exr:hypc-three-k {level=3}
Chỉ ra rằng $\lVert f \rVert_2 \le 3^k \lVert f \rVert_1$ với mọi $f$ có bậc không quá $k$, không dùng công cụ nào ngoài @lem:hypc-bonami và bất đẳng thức Hölder. Gợi ý: viết $f^2 = \lvert f \rvert^{2/3} \lvert f \rvert^{4/3}$ và dùng bất đẳng thức Hölder. Tính cả hai chuẩn với $\prod_{i \le k} (1 + x_i)$.
:::

::: exercise exr:hypc-reverse {level=4 source=odonnell2014}
Bài tập này chứng minh một dạng ngược của bất đẳng thức hai điểm. Với $0 < r \le 1$ và $f \ge 0$, đặt $\lVert f \rVert_r = \mathbb{E}[f^r]^{1/r}$; với $r < 1$, đây không phải là một chuẩn.

1. Với $0 < r < 1$ và $j \ge 1$, chỉ ra rằng $\binom{r}{2j} = -r (1 - r) B_j(r)/(2j)!$ với $B_j(r) = \prod_{i=2}^{2j-1} (i - r) > 0$.
2. Cho $0 < q < p < 1$ và $\rho = \sqrt{(1 - p)/(1 - q)}$. Chỉ ra rằng $\lVert a + \rho b x \rVert_q \ge \lVert a + b x \rVert_p$ với $a > \lvert b \rvert$. Gợi ý: nâng lên lũy thừa $p$, dùng $(1 + u)^\theta \ge 1 + \theta u$ với $\theta \ge 1$ và $u \ge -1$, và chỉ ra rằng $(i - r)/\sqrt{1 - r}$ tăng trên $[0, 1)$ với $i \ge 2$.
3. Thừa nhận dạng cho $n$ bit [@odonnell2014, Exercise 10.6]: với $f, g \ge 0$, $-1 < r, s \le 0$ và $0 \le \rho \le \sqrt{r s}$, ta có $\mathbb{E}[f(x) g(y)] \ge \lVert f \rVert_{1+r} \lVert g \rVert_{1+s}$ với một cặp đầu vào tương quan với hệ số $\rho$. Suy ra $\Pr[x \in A, \ y \in B] \ge (\alpha \beta)^{1/(1 - \rho)}$ với $0 \le \rho < 1$.
:::

::: exercise exr:hypc-lean-one-bit {level=2 lean=true}
Chứng minh trong Lean bổ đề Bonami cho một bit và bậc $1$. Các giá trị của $a + b x$ là $a + b$ và $a - b$. Chỉ ra rằng trung bình của lũy thừa bậc bốn không vượt quá $9$ lần bình phương của trung bình của lũy thừa bậc hai.

```lean
import Mathlib.Tactic

theorem bonami_one_bit (a b : ℝ) :
    ((a + b) ^ 4 + (a - b) ^ 4) / 2 ≤ 9 * (((a + b) ^ 2 + (a - b) ^ 2) / 2) ^ 2 := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng bổ đề Bonami vô ích với các hàm Boole, vì với chúng $f^4 = f^2$. Dùng @pit:hypc-boolean và chứng minh của @thm:hypc-fkn để trả lời.
- Hằng số $14$ của @thm:hypc-fkn còn xa giá trị tốt nhất $\frac{1}{4}$. Khi nào một hằng số là quan trọng, và khi nào chỉ dạng $O(\varepsilon)$ là quan trọng?
- *Dạy lại cho người khác.* Giải thích trên bảng đen trong mười phút tại sao $\rho = 1/\sqrt{3}$ là số đúng cho cặp $(2, 4)$. Trước hết làm trên một bit với $f = 1 + b x$, sau đó bằng phép quy nạp của @thm:hypc-two-four.
