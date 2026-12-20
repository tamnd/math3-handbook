---
title: Lời giải
source: content/N10-dynamical-systems/12-area-preserving/solutions.md
source_hash: "7000dbc3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:apm-liouville
1. $T_K = S_2 \circ S_1$ với cú đá $S_1(\theta, r) = (\theta, r + K\sin\theta)$ và chuyển động tự do $S_2(\theta, r) = (\theta + r, r)$. Các nghịch đảo là $(\theta, r - K\sin\theta)$ và $(\theta - r, r)$.
2. Có, định thức của nó bằng $1$. Không: đường tròn đơn vị đi tới elip $x^2/4 + 4y^2 = 1$.
3. Khi đó $\beta = 4\pi$, và $P$ là ánh xạ đồng nhất.
:::

::: answer chk:apm-symplectic
1. Có, $\det = 9 - 8 = 1$. Vết bằng $6 > 2$, nên nó là hyperbolic, với các trị riêng $3 \pm 2\sqrt2$.
2. Theo định lý Cayley-Hamilton, $M^2 - tM + I = 0$, nên $M^2 = -I$ và $M^4 = I$.
3. $J^{\mathsf T} = -J = J^{-1}$, nên $J^{\mathsf T} J J = J$. Với $m = 1$, các trị riêng là $\pm i$.
:::

::: answer chk:apm-recurrence
1. $f^n(U)$ nằm trong đĩa bán kính $2^{-n} < \frac34$, nên không điểm nào của $U$ quay về $U$. Ánh xạ nhân diện tích với $\frac14$.
2. Không tập compact $D$ nào với $v(D) > 0$ thỏa $f(D) \subseteq D$, vì $f$ tăng giá trị $x$ lớn nhất trên $D$ thêm $1$.
3. Nếu $0$ hút mọi điểm gần nó thì do tính tuyến tính, $A^n \mathbf{x} \to 0$ với mọi $\mathbf{x}$, nên $A^n \to 0$. Nhưng $\det A^n = 1$.
:::

