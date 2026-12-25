---
title: Bài tập
source: content/G4-manifolds/01-smooth-manifolds/exercises.md
source_hash: "9145773a"
translator: agent
reviewed_by: ""
---

::: exercise exr:smf-circle-graph {level=1}
Đường tròn $S^1$ có bốn bản đồ đồ thị $\gamma_2^+(x, y) = x$ trên $y > 0$, $\gamma_2^-(x, y) = x$ trên $y < 0$, $\gamma_1^+(x, y) = y$ trên $x > 0$ và $\gamma_1^-(x, y) = y$ trên $x < 0$. Tìm ánh xạ chuyển $\gamma_1^+ \circ (\gamma_2^+)^{-1}$, miền của nó và đạo hàm của nó, và kiểm tra rằng nó là một vi phôi lên ảnh của nó.
:::

::: exercise exr:smf-circle-one-chart {level=1}
Chứng minh rằng $S^1$ không có bản đồ nào với miền $S^1$. Hãy đưa ra hai chứng minh: một bằng tính compact, và một bằng tính liên thông sau khi bỏ đi một điểm.
:::

::: exercise exr:smf-gr-small {level=1}
Tìm số chiều của $\mathrm{Gr}(2, \mathbb{R}^4)$, $\mathrm{Gr}(3, \mathbb{R}^5)$ và $\mathrm{Gr}(k, \mathbb{R}^n)$ với $k = n - 1$. Mỗi đa tạp có bao nhiêu bản đồ tọa độ?
:::

::: exercise exr:smf-odd-powers {level=2}
Với một số lẻ $k \ge 1$, cho $\psi_k(t) = t^k$, một bản đồ của $\mathbb{R}$ với miền $\mathbb{R}$. Với những số lẻ $k$ và $m$ nào thì $\psi_k$ và $\psi_m$ tương thích trơn? Các bản đồ này cho bao nhiêu cấu trúc trơn khác nhau trên $\mathbb{R}$?
:::

::: exercise exr:smf-stereo-sn {level=2}
Chứng minh rằng ánh xạ chuyển của hai bản đồ chiếu nổi @eq:smf-stereo-n của $S^n$ là $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$ trên $\mathbb{R}^n \setminus \{ \mathbf{0} \}$. Chứng minh rằng ma trận Jacobi của nó là $\lVert \mathbf{u} \rVert^{-2} \big( I - 2\mathbf{u}\mathbf{u}^{\mathsf T}/\lVert \mathbf{u} \rVert^2 \big)$, và định thức Jacobi của nó là $-\lVert \mathbf{u} \rVert^{-2n}$.
:::

::: exercise exr:smf-circle-charts {level=2}
Chứng minh rằng bản đồ góc $\alpha_\pi$ của $S^1$ (nghịch đảo của $\theta \mapsto (\cos\theta, \sin\theta)$ trên $(-\pi, \pi)$) và bản đồ chiếu nổi $\varphi_N(x, y) = x/(1 - y)$ tương thích trơn. Dùng $\varphi_N(\cos\theta, \sin\theta) = \cos\theta/(1 - \sin\theta)$ và đồng nhất thức $\cos\theta/(1 - \sin\theta) = \tan(\pi/4 + \theta/2)$.
:::

::: exercise exr:smf-rp1 {level=2}
Cho $Q[x : y] = \big( (x^2 - y^2), \ 2xy \big)/(x^2 + y^2)$.

1. Chứng minh rằng $Q$ là một song ánh được định nghĩa tốt từ $\mathbb{R}P^1$ lên $S^1$. Viết $x + iy = re^{i\theta}$ và mô tả $Q$ dưới dạng $\theta \mapsto 2\theta$.
2. Cho $\varphi_1[x : y] = y/x$ và $\varphi_2[x : y] = x/y$ là các bản đồ afin, và cho $\sigma_-(x, y) = y/(1 + x)$ và $\sigma_+(x, y) = y/(1 - x)$ là các bản đồ chiếu nổi của $S^1$ từ các điểm $(-1, 0)$ và $(1, 0)$. Chứng minh rằng $\sigma_- \circ Q \circ \varphi_1^{-1}(s) = s$ và $\sigma_+ \circ Q \circ \varphi_2^{-1}(s) = s$.
3. Kết luận rằng $Q$ chuyển cấu trúc trơn của $\mathbb{R}P^1$ thành cấu trúc trơn của $S^1$.
:::

