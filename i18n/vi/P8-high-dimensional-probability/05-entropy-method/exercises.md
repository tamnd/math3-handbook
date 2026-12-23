---
title: "Bài tập"
source: content/P8-high-dimensional-probability/05-entropy-method/exercises.md
source_hash: "c378e503"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsi-two-values {level=1}
Cho $Y$ nhận giá trị $a > 0$ với xác suất $p \in (0, 1)$ và nhận giá trị $0$ nếu không.

1. Hãy tính $\operatorname{Ent}(Y)$.
2. Giữ kỳ vọng $m = pa$ cố định. Điều gì xảy ra khi $p \to 0$? Hãy so sánh với phương sai của $\sqrt Y$.
:::

::: exercise exr:lsi-sum {level=1}
Cho $f(x) = u_1(x_1) + \cdots + u_n(x_n)$ với các $u_i(X_i)$ bình phương khả tích. Hãy chứng tỏ hai vế của @eq:lsi-efron-stein bằng nhau.
:::

::: exercise exr:lsi-normal-laws {level=1}
Cho $\nu = N(a, 1)$ và $\mu = N(b, 1)$. Hãy tính $D(\nu \Vert \mu)$, và tính $W_1(\nu, \mu)$ với $d(x, y) = \lvert x - y \rvert$. Hãy so sánh với @eq:lsi-otto-villani khi $v = 1$.
:::

::: exercise exr:lsi-quadratic {level=1}
Hãy tính hai vế của @eq:lsi-poincare với $f(x) = \alpha x + \beta x^2$ trên đường thẳng. Với những $\alpha$ và $\beta$ nào thì hai vế bằng nhau?
:::

::: exercise exr:lsi-two-points {level=2}
Hãy chứng minh @lem:lsi-two-points. Đặt $a = f(1)$ và $b = f(-1)$.

1. Hãy chứng tỏ chỉ cần xét $a \ge b > 0$.
2. Cố định $b$ và đặt $h(a) = \frac12(a - b)^2 - \operatorname{Ent}(f(\varepsilon_1)^2)$. Hãy chứng tỏ $h(b) = h'(b) = 0$ và $h''(a) = u - 1 - \log u$ với $u = \frac{2a^2}{a^2 + b^2}$. Hãy hoàn tất chứng minh.
3. Hãy chứng tỏ đẳng thức chỉ xảy ra khi $a = b$.
:::

::: exercise exr:lsi-poincare-from-log {level=2}
Cho $Y$ là một vectơ ngẫu nhiên trong $\mathbb{R}^n$ thỏa mãn $\operatorname{Ent}(f(Y)^2) \le 2v \, \mathbb{E} \lvert \nabla f(Y) \rvert^2$ với mọi hàm $f$ bị chặn, khả vi liên tục và có gradient bị chặn. Hãy chứng tỏ $\operatorname{Var} f(Y) \le v \, \mathbb{E} \lvert \nabla f(Y) \rvert^2$ với các hàm $f$ này. Gợi ý: áp dụng bất đẳng thức cho $1 + sf$ rồi cho $s \to 0$.
:::

::: exercise exr:lsi-variational {level=2}
Hãy chứng minh @thm:lsi-variational. Gợi ý: với một phân phối $\nu$ có mật độ $h$, dùng $T = f - \log \int e^f d\mu$ trong @thm:lsi-entropy-dual.
:::

::: exercise exr:lsi-different-values {level=2}
Cho $X_1, \ldots, X_n$ độc lập và nhận giá trị trong một tập đếm được, và gọi $N$ là số giá trị khác nhau trong các biến này.

1. Hãy chứng tỏ $\operatorname{Var} N$ không vượt quá kỳ vọng của số giá trị xuất hiện đúng một lần.
2. Cho các $X_i$ có phân phối đều trên $m$ giá trị. Hãy tính $\mathbb{E}N$ và cận này. Hãy tính số cụ thể với $m = n = 100$. Khi đó phương sai là $9.74$.
:::

::: exercise exr:lsi-covariance {level=2}
Cho $Y$ là một vectơ Gauss trong $\mathbb{R}^n$ có kỳ vọng $0$ và ma trận hiệp phương sai $\Sigma \ne 0$. Cho $f$ khả vi liên tục với $f(Y)$ và $\lvert \nabla f(Y) \rvert$ bình phương khả tích.

1. Hãy chứng tỏ $\operatorname{Ent}(f(Y)^2) \le 2 \, \mathbb{E} \langle \Sigma \nabla f(Y), \nabla f(Y) \rangle$. Gợi ý: $Y$ có phân phối của $Ag$ với $AA^{\mathsf T} = \Sigma$.
2. Cho $f$ là $L$-Lipschitz, $L > 0$. Hãy tìm một cận đuôi cho $f(Y) - \mathbb{E}f(Y)$ theo chuẩn toán tử $\lVert \Sigma \rVert$.
:::

