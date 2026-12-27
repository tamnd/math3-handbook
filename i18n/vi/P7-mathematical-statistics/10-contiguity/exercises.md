---
title: "Bài tập"
source: content/P7-mathematical-statistics/10-contiguity/exercises.md
source_hash: "2dc0d25c"
translator: agent
reviewed_by: ""
---

::: exercise exr:cgla-bounded-shift {level=1}
Cho $P_n = N(0, 1)$ và $Q_n = N(a_n, 1)$. Chỉ ra rằng $Q_n$ liền kề với $P_n$ khi và chỉ khi dãy $a_n$ bị chặn.
:::

::: exercise exr:cgla-total-variation {level=1}
Cho $d_{TV}(P_n, Q_n) \to 0$. Chỉ ra rằng hai dãy liền kề lẫn nhau. Điều ngược lại có đúng không?
:::

::: exercise exr:cgla-mean-limit {level=1}
Cho $dQ_n/dP_n \Rightarrow V$ dưới $P_n$. Với mỗi $c \in [0, 1]$, nêu các dãy có $E V = 1 - c$. Cũng chỉ ra rằng $Q_n(dQ_n/dP_n > K) \to 1 - E[V \, \mathbf{1}\{V \le K\}]$ với mọi $K > 0$ thỏa mãn $P(V = K) = 0$. Ở nơi $p_n = 0$, tỉ số được tính là lớn hơn $K$.
:::

::: exercise exr:cgla-poisson-zeros {level=1}
Dữ liệu là các số đếm Poisson với kỳ vọng $\lambda$. Ta kiểm định $\lambda = \lambda_0$ với giả thuyết đối $\lambda > \lambda_0$ bằng trung bình của dữ liệu, hoặc bằng tỉ lệ các giá trị $0$. Tìm cả hai hệ số góc, và thương của các bình phương của chúng khi $\lambda_0 = 1$.
:::

::: exercise exr:cgla-rare-heads {level=2}
Dưới $P_n$, một đồng xu có xác suất ngửa $\frac an$; dưới $Q_n$, xác suất đó là $\frac bn$, với $a, b \ge 0$. Ta tung nó $n$ lần. Tìm phân phối giới hạn của $dQ_n/dP_n$ dưới $P_n$. Với $a$ và $b$ nào thì $Q_n$ liền kề với $P_n$, và với $a$ và $b$ nào thì $P_n$ liền kề với $Q_n$?
:::

::: exercise exr:cgla-independent {level=2}
Cho $Q_n$ liền kề với $P_n$. Giả sử dưới $P_n$ ta có $X_n \Rightarrow X$ trong $\mathbb{R}^m$, và $X_n$ độc lập với $dQ_n/dP_n$. Chỉ ra rằng $X_n \Rightarrow X$ dưới $Q_n$. Điều này nói gì về phương sai mẫu trong @ex:cgla-normal-shift?
:::

::: exercise exr:cgla-location {level=2}
Cho mật độ $f$ trên $\mathbb{R}$ liên tục tuyệt đối trên các khoảng bị chặn, với $I = \int f'^2/f \, dx < \infty$, trong đó tích phân lấy trên $\{f > 0\}$. Chỉ ra rằng mô hình $f(x - \theta)$ khả vi theo trung bình bình phương tại mỗi $\theta$, với hàm điểm $-f'/f$ tại $\theta = 0$. Gợi ý: trước hết chỉ ra rằng $\sqrt f$ là tích phân của $f'/(2 \sqrt f)$.
:::

::: exercise exr:cgla-triangle {level=2}
Cho $f(x) = 1 - \lvert x \rvert$ trên $(-1, 1)$, và $0$ ở ngoài khoảng đó, và cho $P_\theta$ có mật độ $f(x - \theta)$.

1. Chỉ ra rằng mô hình không khả vi theo trung bình bình phương tại $\theta = 0$.
2. Chỉ ra rằng $H^2(P_t, P_0) \ge \frac14 t^2 \ln \frac1t$ với $0 < t < 1$. Từ đó suy ra điều gì với các mẫu cỡ $n$ có $t = h/\sqrt n$?
:::

::: exercise exr:cgla-logistic-median {level=2}
Với dữ liệu logistic, một kiểm định của $\theta = 0$ bác bỏ khi trung vị mẫu lớn. Tìm $\mu'(0)/\tau(0)$ trong @lem:cgla-sample-sizes. Với $\theta$ nhỏ, kiểm định này cần số dữ liệu gấp bao nhiêu lần so với kiểm định hạng có dấu Wilcoxon?
:::

::: exercise exr:cgla-four-cells {level=2}
Bằng thống kê Pearson, ở mức $5$ phần trăm, ta kiểm định giả thuyết rằng bốn ô có xác suất bằng nhau. Các xác suất thật là $\frac14 + d_i/\sqrt n$ với $\sum_i d_i = 0$. Tìm giới hạn của lực dưới dạng một xác suất của một phân phối $\chi^2$ không trung tâm. Dùng máy tính để tính nó với $d = \frac12 (1, 1, -1, -1)$.
:::

