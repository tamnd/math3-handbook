---
title: "Bài tập"
source: content/P7-mathematical-statistics/01-models-sufficiency/exercises.md
source_hash: "c16c8c82"
translator: agent
reviewed_by: ""
---

::: exercise exr:smod-uniform-likelihood {level=1}
Viết mật độ của một mẫu cỡ $n$ từ phân phối đều trên $(0, \theta)$, $\theta > 0$. Tìm một thống kê đủ có một thành phần, và vẽ hàm hợp lý với mẫu $0.5$, $2$, $1.2$.
:::

::: exercise exr:smod-beta {level=1}
Viết các phân phối beta trên $(0, 1)$, có mật độ tỉ lệ với $x^{a-1} (1 - x)^{b-1}$ với $a, b > 0$, thành một họ mũ. Hãy cho biết $\eta$, $T$, $h$, $A$ và $\Xi$, và tìm $E \ln X$ dưới dạng một đạo hàm.
:::

::: exercise exr:smod-exponential-split {level=1}
Cho $X_1$ và $X_2$ là các biến độc lập có phân phối mũ với cùng cường độ $b$. Chứng minh rằng khi biết $X_1 + X_2 = s$, biến $X_1$ có phân phối đều trên $(0, s)$. Làm thế nào để tạo một cặp mới từ tổng?
:::

::: exercise exr:smod-geometric {level=1}
Phân phối hình học có $P(x) = p (1 - p)^x$ với $x = 0, 1, 2, \ldots$ và $0 < p < 1$. Viết nó thành một họ mũ với $T(x) = x$. Tìm trung bình và phương sai từ $A$.
:::

::: exercise exr:smod-one-to-one {level=2}
1. Cho $T$ là đủ, và cho $f$ là một đơn ánh đo được có ảnh đo được và ánh xạ ngược đo được. Chứng minh rằng $f(T)$ là đủ.
2. Chứng minh rằng một thống kê hằng là đủ khi và chỉ khi mọi phân phối của mô hình bằng nhau.
:::

::: exercise exr:smod-three-normals {level=2}
Chứng minh rằng với một mẫu từ $N(\theta, 1)$ có $\theta \in \{0, 1, 2\}$, tổng là đủ cực tiểu. Nó có đầy đủ không?
:::

::: exercise exr:smod-uniform-max {level=2}
Chứng minh rằng giá trị lớn nhất của một mẫu từ phân phối đều trên $(0, \theta)$, $\theta > 0$, là một thống kê đầy đủ.
:::

::: exercise exr:smod-shifted {level=2}
Một mẫu cỡ $n \ge 2$ có mật độ $b e^{-b(x - a)}$ với $x > a$, trong đó $a \in \mathbb{R}$ và $b > 0$ chưa biết. Chứng minh rằng $X_{(1)}$ và $\sum_i (X_i - X_{(1)})$ độc lập.
:::

::: exercise exr:smod-bounded-only {level=2}
Với $0 < \theta < 1$, cho $P_\theta(X = -1) = \theta$ và $P_\theta(X = x) = (1 - \theta)^2 \theta^x$ với $x = 0, 1, 2, \ldots$ Chứng minh rằng $X$ đầy đủ bị chặn và không đầy đủ.
:::

::: exercise exr:smod-space-shapes {level=3}
Cho $\mu$ là độ đo Lebesgue trên $\mathbb{R}$ và $T(x) = x$. Tìm các hàm $h > 0$ để $\Xi$ là $[-1, 1]$, $(-1, 1]$ và $\{0\}$.
:::

::: exercise exr:smod-double-exponential {level=3}
Cho một mẫu từ mật độ $\frac12 e^{-\lvert x - \theta \rvert}$, $\theta \in \mathbb{R}$. Chứng minh rằng mẫu đã sắp xếp là đủ cực tiểu.
:::

::: exercise exr:smod-subfamily {level=3}
Trên $\{0, 1, 2, 3\}$ cho $P_1 = (\frac12, \frac12, 0, 0)$, $P_2 = (\frac13, \frac23, 0, 0)$ và $P_3 = (0, 0, \frac12, \frac12)$. Chứng minh rằng $T(x) = x$ là đủ cho $\{P_1, P_2, P_3\}$ và đủ cực tiểu cho $\{P_1, P_2\}$, nhưng không đủ cực tiểu cho cả ba phân phối. Giả thiết nào của @thm:smod-minimal-ratio không được thỏa mãn? Tìm một thống kê đủ cực tiểu.
:::

::: exercise exr:smod-koopman {level=4 source=barndorffnielsenpedersen1968}
Cho $\mathcal{P}$ là một họ các phân phối có mật độ dương $p_P$ trên một khoảng mở $I$, mỗi mật độ có đạo hàm liên tục, và cho $P_0 \in \mathcal{P}$. Với một $n \ge 2$ nào đó, cho $T \colon I^n \to \mathbb{R}$ liên tục, sao cho với mỗi $P$, tỉ số $\prod_i p_P(x_i)/p_{P_0}(x_i)$ là một hàm của $T(x)$ tại mọi $x \in I^n$. Đặt $q_P = \ln(p_P/p_{P_0})$.

1. Chứng minh rằng không hàm thực liên tục nào trên một hình tròn mở là đơn ánh.
2. Chứng minh rằng $q_P'(x) \, q_R'(y) = q_P'(y) \, q_R'(x)$ với mọi $P, R \in \mathcal{P}$ và $x, y \in I$.
3. Suy ra rằng $\mathcal{P}$ là một họ mũ với một thống kê.
:::

::: exercise exr:smod-fit-compute {level=2 compute=true}
Tạo $100{,}000$ bộ mới gồm mười số đếm với tổng $36$ bằng @alg:smod-resample. Tìm giá trị $p$ của kiểm định độ phù hợp mà quy tắc là bác bỏ khi phương sai của mười số đếm trong @eq:smod-counts lớn. Bạn kết luận gì?
:::

::: exercise exr:smod-lean {level=2 lean=true}
Với $\mathcal{X}$ hữu hạn, mệnh đề $h$ nói rằng $T$ là đủ. Hãy chứng minh trong Lean rằng một hàm đơn ánh của $T$ cũng là đủ. Một tên hữu ích là `Function.Injective.eq_iff`.

```lean
example {Θ X 𝒯 𝒱 : Type*} [Fintype X] [DecidableEq 𝒯] [DecidableEq 𝒱]
    (P : Θ → X → ℝ) (T : X → 𝒯) (f : 𝒯 → 𝒱) (hf : Function.Injective f)
    (h : ∃ κ : 𝒯 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with T y = T x, P θ y) * κ (T x) x) :
    ∃ κ : 𝒱 → X → ℝ, ∀ θ x,
      P θ x = (∑ y with f (T y) = f (T x), P θ y) * κ (f (T x)) x := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng mười lần tung đồng xu và một bộ bài để giải thích một thống kê đủ giữ lại gì và bỏ đi gì.
- **Thảo luận.** Một phòng thí nghiệm chỉ lưu trung bình và phương sai của mỗi loạt đo. Với những mô hình nào thì không mất gì? Điều gì không còn kiểm tra được nữa?
- **Dự án.** Chọn một bảng số đếm từ một tờ báo hoặc một báo cáo. Dùng @alg:smod-resample để kiểm định xem một phân phối Poisson với một cường độ có phù hợp hay không, một lần với phương sai và một lần với một thống kê của riêng bạn.
