---
title: Bài tập
source: content/N10-dynamical-systems/12-area-preserving/exercises.md
source_hash: "f1e593b7"
translator: agent
reviewed_by: ""
---

::: exercise exr:apm-symplectic-test {level=1}
Trong các ma trận
$$ \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix}, \quad \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} $$
những ma trận nào là symplectic? Tìm kiểu của mỗi ma trận symplectic theo @prop:apm-trace.
:::

::: exercise exr:apm-pi-type {level=1}
Tìm kiểu của điểm bất động $(\pi, 0)$ của ánh xạ chuẩn $T_K$ với mọi $K > 0$. Điều gì xảy ra với các trị riêng của nó khi $K$ vượt qua $4$?
:::

::: exercise exr:apm-circle-two {level=1}
Tìm mọi quỹ đạo chu kỳ $2$ của bàn bi-a trong đường tròn bán kính $1$. Tính đạo hàm của $B^2$ tại một trong các quỹ đạo đó trong tọa độ $(s, \alpha)$, và tìm kiểu của nó.
:::

::: exercise exr:apm-inverse {level=2}
Tìm nghịch đảo của ánh xạ chuẩn $T_K$, kiểm tra rằng định thức Jacobi của nó bằng $1$, và chứng minh rằng nó thỏa mãn $\partial\theta'/\partial r < 0$, nên nó xoắn theo chiều ngược lại.
:::

::: exercise exr:apm-origin {level=2}
Tìm các trị riêng của $DT_K$ tại điểm bất động $(0, 0)$, và kiểu của điểm đó khi $K > 0$ và khi $-4 < K < 0$.
:::

::: exercise exr:apm-pendulum {level=2}
Cho $\varphi_t$ là dòng của con lắc $\theta' = v$, $v' = -\sin\theta$.

1. Chứng minh rằng $\varphi_t$ bảo toàn diện tích với mọi $t$.
2. Tìm $D\varphi_t$ tại các điểm bất động $(0, 0)$ và $(\pi, 0)$, và kiểu của chúng.
3. Chứng minh rằng $\varphi_t$ không có điểm bất động hút.
:::

::: exercise exr:apm-flip {level=2}
Cho $K > 0$. Chứng minh rằng phép nâng của $T_K$ có một quỹ đạo kiểu $0/2$ với các góc $\theta_k = \pi + (-1)^k u$, $u \in (0, \pi)$, khi và chỉ khi $K > 4$, và khi đó $4u = K\sin u$. So sánh với @exr:apm-pi-type.
:::

::: exercise exr:apm-joachimsthal {level=2}
Cho $A = \operatorname{diag}(1/a^2, 1/b^2)$, cho $x$ nằm trên elip $\langle Ax, x \rangle = 1$, và cho $v$ là một vectơ đơn vị với $\langle Ax, v \rangle < 0$.

1. Chứng minh rằng dây cung từ $x$ theo $v$ kết thúc tại $x' = x + \tau v$ với $\tau = -2\langle Ax, v \rangle / \langle Av, v \rangle$, và rằng $\langle Ax', v \rangle = -\langle Ax, v \rangle$.
2. Pháp tuyến của elip tại $x'$ là $Ax'$. Chứng minh rằng vận tốc phản xạ $v'$ thỏa $\langle Ax', v' \rangle = -\langle Ax', v \rangle$, và suy ra rằng $J$ không đổi dọc theo mọi quỹ đạo.
:::

::: exercise exr:apm-ellipse-two {level=2}
1. Chứng minh rằng hai trục của elip $x_1^2/a^2 + x_2^2/b^2 = 1$, $a > b$, là các quỹ đạo chu kỳ $2$, và không có quỹ đạo nào khác như vậy.
2. Trục nào là đường kính và trục nào là dây cung hẹp nhất của @thm:apm-billiard-two-periodic? Theo @fig:apm-billiard-phase, trục nào là eliptic?
:::

::: exercise exr:apm-ellipse-compute {level=2 compute=true}
Viết ánh xạ bi-a của elip $x_1^2/4 + x_2^2 = 1$ như trong @alg:apm-billiard. Theo dõi các quỹ đạo của @fig:apm-ellipse trong $1000$ lần nảy, kiểm tra rằng $J$ thay đổi ít hơn $10^{-12}$, và thử mọi dây cung với tụ quang của @prop:apm-ellipse-caustic. Gói `symplectic` cho $J = -0.439989324241$ và $-0.681119179680$. Lặp lại với hai quỹ đạo cách nhau $10^{-10}$, trong elip và trong bàn sân vận động.
:::