::: exercise exr:lsi-lean-sign {level=2 lean=true}
Hãy chứng minh trong Lean rằng một hàm của một dấu ngẫu nhiên có phương sai $\frac14 (f(1) - f(-1))^2$. Các tên hữu ích là `ProbabilityTheory.variance_eq_integral`, `integral_add_measure` và `integral_dirac`.

```lean
open MeasureTheory

example (f : ℝ → ℝ) (hf : Measurable f) :
    ProbabilityTheory.variance f
        ((1 / 2 : ENNReal) • Measure.dirac 1 + (1 / 2 : ENNReal) • Measure.dirac (-1))
      = (f 1 - f (-1)) ^ 2 / 4 := by
  sorry
```
:::

::: exercise exr:lsi-best-constant {level=2 compute=true}
Với $n = 2$, hãy khảo sát thương $\operatorname{Ent}(f^2) / \Delta$, với $\Delta$ như trong @alg:lsi-cube.

1. Hãy tính thương này với hàm chỉ thị của một đỉnh và với $1 + s(x_1 + x_2)$ khi $s = 0.5$, $0.1$, $0.01$.
2. Hãy thử nhiều hàm ngẫu nhiên $f$ để tìm giá trị càng lớn càng tốt. Những hàm nào cho các giá trị lớn?
3. Cận trên đúng là bao nhiêu? Nó có phải là giá trị lớn nhất không?
:::

::: exercise exr:lsi-subadditivity {level=3}
Cho $S_1, \ldots, S_n$ là các tập hữu hạn, và cho $X$ là một phần tử ngẫu nhiên của $S_1 \times \cdots \times S_n$ có phân phối $p$ bất kỳ. Các tọa độ không nhất thiết độc lập. Đặt $H(X) = - \sum_x p(x) \log p(x)$, và gọi $X^{(-i)}$ là $X$ khi bỏ tọa độ thứ $i$.

1. Áp dụng @thm:lsi-tensorization cho phân phối đều trên tích và mật độ của $p$. Hãy suy ra $\sum_i \big( H(X) - H(X^{(-i)}) \big) \le H(X)$.
2. Lấy $n = 2$ và chứng minh $H(X) \le H(X_1) + H(X_2)$. Hãy suy ra $H(X) \le \sum_i H(X_i)$ với mọi $n$.
:::

::: exercise exr:lsi-transport-product {level=3}
Cho $S_1, \ldots, S_n$ là các tập hữu hạn với các mêtric $d_i$. Giả sử mỗi phân phối $\mu_i$ trên $S_i$ thỏa mãn @eq:lsi-transport với cùng một hằng số $v$. Hãy chứng tỏ $\mu_1 \otimes \cdots \otimes \mu_n$ thỏa mãn bất đẳng thức đó với hằng số $nv$ đối với mêtric $\sum_i d_i(x_i, y_i)$. Gợi ý: làm theo chứng minh của @thm:lsi-marton.
:::

::: exercise exr:lsi-convex-potential {level=3}
Cho $\mu$ là một phân phối trên $\mathbb{R}$ có mật độ $p = e^{-V}$, trong đó $V$ khả vi liên tục hai lần và $V'' \ge \kappa > 0$. Gọi $F$ là hàm phân phối của $\mu$ và $\Phi$ là hàm phân phối của $N(0, 1)$, và đặt $T = F^{-1} \circ \Phi$. Vậy $T(g_1)$ có phân phối $\mu$.

1. Cho $y \in \mathbb{R}$ và đặt $b = V'(y)/\sqrt\kappa$. Hãy chứng tỏ $1 - F(y) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{1 - \Phi(b)}{\varphi(b)}$ và $F(y) \le \frac{p(y)}{\sqrt\kappa} \cdot \frac{\Phi(b)}{\varphi(b)}$. Ở đây $\varphi = \Phi'$.
2. Hãy chứng tỏ $(1 - \Phi)/\varphi$ là hàm giảm. Hãy suy ra $0 < T' \le \kappa^{-1/2}$. Gợi ý: với $y = T(x)$, xét riêng $b \ge x$ và $b \le x$.
3. Hãy chứng tỏ $\operatorname{Ent}_\mu(f^2) \le \frac2\kappa \int f'^2 \, d\mu$ với mọi hàm $f$ bị chặn, khả vi liên tục và có đạo hàm bị chặn.
:::

::: exercise exr:lsi-exponential-law {level=3}
Cho $\mu$ có mật độ $e^{-x}$ trên $(0, \infty)$. Dùng $f(x) = e^{ax/2}$ với $0 < a < 1$, hãy chứng tỏ không có hằng số $v$ nào sao cho $\operatorname{Ent}_\mu(f^2) \le 2v \int f'^2 \, d\mu$ với mọi hàm $f$ khả vi liên tục có $f$ và $f'$ bình phương khả tích.
:::