::: answer chk:apm-twist
1. Không, $\partial\theta'/\partial r = -1$. Nghịch đảo $(\theta + r, r)$ của nó là $T_0$, một ánh xạ xoắn.
2. $h = \frac12 (\theta' - \theta)^2$, với $\partial_1 \partial_2 h = -1$. @eq:apm-euler-lagrange đọc là $\theta_{k+1} - 2\theta_k + \theta_{k-1} = 0$, nên $\theta_k = \theta_0 + kr$.
3. Kiểu $0/1$: $r = 0$ và $\sin\theta = 0$, tức các điểm $(0, 0)$ và $(\pi, 0)$. Kiểu $1/1$: $(0, 2\pi)$ và $(\pi, 2\pi)$.
:::

::: answer chk:apm-kam
1. Các đường tròn $r = 2\pi/3 + 2\pi k$. Mọi điểm trên chúng có chu kỳ $3$.
2. Với $\omega = p_0/q_0$, cách chọn $p = p_0$, $q = q_0$ cho $0$ ở vế trái của @eq:apm-diophantine.
3. $M = DT_K(0, 0)$ có vết $2 + K$, nên $R = -K/4$.
:::

::: answer chk:apm-billiards
1. Các quỹ đạo với $\alpha/\pi = p/q$ tối giản có chu kỳ $q$. Nếu $\alpha/\pi$ vô tỉ thì các điểm nảy trù mật trên đường tròn theo @thm:orb-irrational-rotation, nhưng các dây cung nằm ngoài đường tròn bán kính $\cos\alpha$, nên không quỹ đạo nào trù mật trên bàn.
2. Qua tiêu điểm $(c, 0)$ với $c^2 = a^2 - b^2$, ta có $d = c v_2$, nên $\lambda = b^2 v_1^2 + a^2 v_2^2 - c^2 v_2^2 = b^2$.
3. Nó bảo toàn diện tích $ds \, dp$, nên chứng minh của @prop:apm-no-attractor áp dụng được trên mặt trụ.
:::

::: answer chk:apm-chaos
1. Theo @thm:apm-poincare-section, ánh xạ bảo toàn diện tích, nên tích các nhân tử bằng $1$, không phải $6$.
2. $DH = \begin{pmatrix} -2ax & 1 \\ b & 0 \end{pmatrix}$ có định thức $-b = 1$.
3. Không quỹ đạo nào: mọi quỹ đạo nằm trên một đường mức của $J$.
:::

## Bài tập

::: solution exr:apm-symplectic-test
Các định thức là $1$, $1$, $1$ và $3$, nên ba ma trận đầu là symplectic. Ma trận thứ nhất có vết $4$ và là hyperbolic, với các trị riêng $2 \pm \sqrt3$. Ma trận thứ hai có vết $2$ và là parabolic. Ma trận thứ ba có vết $1$ và là eliptic, với $\beta = \pi/3$.
:::

::: solution exr:apm-pi-type
$DT_K(\pi, 0) = \begin{pmatrix} 1 - K & 1 \\ -K & 1 \end{pmatrix}$ có vết $2 - K$. Điểm này là eliptic khi $0 < K < 4$, với $\cos\beta = 1 - K/2$, và parabolic tại $K = 4$ với trị riêng kép $-1$. Khi $K > 4$ nó là hyperbolic với hai trị riêng âm. Khi $K$ vượt qua $4$, các trị riêng $e^{\pm i\beta}$ gặp nhau tại $-1$ và tách ra dọc theo nửa trục âm.
:::

::: solution exr:apm-circle-two
$B(s, \alpha) = (s + 2\alpha, \alpha)$ có chu kỳ $2$ khi $4\alpha \in 2\pi\mathbb{Z}$, nên $\alpha = \pi/2$: mọi đường kính là một quỹ đạo chu kỳ $2$. $DB = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, nên $DB^2 = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$, với vết $2$: parabolic.
:::

::: solution exr:apm-inverse
Từ $\theta' = \theta + r'$ và $r' = r + K\sin\theta$ ta được $\theta = \theta' - r'$ và $r = r' - K\sin(\theta' - r')$. Vậy $T_K^{-1}(\theta, r) = (\theta - r, \ r - K\sin(\theta - r))$. Với $c = \cos(\theta - r)$, ma trận Jacobi là $\begin{pmatrix} 1 & -1 \\ -Kc & 1 + Kc \end{pmatrix}$, có định thức $1 + Kc - Kc = 1$, và $\partial\theta'/\partial r = -1$.
:::

::: solution exr:apm-origin
$DT_K(0, 0) = \begin{pmatrix} 1 + K & 1 \\ K & 1 \end{pmatrix}$ có vết $2 + K$. Các trị riêng là các nghiệm của $\lambda^2 - (2 + K)\lambda + 1$, tức là $\lambda = \big(2 + K \pm \sqrt{K^2 + 4K}\big)/2$. Khi $K > 0$, vết lớn hơn $2$, và điểm này là hyperbolic với các trị riêng dương. Khi $-4 < K < 0$, vết nằm trong $(-2, 2)$, và điểm này là eliptic.
:::

::: solution exr:apm-pendulum
1. Trường $(v, -\sin\theta)$ có độ phân kỳ $0$, nên theo @thm:dep-liouville, $\varphi_t$ bảo toàn diện tích. Nó là dòng của $H = \frac12 v^2 - \cos\theta$.
2. Tại một điểm bất động, $D\varphi_t = e^{tA}$ với $A$ là ma trận của phần tuyến tính (@thm:dep-differentiable). Tại $(0, 0)$, $A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $e^{tA} = \begin{pmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{pmatrix}$, là eliptic trừ khi $t \in \pi\mathbb{Z}$, khi đó nó bằng $\pm I$ và là parabolic. Tại $(\pi, 0)$, $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $e^{tA} = \begin{pmatrix} \cosh t & \sinh t \\ \sinh t & \cosh t \end{pmatrix}$, là hyperbolic khi $t \ne 0$ với các trị riêng $e^{\pm t}$.
3. $\varphi_t$ là một vi phôi bảo toàn diện tích của mặt phẳng, nên @prop:apm-no-attractor áp dụng được.
:::

::: solution exr:apm-flip
Lấy $\theta_0 = \pi + u$, $\theta_1 = \pi - u$ và $\theta_{k+2} = \theta_k$. @eq:apm-lagrange tại $k = 0$ đọc là $2\theta_1 - 2\theta_0 = K\sin\theta_0$, tức là $-4u = -K\sin u$, và tại $k = 1$ nó cho cùng đẳng thức. Các xung lượng là $r_0 = 2u$ và $r_1 = -2u$, và quả thật $T_K(\pi + u, 2u) = (\pi - u, -2u)$. Hàm $\sin u / u$ giảm từ $1$ xuống $0$ trên $(0, \pi)$, nên $\sin u / u = 4/K$ có nghiệm trong khoảng đó khi và chỉ khi $K > 4$, và khi đó có đúng một nghiệm.
:::

::: solution exr:apm-joachimsthal
1. $\langle A(x + \tau v), x + \tau v \rangle = 1 + 2\tau\langle Ax, v \rangle + \tau^2 \langle Av, v \rangle$ bằng $1$ với $\tau = 0$ và với $\tau > 0$ đã cho. Khi đó $\langle Ax', v \rangle = \langle Ax, v \rangle + \tau\langle Av, v \rangle = -\langle Ax, v \rangle$.
2. Với $n = Ax'$, $v' = v - 2\langle v, n \rangle n / \langle n, n \rangle$, nên $\langle n, v' \rangle = -\langle n, v \rangle$. Do đó $\langle Ax', v' \rangle = -\langle Ax', v \rangle = \langle Ax, v \rangle$.
:::

::: solution exr:apm-ellipse-two
1. Một dây cung chu kỳ $2$ từ $x$ chạy dọc pháp tuyến $Ax$, tới $y = x + \tau Ax$, và phải là pháp tuyến tại $y$, nên $Ay = Ax + \tau A^2 x$ song song với $Ax$. Do đó $A^2 x = (x_1/a^4, x_2/b^4)$ song song với $Ax = (x_1/a^2, x_2/b^2)$. Điều này có nghĩa là $x_1 x_2 (a^{-2} b^{-4} - a^{-4} b^{-2}) = 0$, nên $x_1 x_2 = 0$ vì $a \ne b$, và $x$ nằm trên một trục. Cả hai trục đều vuông góc với elip tại hai đầu của chúng.
2. Elip nằm trong đĩa bán kính $a$, nên trục dài, có độ dài $2a$, là đường kính. Độ rộng theo hướng $u$ là $2\sqrt{a^2 u_1^2 + b^2 u_2^2} \ge 2b$, nên trục ngắn là dây cung hẹp nhất. Trong @fig:apm-billiard-phase, trục ngắn là eliptic và trục dài là hyperbolic.
:::

::: solution exr:apm-ellipse-compute
`Bounce` với `Ellipse{2, 1}` và các điểm xuất phát của @fig:apm-ellipse cho $J = -0.439989324241$, lệch $3.5 \times 10^{-14}$ qua $1000$ lần nảy, và $J = -0.681119179680$, lệch $1.3 \times 10^{-14}$. Khi đó $\lambda = 0.774362$ và $1.855693$, và hàm `Tangency`, phép thử trong chứng minh của @prop:apm-ellipse-caustic, cho nhiều nhất $1.7 \times 10^{-13}$ và $4.9 \times 10^{-14}$. Hai quỹ đạo cách nhau $10^{-10}$ cách nhau $8.22 \times 10^{-9}$ sau $40$ lần nảy trong elip, và cách nhau $2.82$ trong bàn sân vận động.
:::

::: solution exr:apm-lean
```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Matrix

/-- The Jacobian of the standard map has determinant one. -/
theorem standard_jacobian_det (K θ : ℝ) :
    !![1 + K * Real.cos θ, 1; K * Real.cos θ, 1].det = 1 := by
  rw [Matrix.det_fin_two_of]
  ring
```

`Matrix.det_fin_two_of` viết định thức của `!![a, b; c, d]` thành `a * d - b * c`, và `ring` chứng minh $(1 + Kc) - Kc = 1$. Tệp đã được kiểm tra với Mathlib.
:::

::: solution exr:apm-eigenvalues-proof
Phần 1: $\det(M^{\mathsf T} J M) = (\det M)^2 \det J$ và $\det J = 1$, nên $\det M = \pm 1$. Nhân $M^{\mathsf T} J M = J$ với $J^{-1}$ bên trái và với $M^{-1}$ bên phải cho $M^{-1} = J^{-1} M^{\mathsf T} J$.

Phần 2: theo phần 1, $M^{-1}$ có cùng đa thức đặc trưng với $M^{\mathsf T}$, tức là đa thức đặc trưng của $M$. Vậy $\lambda$ và $1/\lambda$ là các trị riêng của $M$ với cùng bội, vì $\lambda \ne 0$. Vì $M$ thực, $\bar\lambda$ cũng là một trị riêng, với cùng bội.
:::

::: solution exr:apm-recurrence-flow
1. Chứng minh của @thm:apm-recurrence chỉ dùng việc $f$ là đơn ánh và bảo toàn thể tích Jordan của các tập đo được Jordan, điều này đúng trong $\mathbb{R}^n$ theo @thm:change-of-variables.
2. Theo @thm:dep-liouville, ánh xạ thời gian một $\varphi_1$ bảo toàn thể tích. Cho $E$ là tập các điểm của $D$ mà quỹ đạo dưới $\varphi_1$ không bao giờ quay về trong khoảng cách $\varepsilon$. Theo phần 1, mỗi tập con compact đo được Jordan $U$ của $E$ có đường kính nhỏ hơn $\varepsilon$ thỏa $v(U) = 0$. Vậy $E$ có thể tích trong bằng $0$, với mỗi $\varepsilon$.
:::

::: solution exr:apm-generating-converse
Viết $F = (X, Z)$, và $y = Y(x, x')$, $y' = Y'(x, x')$ gần một điểm.

1. Ta cần $\partial_1 h = -Y$ và $\partial_2 h = Y'$. Trên một đĩa, một hàm $h$ như vậy tồn tại khi và chỉ khi các đạo hàm riêng hỗn hợp bằng nhau, $\partial(-Y)/\partial x' = \partial Y'/\partial x$.
2. Từ $X(x, Y(x, x')) = x'$ ta được $\partial Y/\partial x' = 1/X_y$ và $\partial Y/\partial x = -X_x/X_y$. Vì $Y'(x, x') = Z(x, Y(x, x'))$, ta có $\partial Y'/\partial x = Z_x - Z_y X_x / X_y = -\det DF / X_y$. Vậy điều kiện của phần 1 đọc là $-1/X_y = -\det DF / X_y$, tức là $\det DF = 1$.
:::

::: solution exr:apm-period-three
1. Chu vi $L(s_0, s_1) + L(s_1, s_2) + L(s_2, s_0)$ liên tục trên một tập compact các bộ ba, nên nó đạt giá trị lớn nhất. Một tam giác suy biến có chu vi nhiều nhất $2d$, với $d$ là đường kính, trong khi một tam giác dựng trên một đường kính có chu vi lớn hơn, theo bất đẳng thức tam giác. Vậy giá trị lớn nhất đạt tại ba điểm phân biệt, theo thứ tự ngược kim đồng hồ sau khi đặt lại tên. Tại đó mỗi đạo hàm riêng bằng không, đây là @eq:apm-euler-lagrange với $h = -L$. Vậy theo @thm:apm-generating-function và @prop:apm-billiard-area, tam giác là một quỹ đạo, và nó quấn một vòng.
2. Trong đường tròn, các tam giác lớn nhất là các tam giác đều, với $\alpha = \pi/3$, và mọi điểm của đường tròn là đỉnh của một tam giác như vậy.
:::

::: solution exr:apm-greene-compute
`PeriodicOrbit` và `Residue` tái tạo bảng của @sec:apm-kam. Thặng dư của quỹ đạo kiểu $144/233$ là $0.001038$ tại $K = 0.95$ và $388$ tại $K = 1$. Phương pháp chia đôi trên $[0.95, 1]$ cho thặng dư $0.25$ cho $K = 0.971637$, gần với giá trị của Greene.
:::

::: solution exr:apm-last-geometric
1. Trong bản phác thảo ở @sec:apm-kam, diện tích tham gia qua các diện tích bằng nhau phía dưới $C$ và $F(C)$; không có nó, $F(C)$ có thể nằm hoàn toàn phía trên $C$. Birkhoff dùng diện tích theo cùng cách: một ánh xạ như vậy không thể đẩy một đường cong đóng đi vòng quanh hình vành khăn hẳn về một phía của chính nó.
2. $F(\theta, r) = (\theta + r - \frac12, \ r + \frac18 r(1 - r))$. Một điểm bất động cần $r(1 - r) = 0$, nhưng trên $r = 0$ và $r = 1$ ánh xạ quay một góc $\mp\frac12$. Nó không bảo toàn diện tích.
:::

::: solution exr:apm-chirikov
1. $H = \frac12 r^2 + K\cos\theta$ cho $\theta' = r$ và $r' = K\sin\theta$. Điểm yên ngựa tại $\theta = 0$ có $H = K$. Trên đường phân lưu, $\frac12 r^2 = K(1 - \cos\theta)$, đạt lớn nhất tại $\theta = \pi$, nơi $r^2 = 4K$.
2. Các miền đạt tới $2\sqrt K$ và $2\pi - 2\sqrt K$, nên chúng chồng lên nhau khi $4\sqrt K > 2\pi$, tức là $K > \pi^2/4 = 2.47$. Giá trị này lớn hơn hai lần $0.9716$. Chirikov cải thiện nó bằng cách tính đến các cộng hưởng bậc cao hơn và độ rộng của các lớp hỗn loạn [@chirikov1979].
:::