::: exercise exr:smf-torus-quotient {level=2}
Cho $T = \mathbb{R}^2/\mathbb{Z}^2$, với ánh xạ thương $q$. Với một điểm $\mathbf{a} \in \mathbb{R}^2$, cho $W_{\mathbf{a}}$ là hình vuông mở cạnh $1$ có tâm tại $\mathbf{a}$, và cho $\chi_{\mathbf{a}}$ là nghịch đảo của $q|_{W_{\mathbf{a}}}$, một ánh xạ từ $q(W_{\mathbf{a}})$ vào $W_{\mathbf{a}}$.

1. Chứng minh rằng các bản đồ $\chi_{\mathbf{a}}$ tạo thành một tập bản đồ trơn của $T$, có các ánh xạ chuyển là các phép tịnh tiến theo vectơ của $\mathbb{Z}^2$ trên mỗi mảnh của miền.
2. Chứng minh rằng $E(q(s, t)) = (e^{2\pi i s}, e^{2\pi i t})$ là một song ánh từ $T$ lên $S^1 \times S^1$ chuyển các bản đồ này thành các bản đồ tương thích với tích của các bản đồ góc. Vậy $T$ và $S^1 \times S^1$ là cùng một đa tạp trơn.
:::

::: exercise exr:smf-hemisphere {level=2}
Cho $H = \{ (x, y, z) \in S^2 : z \ge 0 \}$. Tìm các bản đồ của $H$ vào $\mathbb{H}^2$ tại các điểm của xích đạo, chứng minh rằng chúng cùng với bản đồ đồ thị $\gamma_3^+$ tạo thành một tập bản đồ trơn, và chứng minh rằng $\partial H$ là xích đạo.
:::

::: exercise exr:smf-two-subspaces {level=2}
Cho $V$ là một không gian vectơ thực và $A, B$ là các không gian con thực sự. Chứng minh rằng $A \cup B \ne V$. Lấy $\mathbf{a} \in V \setminus A$; nếu $\mathbf{a} \notin B$ thì bạn đã xong, còn trái lại hãy xét $\mathbf{a} + \mathbf{b}$ với một $\mathbf{b}$ thích hợp.
:::

::: exercise exr:smf-gr-dual {level=2}
Cho $D(S) = S^\perp$ với $S$ là một mặt phẳng qua $0$ trong $\mathbb{R}^3$. Chứng minh rằng $D$ là một song ánh từ $\mathrm{Gr}(2, \mathbb{R}^3)$ lên $\mathbb{R}P^2$. Dùng bản đồ của các mặt phẳng $z = ax + by$, lấy từ phân tích với $P$ là mặt phẳng $xy$ và $Q$ là trục $z$. Hãy biểu diễn $D$ trong bản đồ afin $\varphi_3$, và chứng minh rằng nó trơn với nghịch đảo trơn.
:::

::: exercise exr:smf-chart-lemma-conditions {level=3}
Chứng minh rằng không thể bỏ các điều kiện 4 và 5 của @thm:smf-chart-lemma.

1. Dán hai bản sao của $\mathbb{R}$ dọc theo $\mathbb{R} \setminus \{ 0 \}$ bằng ánh xạ đồng nhất, như với đường thẳng có hai gốc. Kiểm tra các điều kiện 1 đến 4, và chứng minh rằng điều kiện 5 không thỏa.
2. Thay vào đó, dán hai bản sao dọc theo $\mathbb{R} \setminus \{ 0 \}$ bằng ánh xạ $t \mapsto 1/t$. Chứng minh rằng điều kiện 5 vẫn không thỏa với họ gồm hai bản đồ, và nó thỏa sau khi bạn thêm thu hẹp của hai bản đồ trên các nghịch ảnh của $(-1, 1)$. Chứng minh rằng kết quả là $S^1$ với các bản đồ chiếu nổi của nó.
3. Tìm một tập hợp với các bản đồ thỏa các điều kiện 1, 2, 3 và 5 nhưng không thỏa điều kiện 4.
:::

::: exercise exr:smf-gr-atlas {level=3}
Trong $\mathrm{Gr}(2, \mathbb{R}^4)$, lấy các bản đồ tọa độ với $I = \{ 1, 2 \}$ và $J = \{ 1, 3 \}$. Bản đồ $I$ đưa mặt phẳng sinh bởi các cột của $X = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ a & b \\ c & d \end{pmatrix}$ tới $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Tìm miền của ánh xạ chuyển từ bản đồ $I$ sang bản đồ $J$ trong các tọa độ này, và tính ánh xạ chuyển.
:::

::: exercise exr:smf-gr-compact {level=3}
Cho $\mathcal{V}$ là tập các ma trận $X$ cỡ $n \times k$ với $X^{\mathsf T} X = I$, và cho $\pi(X)$ là không gian cột của $X$. Chứng minh rằng $\mathcal{V}$ compact, rằng $\pi$ đưa nó lên $\mathrm{Gr}(k, \mathbb{R}^n)$, và rằng $\pi$ liên tục trong các bản đồ tọa độ. Kết luận rằng $\mathrm{Gr}(k, \mathbb{R}^n)$ compact.
:::

