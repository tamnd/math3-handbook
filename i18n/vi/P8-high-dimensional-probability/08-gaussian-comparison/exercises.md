---
title: "Bài tập"
source: content/P8-high-dimensional-probability/08-gaussian-comparison/exercises.md
source_hash: "2c67ffa6"
translator: agent
reviewed_by: ""
---

::: exercise exr:gcp-segment {level=1}
Cho $x, y \in \mathbb{R}^n$ và cho $T$ là đoạn thẳng từ $x$ đến $y$. Hãy tính $w(T)$. Kết quả thay đổi thế nào nếu $T$ chỉ gồm hai đầu mút?
:::

::: exercise exr:gcp-opposite {level=1}
Hãy tính $w(\{x, -x\})$ và $\mathbb{E} \sup_{t \in \{x, -x\}} \lvert \langle g, t \rangle \rvert$.
:::

::: exercise exr:gcp-two {level=1}
Hãy chứng tỏ rằng $\max(a, b) = \frac12(a + b) + \frac12 \lvert a - b \rvert$, và dùng đẳng thức này để tính $\mathbb{E} \max(g_1, g_2)$.
:::

::: exercise exr:gcp-sum {level=1}
1. Hãy chứng tỏ rằng $w(S + T) = w(S) + w(T)$ với $S, T \subseteq \mathbb{R}^n$ khác rỗng.
2. Cho $v_1, \ldots, v_k \in \mathbb{R}^n$. Hãy tính độ rộng của $\{ \sum_i b_i v_i : -1 \le b_i \le 1 \}$. Những $v_i$ nào cho hình lập phương?
:::

::: exercise exr:gcp-parts {level=2}
Hãy chứng minh @lem:gcp-parts.

1. Hãy chứng tỏ rằng $\mathbb{E} g f(g) = \mathbb{E} f'(g)$ với $n = 1$ và $\Sigma = 1$.
2. Hãy chứng tỏ rằng $\mathbb{E} g_i f(g) = \mathbb{E} \, \partial_i f(g)$ với vectơ Gauss chuẩn tắc $g$ trong $\mathbb{R}^n$.
3. Hãy thay $X$ bằng vectơ $Ag$ có cùng phân phối với $X$, trong đó $A = \Sigma^{1/2}$, và áp dụng phần 2 cho $z \mapsto f(Az)$.
:::

::: exercise exr:gcp-mean-length {level=2}
Đặt $a_k = \mathbb{E} \lvert g^{(k)} \rvert$. Ta chứng tỏ rằng $\sqrt k - a_k$ giảm.

1. Hãy dùng @eq:rvd-mean-length để chứng tỏ rằng $a_k a_{k+1} = k$, và chứng tỏ rằng $\sqrt{k-1} \le a_k \le \sqrt k$.
2. Đặt $b_k = k - \frac12 + \frac1{8k-4}$. Hãy chứng tỏ rằng $b_k b_{k+1} = k^2 + \frac9{64k^2 - 16}$. Hãy dùng $q_k = a_k^2/b_k$ và tích $q_k q_{k+1}$ để chứng tỏ rằng $q_k < q_{k+2}$, và sau đó rằng $a_k^2 < b_k$.
3. Hãy chứng tỏ rằng $a_{k+1} - a_k > \sqrt{k+1} - \sqrt k$ với $k \ge 3$. Hãy kiểm tra các trường hợp $k = 1$ và $k = 2$ bằng số.
:::

::: exercise exr:gcp-width-rules {level=2}
Hãy chứng minh @prop:gcp-width. Quy tắc cho tổng là @exr:gcp-sum.
:::

::: exercise exr:gcp-sparse {level=2}
Cho $T_s$ là tập trong phần 4 của @prop:gcp-width-table.

1. Hãy chứng tỏ rằng $w(T_s) = \mathbb{E} \max_J \lvert g_J \rvert$, trong đó $J$ chạy qua các tập gồm $s$ tọa độ và $g_J$ là phần của $g$ ứng với $J$.
2. Hãy chứng tỏ rằng $\binom ns \le (en/s)^s$, và chứng minh cận cho $w(T_s)$ bằng @thm:lsi-herbst và @prop:sgv-maximum.
3. Hãy suy ra rằng $w(T_s) \le C \sqrt{s \log(en/s)}$.
:::