::: exercise exr:apm-lean {level=2 lean=true}
Chứng minh trong Lean rằng ma trận Jacobi `!![1 + K * Real.cos θ, 1; K * Real.cos θ, 1]` của ánh xạ chuẩn có định thức $1$, dùng `Matrix.det_fin_two_of` và `ring`.
:::

::: exercise exr:apm-eigenvalues-proof {level=3}
Chứng minh các phần 1 và 2 của @thm:apm-eigenvalues với mọi $m$. Với phần 2, so sánh các đa thức đặc trưng của $M$ và của $M^{-1} = J^{-1} M^{\mathsf T} J$.
:::

::: exercise exr:apm-recurrence-flow {level=3}
Cho $f$ là một vi phôi của $\mathbb{R}^n$ với $\det Df = 1$, biến một tập bị chặn đo được Jordan $D$ vào chính nó.

1. Chứng minh @thm:apm-recurrence cho $f$, với thể tích thay cho diện tích.
2. Cho $X$ là một trường vectơ lớp $C^1$ trên $\mathbb{R}^n$ với $\operatorname{div} X = 0$, có dòng biến $D$ vào chính nó. Dùng @thm:dep-liouville để chứng minh rằng hầu hết mọi điểm của $D$, theo nghĩa thể tích Jordan, quay về gần chính nó.
:::

::: exercise exr:apm-generating-converse {level=3}
Cho $F(x, y) = (x', y')$ thuộc lớp $C^2$ với $\partial x'/\partial y > 0$, sao cho gần mỗi điểm, $y$ và $y'$ là các hàm của $(x, x')$.

1. Chứng minh rằng gần mỗi điểm có một hàm $h$ với $y = -\partial_1 h$ và $y' = \partial_2 h$ khi và chỉ khi $-\partial y/\partial x' = \partial y'/\partial x$.
2. Chứng minh rằng điều này đúng khi và chỉ khi $\det DF = 1$. Đây là chiều đảo của @thm:apm-generating-function.
:::

::: exercise exr:apm-period-three {level=3}
Cho $\Gamma$ là một bàn của @def:apm-billiard.

1. Chứng minh rằng một tam giác nội tiếp trong $\Gamma$ có chu vi lớn nhất là một quỹ đạo chu kỳ $3$ quấn một vòng quanh bàn.
2. Tìm các tam giác này với đường tròn, và góc $\alpha$ dọc theo chúng.
:::

::: exercise exr:apm-greene-compute {level=3 compute=true}
Tính các quỹ đạo kiểu $F_{n-1}/F_n$ của $T_K$ qua $\theta = \pi$, với $F_n$ là các số Fibonacci tới $377$, bằng phương pháp Newton áp dụng cho @eq:apm-lagrange, và các thặng dư @eq:apm-residue của chúng. Kiểm tra bảng của @sec:apm-kam, và bằng phương pháp chia đôi, tìm giá trị của $K$ tại đó thặng dư của quỹ đạo kiểu $144/233$ bằng $0.25$.
:::

::: exercise exr:apm-last-geometric {level=4 source=birkhoff1913a}
Đọc chứng minh của Birkhoff cho định lý hình học cuối cùng của Poincaré.

1. Chứng minh dùng tính bảo toàn diện tích của $F$ ở đâu?
2. Đưa ra một phép đồng phôi của hình vành khăn $\mathbb{S} \times [0, 1]$ quay hai đường tròn biên của nó theo hai chiều ngược nhau, như trong @rem:apm-poincare-birkhoff, mà không có điểm bất động nào.
:::

::: exercise exr:apm-chirikov {level=4 source=chirikov1979}
Gần $r = 0$, ánh xạ chuẩn gần với ánh xạ thời gian một của con lắc $H = \frac12 r^2 + K\cos\theta$.

1. Chứng minh rằng đường phân lưu của con lắc này đạt tới $|r| = 2\sqrt K$.
2. Điều tương tự đúng gần $r = 2\pi$. Chứng minh rằng hai miền của đường phân lưu chồng lên nhau khi $K > \pi^2/4$, và so sánh với giá trị $0.9716$ của Greene. Đọc cách Chirikov cải thiện ước lượng này.
:::