::: exercise exr:smf-log-chart {level=3}
Cho $B$ là quả cầu mở bán kính $\pi$ và $F$ là ánh xạ của @prop:smf-so3-ball. Chứng minh rằng $F$ là một phép đồng phôi từ $B$ lên tập $V$ các phép quay có góc nhỏ hơn $\pi$, và rằng $c \circ F(\mathbf{v}) = -\tan(\lVert \mathbf{v} \rVert/2) \, \mathbf{v}/\lVert \mathbf{v} \rVert$. Chứng minh rằng ánh xạ này là một vi phôi từ $B$ lên $\mathbb{R}^3$. Kết luận rằng $(V, F^{-1})$ là một bản đồ trơn của $SO(3)$.
:::

::: exercise exr:smf-product-boundary {level=3}
Cho $M$ là một $n$-đa tạp trơn không có biên. Chứng minh rằng $M \times [0, 1]$ là một đa tạp trơn có biên, với $\partial(M \times [0, 1]) = M \times \{ 0, 1 \}$. Sau đó giải thích vì sao cùng các bản đồ tích đó không làm cho $[0, 1] \times [0, 1]$ thành một đa tạp trơn có biên.
:::

::: exercise exr:smf-riemann {level=4 source=riemann1868}
Đọc Phần I trong bài giảng năm 1854 của Riemann về các giả thuyết của hình học [@riemann1868]. Ông dựng một đa tạp mở rộng $n$ lần từ một đa tạp có ít chiều hơn như thế nào, và ông quy việc xác định một vị trí về $n$ số như thế nào? Những phần nào của @def:smf-smooth-manifold vắng mặt? Riemann cũng nêu tên các đa tạp trong đó một vị trí cần vô hạn số. Hãy đưa ra các ví dụ của ông.
:::

::: exercise exr:smf-whitney {level=4 source=whitney1936}
Đọc phần mở đầu và Mục 1 trong bài báo năm 1936 của Whitney [@whitney1936]. Whitney định nghĩa một đa tạp lớp $C^r$ bằng một tập $M$ và các ánh xạ $\phi_i$ từ quả cầu đơn vị mở vào $M$, với bốn giả thiết $(\alpha)$ đến $(\delta)$. Hãy đối chiếu các giả thiết của ông với các điều kiện của @thm:smf-chart-lemma, và giải thích vai trò của giả thiết $(\gamma)$ của ông. Ông gọi cái gì là “định lý cơ bản thứ nhất”, và ông nêu tên ví dụ nào của chương này trong một chú thích?
:::

::: exercise exr:smf-compute {level=2 compute=true}
Gói `examples/G4/atlas` có tám bản đồ của $S^2$ trong @thm:smf-sphere.

1. Chứng minh rằng ánh xạ chuyển từ bản đồ bắc $\varphi_N$ sang bản đồ đồ thị trên $\gamma_3^+$ là $\mathbf{u} \mapsto 2\mathbf{u}/(\lVert \mathbf{u} \rVert^2 + 1)$ trên tập $\lVert \mathbf{u} \rVert > 1$, và định thức Jacobi của nó là $4(1 - \lVert \mathbf{u} \rVert^2)/(1 + \lVert \mathbf{u} \rVert^2)^3$.
2. So sánh các công thức đóng này với `Transition` và `Jacobian` tại $1000$ điểm ngẫu nhiên của $[-3, 3]^2$, và kiểm tra rằng `Transition` báo có phần chung khi và chỉ khi $\lVert \mathbf{u} \rVert > 1$. Định thức tại $\mathbf{u} = (2, 0)$ bằng bao nhiêu?
3. Chạy `Check` trên mọi cặp có thứ tự của tám bản đồ. Những cặp nào không chồng lên nhau?
:::

::: exercise exr:smf-lean {level=2 lean=true}
Mathlib biến mặt cầu đơn vị của `EuclideanSpace ℝ (Fin 3)` thành một đa tạp trơn mô hình trên $\mathbb{R}^2$, với các bản đồ chiếu nổi. Hãy hoàn thành hai chứng minh: mặt cầu là một đa tạp trơn, và mỗi điểm nằm trong miền của bản đồ `chartAt` của nó.

```lean
open Manifold in
example : IsManifold (𝓡 2) ⊤ (Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) := by
  sorry

example (p : Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1) :
    p ∈ (chartAt (EuclideanSpace ℝ (Fin 2)) p).source := by
  sorry
```
:::

::: lean exr:smf-lean
:::
