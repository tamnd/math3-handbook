---
title: "Bài tập"
source: content/P7-mathematical-statistics/04-optimal-tests/exercises.md
source_hash: "1b8a2ea4"
translator: agent
reviewed_by: ""
---

::: exercise exr:umpt-four-points {level=1}
Phân phối $P$ cho các điểm $1, 2, 3, 4$ các xác suất $0.05, 0.15, 0.3, 0.5$, còn $Q$ cho chúng các xác suất $0.3, 0.3, 0.3, 0.1$. Tìm kiểm định tốt nhất của $P$ đối với $Q$ có kích thước $0.1$, và lực của kiểm định đó.
:::

::: exercise exr:umpt-double-time {level=1}
Hai máy có $3$ và $12$ lần hỏng. Máy thứ hai chạy lâu gấp đôi. Tính giá trị p cho “máy thứ nhất không tốt hơn” đối với “máy thứ nhất có tần suất hỏng nhỏ hơn”.
:::

::: exercise exr:umpt-uniform-errors {level=1}
Cho $P$ là phân phối đều trên $(0, 1)$ và $Q$ là phân phối đều trên $(h, 1 + h)$ với $0 < h < 1$. Tìm tổng nhỏ nhất của hai sai lầm với một quan sát và với $n$ quan sát độc lập.
:::

::: exercise exr:umpt-normal-affinity {level=1}
Chỉ ra rằng độ tương hợp của $N(0, 1)$ và $N(h, 1)$ là $e^{-h^2/8}$. Tính $H^2$ với $h = 0.5$, $1$ và $2$.
:::

::: exercise exr:umpt-ignore {level=2}
Chỉ ra rằng kiểm định $\phi = \alpha$, không dùng đến dữ liệu, là không chệch trong mọi bài toán kiểm định. Chỉ ra rằng với một lần tung đồng xu và $p = \frac12$ đối với $p \ne \frac12$, $0 < p < 1$, đây là kiểm định không chệch duy nhất có kích thước $\alpha$.
:::

::: exercise exr:umpt-exponential-cuts {level=2}
Một quan sát $X$ có mật độ $\lambda e^{-\lambda x}$, $x > 0$. Tìm các phương trình cho các ngưỡng của kiểm định UMPU của $\lambda = 1$ đối với $\lambda \ne 1$. Giải các phương trình này với $\alpha = 0.05$ bằng máy tính, và so sánh hai đuôi.
:::

::: exercise exr:umpt-cauchy {level=2}
Cho $X$ có mật độ $\frac{1}{\pi (1 + (x - \theta)^2)}$. Chỉ ra rằng với $0 < \alpha < 1$, không có kiểm định nào của $\theta = 0$ đối với $\theta > 0$ là UMP.
:::

::: exercise exr:umpt-mcnemar {level=2}
Mỗi cặp trong $n$ cặp cho hai câu trả lời, mỗi câu là “có” hoặc “không”. Bốn xác suất $p_{11}, p_{10}, p_{01}, p_{00}$ đều dương, và $X_{11}, X_{10}, X_{01}, X_{00}$ là các số đếm. Chỉ ra rằng kiểm định UMPU của $p_{10} = p_{01}$ chỉ dùng $X_{10}$, khi biết $X_{10} + X_{01}$. Đây là kiểm định McNemar với các xác suất chính xác [@mcnemar1947]. Kiểm định này cho kết luận gì với $X_{10} = 5$, $X_{01} = 15$ và $\alpha = 0.05$?
:::

::: exercise exr:umpt-rate-ratio {level=2}
Đưa ra một khoảng tin cậy với mức $0.95$ cho tỉ số $\lambda_1/\lambda_2$ của hai cường độ Poisson, từ hai kiểm định một phía có kích thước $0.025$ không rút thăm. Tính khoảng này với $10$ và $22$ lần hỏng trong hai khoảng thời gian bằng nhau.
:::

::: exercise exr:umpt-t-length {level=2}
Tìm một công thức cho độ dài trung bình của khoảng t với mức $0.95$ từ $n$ giá trị có phân phối $N(m, \sigma^2)$. Tính độ dài này với $n = 5$ và $n = 20$, và so sánh với khoảng khi $\sigma$ đã biết.
:::

::: exercise exr:umpt-correlation {level=3}
Cho $(X_i, Y_i)$, $i \le n$, $n \ge 3$, là các cặp chuẩn độc lập với các trung bình, các phương sai và hệ số tương quan $\varrho \in (-1, 1)$ chưa biết. Chỉ ra rằng kiểm định bác bỏ khi $\lvert r \rvert$ lớn, trong đó $r$ là hệ số tương quan của mẫu, là UMPU cho $\varrho = 0$ đối với $\varrho \ne 0$.
:::