::: exercise exr:gcp-cross-cover {level=2}
Cho $K = \{ x \in \mathbb{R}^n : \sum_i \lvert x_i \rvert \le 1 \}$ và $0 < \varepsilon \le 1$.

1. Hãy chặn trên $\log N(K, \varepsilon)$ bằng @thm:gcp-sudakov, và cũng làm như vậy bằng @lem:gcp-maurey.
2. Hãy chứng tỏ rằng $N(K, \varepsilon) \ge 2n$ với $\varepsilon \le \frac1{\sqrt2}$.
:::

::: exercise exr:gcp-maurey {level=2}
Hãy chứng minh @lem:gcp-maurey. Với các bản sao độc lập $Z$ và $Z'$ của đỉnh ngẫu nhiên có kỳ vọng $x$, trước hết hãy chứng tỏ rằng $\mathbb{E} \lvert Z - x \rvert^2 = \frac12 \mathbb{E} \lvert Z - Z' \rvert^2$.
:::

::: exercise exr:gcp-variances {level=3}
Giả sử ta chỉ biết rằng $\mathbb{E} X_i X_j \ge \mathbb{E} Y_i Y_j$ với $i \ne j$.

1. Hãy tìm một ví dụ với $n = 1$ mà @eq:gcp-slepian không đúng, và một ví dụ với $n = 2$ mà $\mathbb{E} \max_i X_i > \mathbb{E} \max_i Y_i$.
2. Hãy chứng tỏ rằng $\mathbb{E} \max_i X_i \le \mathbb{E} \max_i Y_i$ nếu ta còn có $\mathbb{E} X_i^2 \le \mathbb{E} Y_i^2$ với mọi $i$.
:::

::: exercise exr:gcp-absolute {level=3}
Với một tập khác rỗng $T \subseteq \mathbb{R}^n$, đặt $\overline w(T) = \mathbb{E} \sup_{t \in T} \lvert \langle g, t \rangle \rvert$.

1. Hãy chứng tỏ rằng $w(T) \le \overline w(T)$, và rằng $\overline w(T) \le 2 w(T)$ nếu $0 \in T$.
2. Hãy chứng tỏ rằng $\overline w(T) \le 2 w(T) + \sqrt{2/\pi} \, \lvert t_0 \rvert$ với mỗi $t_0 \in T$.
3. Hãy tìm một tập với $0 \in T$, $\overline w(T) = 2 w(T)$ và $w(T) > 0$.
:::

::: exercise exr:gcp-chevet-norms {level=3}
Cho $G$ là một ma trận $m \times n$ có các phần tử độc lập với phân phối $N(0, 1)$. Hãy dùng @thm:gcp-chevet.

1. Hãy chứng minh $\mathbb{E} s_1(G) \le \sqrt m + \sqrt n$.
2. Hãy chứng tỏ rằng kỳ vọng của độ dài lớn nhất của một cột của $G$ không vượt quá $\sqrt m + \sqrt{2 \log(2n)}$.
3. Hãy tìm một cận trên của $\mathbb{E} \max \{ \sum_{i,j} G_{ij} x_j y_i : \lvert x_j \rvert \le 1, \lvert y_i \rvert \le 1 \}$.
:::

::: exercise exr:gcp-polytope-volume {level=3}
Cho $K$ là bao lồi của $V \ge 2$ điểm của hình cầu đơn vị $B$ trong $\mathbb{R}^n$, và giả sử $4 \log V \le n$. Hãy chứng minh @eq:gcp-polytope-volume. Hãy phủ $\frac12 K$ bằng @lem:gcp-maurey, và chọn bán kính một cách thích hợp.
:::

::: exercise exr:gcp-section {level=3}
Cho $K$ là hình cầu đơn vị của $\ell^1$ trong $\mathbb{R}^n$ và $E = \ker G$ với một ma trận Gauss $m \times n$, trong đó $m \le n$. Đặt $\rho = 2 \sqrt{2 \log(2n)}/a_m$. Hãy chứng tỏ rằng với xác suất ít nhất là $1 - e^{-a_m^2/8}$, mỗi $x \in K \cap E$ có $\lvert x \rvert \le \rho$. Vậy đường kính của $K \cap E$ không vượt quá $2 \rho$, trong khi đường kính của $K$ là $2$. Hãy áp dụng @thm:gcp-escape cho tập các vectơ đơn vị thỏa mãn $\sum_i \lvert x_i \rvert \le 1/\rho$.
:::