::: exercise exr:lsi-hypercontractive {level=3}
Với $f : \{-1, 1\}^n \to \mathbb{R}$ và $s \ge 0$, đặt $P_s f(x) = \mathbb{E}f(Y)$. Các tọa độ của $Y$ độc lập, $Y_i = x_i$ với xác suất $\frac12(1 + e^{-s})$, và $Y_i = -x_i$ nếu không. Cho $p > 1$, và đặt $q(s) = 1 + (p - 1)e^{2s}$, $\lVert f \rVert_p = (\mathbb{E} \lvert f(\varepsilon) \rvert^p)^{1/p}$. Hãy chứng minh $\lVert P_s f \rVert_{q(s)} \le \lVert f \rVert_p$.

1. Hãy chứng tỏ chỉ cần xét $f > 0$, và hàm $u = P_s f$ thỏa mãn $\frac{d}{ds} u(x) = -\frac12 \sum_i (u(x) - u(x^{(i)}))$. Ở đây $x^{(i)}$ là $x$ với dấu thứ $i$ bị đổi.
2. Hãy chứng minh $(a^{q/2} - b^{q/2})^2 \le \frac{q^2}{4(q - 1)} (a^{q-1} - b^{q-1})(a - b)$ với $a, b > 0$ và $q > 1$.
3. Hãy chứng tỏ $q^2 \, \mathbb{E}u^q \, \frac{d}{ds} \log \lVert u \rVert_q = q' \operatorname{Ent}(u^q) + q^2 \, \mathbb{E}\big[ u^{q-1} \frac{du}{ds} \big]$, và biểu thức này không vượt quá $0$ theo @thm:lsi-cube.
:::

::: exercise exr:lsi-gaussian-matrix {level=3}
Cho $R$ là một ma trận đối xứng ngẫu nhiên cỡ $n \times n$ có các phần tử $r_{ij}$ với $i \le j$ độc lập. Giả sử $r_{ij}$ có phân phối $N(0, 1)$ với $i < j$ và $N(0, 2)$ với $i = j$. Hãy chứng tỏ $\operatorname{Var} \lambda_1(R) \le 2$ và $\mathbb{P}(\lambda_1(R) - \mathbb{E}\lambda_1(R) \ge t) \le e^{-t^2/4}$ với $t \ge 0$.
:::

::: exercise exr:lsi-superconcentration {level=4 source=talagrand1994}
Với $f : \{-1, 1\}^N \to \mathbb{R}$, đặt $D_i f = \frac12 (f(\varepsilon) - f(\varepsilon^{(i)}))$. Talagrand đã chứng minh rằng có một hằng số $C$ sao cho
$$ \operatorname{Var} f(\varepsilon) \le C \sum_{i=1}^N \frac{\lVert D_i f \rVert_2^2}{1 + \log \big( \lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 \big)} $$
với mọi $N$ và $f$, trong đó các số hạng có $D_i f = 0$ bằng $0$ [@talagrand1994]. Hãy dùng điều này để chứng tỏ $\operatorname{Var} \max_{k \le n} g_k \le \frac{2C}{\log n}$ với $n \ge 2$.

1. Cho $S_1, \ldots, S_n$ là các tổng chuẩn hóa độc lập, mỗi tổng gồm $m$ dấu, và đặt $M = \max_k S_k$. Gọi $D$ là hiệu $D_iM$ ứng với một dấu trong $S_1$. Hãy chứng tỏ $\lvert D \rvert \le m^{-1/2}$, và $\mathbb{P}(D \ne 0) \le p_m$ với $p_m = \mathbb{P}(S_1 \ge \max_{k \ge 2} S_k - 2m^{-1/2})$.
2. Hãy chứng tỏ $\operatorname{Var} M \le C n p_m / (1 + \frac12 \log \frac1{p_m})$.
3. Cho $m \to \infty$.
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:lsi-opening, hãy giải thích vì sao phương sai không vượt quá tổng kỳ vọng của các phương sai theo từng tọa độ. Sau đó hãy vẽ một hàm mà tổng này lớn hơn phương sai rất nhiều.
- **Thảo luận.** Bạn có một hàm của các dữ liệu độc lập và cần một cửa sổ cho giá trị của hàm. Những câu hỏi nào về hàm này quyết định việc chọn phương pháp trong các Chương 3 đến 5?
- **Dự án.** Hãy tính giá trị riêng lớn nhất của các ma trận đối xứng ngẫu nhiên gồm các dấu, với vài kích thước. Độ lệch chuẩn của nó thay đổi thế nào theo $n$, và điều này so với các cận thì ra sao?