::: exercise exr:cgla-regression {level=3}
Cho $Y_i = \beta x_i + e_i$ với $i \le n$, trong đó các số $x_i$ đã biết và các sai số $e_i$ độc lập có mật độ $f$. Cho mô hình $f(x - t)$ khả vi theo trung bình bình phương tại $t = 0$, với hàm điểm $s$ và thông tin $I$. Cho $\frac1n \sum_i x_i^2 \to v > 0$ và $\frac1n \max_i x_i^2 \to 0$. Gọi $P_n$ và $Q_n$ là các phân phối của dữ liệu ứng với $\beta_0$ và với $\beta_0 + h/\sqrt n$. Chỉ ra rằng dưới $P_n$
$$ \ln \frac{dQ_n}{dP_n} = h \Delta_n - \tfrac12 h^2 v I + o_P(1) , \qquad \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n x_i \, s(e_i) \Rightarrow N(0, v I) . $$
:::

::: exercise exr:cgla-jump {level=3}
Cho $f(x) = 0$ với $x < 0$ và $f(x) = e^{g(x)}$ với $x \ge 0$, trong đó $g$ có đạo hàm bị chặn và liên tục trên $[0, \infty)$. Đặt $a = f(0)$. Dữ liệu có mật độ $f(x - \theta)$. Chỉ ra rằng các thí nghiệm $(P^n_{h/n} : h \in \mathbb{R})$ hội tụ tới thí nghiệm gồm một quan sát $h + Z$, trong đó $Z$ có phân phối mũ với kỳ vọng $\frac1a$.
:::

::: exercise exr:cgla-best-scores {level=3}
Trong $N$ dữ liệu, $m$ giá trị có mật độ $f(x)$ và $n$ giá trị có mật độ $f(x - h/\sqrt N)$, với $\frac mN \to \nu \in (0, 1)$. Cho $f$ thỏa mãn các điều kiện của @exr:cgla-location. Một kiểm định bác bỏ khi tổng các điểm số $a(R)$ trên mẫu thứ hai lớn, với $a(i) = E \varphi(U_{(i)})$ như trong @thm:dlth-rank. Tìm giới hạn của lực của kiểm định này. Với $\varphi$ nào thì giới hạn đó lớn nhất? Nêu tên các điểm số này với dữ liệu chuẩn, logistic và Laplace.
:::

::: exercise exr:cgla-exponential-kernel {level=4}
Trong @prop:cgla-uniform, cho $T_n$ là các thống kê thực thỏa mãn $T_n \Rightarrow L_h$ dưới $\theta_0 - \frac hn$.

1. Giả sử điều này đúng với mọi $h \ge 0$. Chỉ ra rằng có một hạch chung $\kappa$ sao cho $L_h(B) = E \kappa(h + Z, B)$ với mọi $h \ge 0$.
2. Giả sử điều đó đúng với mọi $h \in \mathbb{R}$. Chỉ ra rằng có một hạch chung cho mọi $h \in \mathbb{R}$. Với $h < 0$, các phân phối không liền kề với các phân phối ứng với $h = 0$.
:::

::: exercise exr:cgla-weights {level=2 compute=true}
Tìm lực của kiểm định hạng có dấu Wilcoxon với $n = 10$, $20$, $40$ giá trị từ $N(h/\sqrt n, 1)$ khi $h = 1$ và $h = 2$. Lấy giá trị tới hạn nhỏ nhất sao cho kích thước của kiểm định không vượt quá $5$ phần trăm. Dùng $100000$ mẫu từ $N(0, 1)$ có trọng số, và nêu cả các sai số chuẩn ước lượng. So sánh với giới hạn.
:::

::: exercise exr:cgla-lean {level=2 lean=true}
Chứng minh $1 \Leftrightarrow 4$ của @thm:cgla-first-lemma cho các thống kê thực bằng Lean.

```lean
open MeasureTheory Filter Topology

example {Ω : ℕ → Type*} [∀ n, MeasurableSpace (Ω n)] (P Q : ∀ n, Measure (Ω n)) :
    (∀ A : ∀ n, Set (Ω n), (∀ n, MeasurableSet (A n)) →
      Tendsto (fun n => P n (A n)) atTop (𝓝 0) →
      Tendsto (fun n => Q n (A n)) atTop (𝓝 0)) ↔
    (∀ T : ∀ n, Ω n → ℝ, (∀ n, Measurable (T n)) →
      (∀ ε > 0, Tendsto (fun n => P n {ω | ε < |T n ω|}) atTop (𝓝 0)) →
      ∀ ε > 0, Tendsto (fun n => Q n {ω | ε < |T n ω|}) atTop (𝓝 0)) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:cgla-coin để giải thích vì sao ta so sánh các kiểm định tại $\frac12 + h/\sqrt n$.
- **Thảo luận.** Một kiểm định có lực tiệm cận $1$. Bạn sẽ hỏi gì?
- **Dự án.** Chọn một mật độ và tính các hệ số góc của các kiểm định trong @thm:cgla-wilcoxon. Hệ số góc nào gần $\sqrt I$ nhất?