::: exercise exr:gcp-dvoretzky {level=4 source=gordon1985}
Cho $\lVert \cdot \rVert$ là một chuẩn trên $\mathbb{R}^n$ thỏa mãn $\lVert x \rVert \le b \lvert x \rvert$ với mọi $x$, đặt $M = \mathbb{E} \lVert g \rVert$, và cho $G$ là một ma trận $n \times k$ có các phần tử độc lập với phân phối $N(0, 1)$. Đặt $L = \{ y : \langle x, y \rangle \le \lVert x \rVert \text{ với mọi } x \}$. Khi đó $\lVert x \rVert = \max_{y \in L} \langle x, y \rangle$ theo @thm:hahn-norming.

1. Hãy chứng tỏ rằng $L$ compact, $0 \in L$, và $\lvert y \rvert \le b$ với $y \in L$.
2. Hãy dùng @lem:gcp-product để chứng tỏ rằng
$$ M - 2 b \sqrt k \le \mathbb{E} \min_{\lvert x \rvert = 1} \lVert Gx \rVert \le \mathbb{E} \max_{\lvert x \rvert = 1} \lVert Gx \rVert \le M + b \sqrt k . $$
3. Cho $0 < \varepsilon < 1$ và $3 \le k \le (\varepsilon M/(3b))^2$. Hãy chứng tỏ rằng $\mathbb{R}^n$ có một không gian con $E$ có số chiều $k$ sao cho
$$ \frac{1 - \varepsilon}{1 + \varepsilon} \, \frac{M}{\sqrt n} \lvert z \rvert \le \lVert z \rVert \le \frac{1 + \varepsilon}{1 - \varepsilon} \, \frac{M}{\sqrt n} \lvert z \rvert \qquad \text{với mọi } z \in E . $$
Lát cắt của hình cầu đơn vị của chuẩn $\lVert \cdot \rVert$ bởi $E$ gần như tròn. Đây là một dạng của định lý Dvoretzky.
4. Phần 3 cho phép những $k$ nào với chuẩn $\sum_i \lvert x_i \rvert$?
:::

::: exercise exr:gcp-compute {level=2 compute=true}
1. Với những $\rho$ nào thì có một vectơ Gauss quy tâm trong $\mathbb{R}^{10}$ có các phương sai bằng $1$ và có hệ số tương quan $\rho$ cho mỗi cặp? Hãy chứng tỏ rằng $\mathbb{E} \max_i X_i = \sqrt{1 - \rho} \; \mathbb{E} \max_i g_i$ đúng với mỗi vectơ như vậy.
2. Hãy ước lượng kỳ vọng của giá trị lớn nhất với $\rho = -\frac19, 0, \frac14, \frac12, \frac34, 1$, mỗi trường hợp từ $100000$ mẫu, và so sánh kết quả với công thức.
:::

::: exercise exr:gcp-lean-smooth {level=2 lean=true}
Hãy chứng minh hai cận trong @eq:gcp-smooth bằng Lean.

```lean
example {n : ℕ} (x : Fin n → ℝ) (β M : ℝ) (hβ : 0 < β)
    (hM : IsGreatest (Set.range x) M) :
    M ≤ 1 / β * Real.log (∑ i, Real.exp (β * x i)) ∧
      1 / β * Real.log (∑ i, Real.exp (β * x i)) ≤ M + Real.log n / β := by
  sorry
```
:::

## Cùng trao đổi

- **Thảo luận.** Một cảm biến đo $m$ hàm tuyến tính ngẫu nhiên của một tín hiệu trong $\mathbb{R}^n$. Từ @thm:gcp-escape, ta biết gì về các tín hiệu mà cảm biến không nhận ra được?
- **Dự án.** Hãy lấy các điểm ngẫu nhiên trong một hình vuông, và với mỗi $\varepsilon$ hãy so sánh cận trong @eq:gcp-separated với độ rộng tính bằng @alg:gcp-width. Giá trị nào của $\varepsilon$ cho cận tốt nhất? Hãy làm lại việc này trong $\mathbb{R}^{10}$.