::: exercise exr:umpt-two-samples {level=3}
Cho $X_1, \ldots, X_m$ và $Y_1, \ldots, Y_n$ là hai mẫu chuẩn độc lập, $m, n \ge 2$, với các tham số $(\mu, \sigma^2)$ và $(\nu, \tau^2)$. Nhóm gồm mọi ánh xạ $x_i \mapsto c x_i + a$, $y_j \mapsto c y_j + b$ với $c > 0$.

1. Tìm một bất biến cực đại cho dữ liệu, ở ngoài tập không đáng kể mà trên đó mọi $x_i$ bằng nhau.
2. Tìm một bất biến cực đại cho thống kê đủ $(\bar X, \bar Y, S_X, S_Y)$ với hai tổng bình phương, và kiểm định bất biến UMP của $\sigma \le \tau$ đối với $\sigma > \tau$ dựa trên thống kê này.
:::

::: exercise exr:umpt-stein-slow {level=3}
Cho $0 < D(P \Vert Q) < \infty$, giả sử $\ln \frac pq$ không là hằng $P$-hầu chắc chắn, và cho $0 < \alpha_n < 1$ với $\alpha_n \to 0$. Chỉ ra rằng $-\frac1n \ln \beta_n(\alpha_n) \to D(P \Vert Q)$ khi và chỉ khi $\frac1n \ln \alpha_n \to 0$. Gợi ý: với một chiều, hãy khảo sát $\int p^{1 - s} q^s \, d\mu$ ở gần $s = 0$. Với chiều kia, dùng phân phối có mật độ tỉ lệ với $p^{1 - s} q^s$.
:::

::: exercise exr:umpt-hunt-stein {level=4 source=orbanz2024}
Cho $G = \mathbb{R}$ tác động lên $\mathbb{R}^n$ bằng $x \mapsto x + h \mathbf{1}$, $n \ge 2$. Giả sử mọi phân phối $P_\theta$, $\theta \in \Theta_0 \cup \Theta_1$, có mật độ đối với độ đo Lebesgue, và giả sử các phép tịnh tiến ánh xạ mỗi tập $\{P_\theta : \theta \in \Theta_i\}$ lên chính nó. Với một kiểm định $\phi$, đặt $\phi_N(x) = \frac{1}{2N} \int_{-N}^N \phi(x + s \mathbf{1}) \, ds$.

1. Chỉ ra rằng một dãy con của $\phi_N$ hội tụ tới một kiểm định $\phi'$ theo nghĩa $\int \phi_N f \, dx \to \int \phi' f \, dx$ với mọi hàm khả tích $f$.
2. Chỉ ra rằng có thể sửa $\phi'$ trên một tập không đáng kể sao cho $\phi'(x + h \mathbf{1}) = \phi'(x)$ với mọi $x$ và $h$.
3. Chỉ ra rằng $\phi'$ có kích thước trên $\Theta_0$ không vượt quá kích thước của $\phi$, và có lực nhỏ nhất trên $\Theta_1$ ít nhất bằng lực nhỏ nhất của $\phi$.
:::

::: exercise exr:umpt-fisher-size {level=2 compute=true}
Hai nhóm có $20$ bệnh nhân mỗi nhóm và cùng một xác suất thành công $p$. Với gói `examples/P7/umptest`, tính xác suất để kiểm định Fisher không rút thăm bác bỏ ở mức $\alpha = 0.05$, đối với giả thuyết đối là nhóm thứ nhất có xác suất lớn hơn. Xét như một hàm của $p$, xác suất này lớn nhất là bao nhiêu?
:::

::: exercise exr:umpt-lean {level=2 lean=true}
Chứng minh trong Lean phần 1 của @thm:umpt-generalized cho một không gian mẫu hữu hạn. Hai tên có ích là `Finset.sum_nonneg` và `Finset.sum_comm`.

```lean
example {X ι : Type*} [Fintype X] [Fintype ι] (f₀ : X → ℝ) (f : ι → X → ℝ) (k : ι → ℝ)
    (φ ψ : X → ℝ) (hψ : ∀ x, 0 ≤ ψ x ∧ ψ x ≤ 1)
    (h1 : ∀ x, ∑ i, k i * f i x < f₀ x → φ x = 1)
    (h0 : ∀ x, f₀ x < ∑ i, k i * f i x → φ x = 0)
    (hc : ∀ i, ∑ x, φ x * f i x = ∑ x, ψ x * f i x) :
    ∑ x, ψ x * f₀ x ≤ ∑ x, φ x * f₀ x := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:umpt-slices để giải thích vì sao một kiểm định có thể coi tổng của hai số đếm là cố định.
- **Thảo luận.** Một loại thuốc mới không khác thuốc cũ một cách có ý nghĩa thống kê. Điều này có cho thấy hai loại thuốc như nhau không?
- **Dự án.** Lấy một bảng có bốn ô từ một bản tin hoặc một bài báo khoa học. Tính ba giá trị p hai phía. Giá trị p nào đã được dùng?
