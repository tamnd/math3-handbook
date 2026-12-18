---
title: Bài tập
source: content/N6-measure/01-riemann-not-enough/exercises.md
source_hash: "88f81ed6"
translator: agent
reviewed_by: ""
---

::: exercise exr:riem-step-sums {level=1}
Cho $\varphi$ trên $[0, 5]$ nhận các giá trị $3$, $1$, $4$, $1$, $2$ trên các mảnh $[0, 1)$, $[1, 2)$, $[2, 3)$, $[3, 4)$, $[4, 5]$.

1. Tính $\int_0^5 \varphi$ dưới dạng một tổng Riemann và dưới dạng một tổng Lebesgue với các mức $0, 1, 2, 3, 4, 5$.
2. Tính tổng Lebesgue dưới và trên với các mức $0, 2.5, 5$, và kiểm tra @prop:riem-slicing-step.
:::

::: exercise exr:riem-square-slices {level=1}
Cho $f(x) = x^2$ trên $[-1, 2]$. Tìm tập $\{f > t\}$ và độ dài của nó với $t = -1$, $0$, $\frac14$, $1$ và $4$.
:::

::: exercise exr:riem-dirichlet-double-limit {level=1}
Cho $g_{m,n}(x) = (\cos(m! \, \pi x))^{2n}$.

1. Với $m$ cố định, tìm $\lim_{n \to \infty} g_{m,n}(x)$.
2. Chứng minh rằng $\lim_{m \to \infty} \lim_{n \to \infty} g_{m,n}(x) = D(x)$ với mọi $x \in [0, 1]$, trong đó $D$ là hàm Dirichlet.
:::

::: exercise exr:riem-monotone-limits {level=2}
Cho $S$ là tập Cantor béo của N3 (@prop:leb-fat-cantor), và $\psi_k(x) = \max(0, 1 - k \operatorname{dist}(x, S))$ trên $[0, 1]$. Chứng minh rằng $\psi_k$ liên tục, rằng $\psi_k$ giảm tới $\mathbf{1}_S$, và rằng $\mathbf{1}_S$ không khả tích Riemann.
:::

::: exercise exr:riem-countable-null {level=2}
Cho $x_1, x_2, \dots$ là một dãy số thực bất kỳ và $\varepsilon > 0$. Chứng minh rằng các khoảng có độ dài $\varepsilon 2^{-n-1}$ với tâm tại $x_n$ có tổng độ dài $\varepsilon / 2$, và suy ra rằng một tập đếm được có độ đo không. Với $\varepsilon = \frac1{10}$, liệt kê năm khoảng đầu tiên ứng với thứ tự $0, 1, \frac12, \frac13, \frac23$ của @alg:riem-rationals.
:::

::: exercise exr:riem-thomae-slices {level=2}
Cho $T$ là hàm Thomae trên $[0, 1]$: $T(p/q) = 1/q$ với phân số tối giản $p/q$ và $T(x) = 0$ với $x$ vô tỉ. Chứng minh rằng $\{T \ge t\}$ hữu hạn với $t > 0$. Tính tổng Lebesgue dưới và trên với các mức $k/m$, $k = 0, \dots, m + 1$, và chứng minh rằng chúng dần tới $\int_0^1 T = 0$.
:::

::: exercise exr:riem-finite-unions {level=2}
Cho $\mathcal{E}$ là họ các hợp hữu hạn của các khoảng bị chặn. Với $E \in \mathcal{E}$ được viết thành hợp rời của các khoảng $I_1, \dots, I_n$, đặt $|E| = \sum_j |I_j|$.

1. Chứng minh rằng $|E|$ không phụ thuộc vào cách chọn các khoảng. (Gợi ý: $|E| = \int \mathbf{1}_E$.)
2. Chứng minh rằng $|\cdot|$ cộng tính hữu hạn và bất biến tịnh tiến trên $\mathcal{E}$.
3. Chứng minh rằng $\mathcal{E}$ không đóng với hợp đếm được.
:::

::: exercise exr:riem-compute {level=2 compute=true}
Dùng gói `examples/N6/slices` của @alg:riem-lebesgue-sum, hoặc chương trình của riêng bạn. Với $f(x) = x^2$ trên $[0, 1]$ và các mức $k/m$, $k = 0, \dots, m + 1$:

1. Tính tổng Lebesgue dưới và trên với $m = 10$, $100$, $1000$, và các tổng Riemann trái và trung điểm với $m$ mảnh.
2. Chứng minh rằng tổng Lebesgue dưới chính xác bằng $\frac1m \sum_{j=1}^{m-1} \left(1 - \sqrt{j/m}\right)$, và so sánh sai số của nó với sai số của tổng Riemann trái.
:::

::: exercise exr:riem-lean {level=2 lean=true}
Trong Lean với Mathlib, `volume` là độ đo Lebesgue trên `ℝ`. Hãy chứng minh:

1. một tập đếm được có độ đo không;
2. `volume ((fun x => x + a) ⁻¹' s) = volume s` với mọi tập `s` và số thực `a`;
3. tích phân trên `Icc 0 1` của hàm chỉ thị của các số hữu tỉ bằng `0`.
:::

::: exercise exr:riem-vitali-weaker {level=3}
Chứng minh @thm:riem-vitali khi thay L1 bằng đòi hỏi yếu hơn $0 < m([0, 1)) < \infty$. Sau đó chứng minh rằng L2 và L3, cùng với $m([0,1)) = 1$, đã buộc $m(I) = |I|$ với các khoảng có hai đầu mút hữu tỉ.
:::

::: exercise exr:riem-not-complete-direct {level=3}
Cho $S_k$ là các bước dựng của tập Cantor béo $S$ và $\varphi_k = \mathbf{1}_{S_k}$.

1. Chứng minh rằng $(\varphi_k)$ là một dãy Cauchy đối với $d_1$.
2. Cho $g$ khả tích Riemann với $d_1(\varphi_k, g) \to 0$. Chứng minh rằng $g(x) = 0$ tại mỗi điểm $x$ mà $g$ liên tục. (Tại $x \in S$ hãy dùng một khoảng bị bỏ khỏi $S$ ở gần $x$.)
3. Kết luận bằng @thm:leb-criterion và @prop:leb-ae-zero-integral rằng không có $g$ như vậy.
:::

::: exercise exr:riem-vitali-inner {level=3}
Cho $\mathcal{A}$ là một họ các tập con của $\mathbb{R}$ chứa các khoảng và đóng với phép tịnh tiến, phép lấy hiệu và hợp rời đếm được, và cho $m$ trên $\mathcal{A}$ thỏa mãn L1 đến L3. Cho $V$ là một tập Vitali. Chứng minh rằng $m(A) = 0$ với mọi $A \in \mathcal{A}$ có $A \subseteq V$, và rằng $V \notin \mathcal{A}$.
:::

::: exercise exr:riem-lebesgue-sums-converge {level=3}
Cho $f$ liên tục trên $[a, b]$, và cho các mức $y_0 < \dots < y_m$ với $y_0 \le f < y_m$ sao cho mỗi $E_k$ là một hợp hữu hạn các khoảng. Chứng minh rằng tổng Lebesgue dưới và trên lần lượt nằm dưới và trên $\int_a^b f$, và chênh nhau nhiều nhất $\max_k (y_k - y_{k-1}) (b - a)$. Hãy cho một hàm liên tục $f$ trên $[0, 1]$ mà $\{f = 0\}$ không phải là một hợp hữu hạn các khoảng.
:::

::: exercise exr:riem-vitali-note {level=4 source=vitali1905}
Ghi chú năm 1905 của Vitali chứng minh định lý cho các điểm của một đoạn thẳng, với các phép tịnh tiến được lấy vòng quanh đoạn thẳng như vòng quanh một đường tròn. Hãy dựng lại lập luận của ông theo ký hiệu của @fig:riem-vitali-circle, và cho biết ông dùng quy tắc nào của @sec:riem-length thay cho L1.
:::

::: exercise exr:riem-lebesgue-problem {level=4 source=lebesgue1902}
Lebesgue đặt bài toán độ đo như sau: gán cho mỗi tập bị chặn $E \subseteq \mathbb{R}$ một số $m(E) \ge 0$ sao cho các tập tương đẳng có độ đo bằng nhau, một hợp rời đếm được có độ đo bằng tổng các độ đo, và $m([0, 1]) = 1$. Chứng minh rằng các điều kiện này kéo theo L1 với các khoảng bị chặn, trước hết với $[0, 1/n)$, rồi với các khoảng có hai đầu mút hữu tỉ, rồi với mọi khoảng. Sau đó cho biết Lebesgue hạn chế các tập ở chỗ nào để tránh @thm:riem-vitali.
:::
