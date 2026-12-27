---
title: "Bài tập"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/exercises.md
source_hash: "fdf6dfd7"
translator: agent
reviewed_by: ""
---

::: exercise exr:hmec-polar {level=1}
Một điểm có khối lượng $m$ chuyển động trong mặt phẳng với thế năng $U(r)$. Xuất phát từ $L$ trong tọa độ cực. Tìm $p_r$, $p_\theta$ và $H$, và viết các phương trình Hamilton. Động lượng nào không đổi?
:::

::: exercise exr:hmec-shifted-quadratic {level=1}
Cho $a > 0$. Tìm biến đổi Legendre của $f(v) = \frac12av^2 + bv$ trên $\mathbb{R}$. Lấy biến đổi của kết quả một lần nữa rồi so sánh.
:::

::: exercise exr:hmec-natural {level=1}
Từ hàm năng lượng $E = \sum v^i\,\partial L/\partial v^i - L$, chứng tỏ rằng $H = T + U$ với một hệ tự nhiên. Sau đó tìm $E$ với $L = T_2 + T_1 - U$, trong đó $T_2$ là một dạng toàn phương theo $v$ và $T_1$ tuyến tính theo $v$.
:::

::: exercise exr:hmec-half-time {level=1}
Với con lắc tắt dần $q' = p$, $p' = -\sin q - 0.2p$, sau thời gian bao lâu thì diện tích của một miền trạng thái bằng một nửa giá trị ban đầu của nó? Câu trả lời có phụ thuộc vào miền không?
:::

::: exercise exr:hmec-involution {level=2}
Cho $f \colon \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^2$ với $f'' > 0$, và cho $f'$ nhận mọi giá trị thực. Định nghĩa $g(p) = pv - f(v)$ với $f'(v) = p$. Bằng cách lấy đạo hàm, chứng tỏ rằng $g'(p) = v$ và $g''(p) = 1/f''(v)$. Sau đó chứng tỏ rằng cùng công thức ấy, dùng cho $g$, cho $f$.
:::

::: exercise exr:hmec-charge {level=2}
Viết các phương trình Hamilton cho @eq:hmec-magnetic, với các thế có thể phụ thuộc $t$. Chứng tỏ rằng chúng cho $m\mathbf{x}'' = e(\mathbf{E} + \mathbf{x}' \times \mathbf{B})$.
:::

::: exercise exr:hmec-levels {level=2}
Mô tả các tập $\{\frac12p^2 - \cos q = E\}$ trên hình trụ $T^*S^1$ với mọi số thực $E$. Mỗi tập chứa bao nhiêu quỹ đạo?
:::

::: exercise exr:hmec-linear {level=2}
Cho $S$ là một ma trận hằng đối xứng cỡ $2n \times 2n$. Tìm $H$ sao cho các phương trình Hamilton là $\mathbf{x}' = JS\mathbf{x}$. Chứng tỏ rằng $\operatorname{tr}(JS) = 0$, và rằng dòng $e^{tJS}$ có định thức $1$.
:::

::: exercise exr:hmec-linear-term {level=2}
Cho $L = \frac12\lvert v\rvert^2 + A(q) \cdot v$ trên $\mathbb{R}^n$ với một ánh xạ trơn $A \colon \mathbb{R}^n \to \mathbb{R}^n$. Tìm ánh xạ Legendre và $H$. Chứng tỏ rằng $q'' = (DA^{\mathsf T} - DA)q'$ dọc theo các chuyển động. Các chuyển động là gì nếu $A = \nabla\chi$?
:::

::: exercise exr:hmec-scaling {level=2}
Cho $H = \frac12(p^2 + \nu^2q^2)$ với $\nu > 0$. Tìm $a > 0$ sao cho $F(q, p) = (aq, p/a)$ đưa các chuyển động của $H$ sang các chuyển động của $\frac12\nu(q^2 + p^2)$. Tìm diện tích bên trong quỹ đạo có năng lượng $E$, và so sánh nó với chu kỳ.
:::

::: exercise exr:hmec-equations {level=3}
Chứng minh các phần 1 và 3 của @thm:hmec-hamilton-equations bằng vi phân. Tính $dH$ theo các biến $(t, q, v)$ từ $H = \sum p_iv^i - L$, trong đó $p_i$ là viết tắt của $\partial L/\partial v^i$. Sau đó so sánh nó với $dH$ theo các biến $(t, q, p)$.
:::

::: exercise exr:hmec-recurrence {level=3}
Chứng minh @thm:hmec-poincare-recurrence cho xuyến $D = \mathbb{R}^d/\mathbb{Z}^d$ có thể tích $1$, và một ánh xạ đơn ánh $\Phi \colon D \to D$ thuộc lớp $C^1$ với $\lvert \det D\Phi\rvert = 1$. Sau đó cho $\Phi(x) = x + \alpha$ là một phép tịnh tiến. Chứng tỏ rằng với mọi $x$ có $k_1 < k_2 < \cdots$ với $\Phi^{k_i}(x) \to x$.
:::

::: exercise exr:hmec-liouville {level=3}
Cho $H(t, q, p)$ trơn trên $\mathbb{R} \times G$ với một tập mở $G \subseteq \mathbb{R}^{2n}$. Cho $X(t)$ là đạo hàm của $\Phi_{t,s}$ tại một điểm $z$. Viết phương trình biến phân (@def:dep-variational) với ma trận $S(t)$ của các đạo hàm cấp hai của $H$. Chứng minh rằng $X^{\mathsf T}JX = J$ và $\det X = 1$, rồi suy ra phần 2 của @thm:hmec-liouville cho các tập compact đo được Jordan.
:::

::: exercise exr:hmec-damped {level=3}
Chứng minh @prop:hmec-damped dưới một dạng mạnh hơn. Cho $X(t) = D\Phi_t(z)$ với hệ @eq:hmec-damped. Chứng tỏ rằng $X^{\mathsf T}JX = e^{-ct}J$, tức là $\Phi_t^*\,\omega = e^{-ct}\omega$. Suy ra hệ số cho thể tích.
:::

::: exercise exr:hmec-liouville1838 {level=4 source=liouville1838}
Liouville nghiên cứu một phương trình $x^{(n)} = P(t, x, x', \dots, x^{(n-1)})$ cấp $n$. Nghiệm $x(t; a_1, \dots, a_n)$ của nó chứa $n$ hằng số. Cho $u(t)$ là định thức có phần tử $\partial x^{(i-1)}/\partial a_k$ ở hàng $i$ và cột $k$.

1. Chứng minh rằng $u' = u\,\partial P/\partial x^{(n-1)}$, trong đó đạo hàm của $P$ được lấy dọc theo nghiệm.
2. Chứng tỏ rằng $u$ không đổi nếu $P$ không chứa $x^{(n-1)}$, và rằng $u = 1$ nếu các hằng số là các giá trị của $x, x', \dots, x^{(n-1)}$ tại một thời điểm $t_0$.
3. Cho $mq'' = F(t, q)$ trên đường thẳng. Suy ra rằng các chuyển động giữ nguyên diện tích trong mặt phẳng của $q$ và $p = mq'$.
:::

::: exercise exr:hmec-poincare1890 {level=4 source=poincare1890}
Trong hồi ký của mình về bài toán ba vật, Poincaré gọi một tập các trạng thái là ngoại lệ nếu nó có thể tích $0$. Lấy $D$ và $\Phi$ như trong @thm:hmec-poincare-recurrence, và cho $K \subseteq D$ là một khối lập phương đóng. Cho $A$ là tập các điểm $x \in K$ có $\Phi^k(x) \notin K$ với mọi $k \ge 1$.

1. Chứng tỏ rằng các tập $A, \Phi(A), \Phi^2(A), \dots$ đôi một rời nhau.
2. Chứng tỏ rằng mỗi tập con compact đo được Jordan của $A$ có thể tích $0$.
3. Cho $h \ge 1$. Chứng tỏ điều tương tự cho tập các điểm $x \in K$ thỏa mãn $\Phi^k(x) \notin K$ với mọi $k \ge h$.
:::

::: exercise exr:hmec-compute {level=2 compute=true}
Mang $2000$ điểm của đường tròn quanh $(0, 1.4)$ có bán kính $0.5$ đi theo dòng của $q' = p$, $p' = -\sin q$ đến thời điểm $5$. Tính diện tích của đa giác và kiểm tra rằng nó khớp với $\pi/4$ đến $10^{-4}$. Sau đó thêm số hạng ma sát $-0.2p$ và so sánh với $e^{-1}\pi/4$.
:::

::: exercise exr:hmec-lean {level=2 lean=true}
Trong Mathlib nhóm `Matrix.symplecticGroup` gồm các ma trận $A$ với $AJA^{\mathsf T} = J$. Chứng minh trong Lean rằng định thức của một ma trận thực như vậy là khả nghịch. Với các ma trận $2 \times 2$ có $A^{\mathsf T}JA = J$, chứng minh rằng định thức bằng $1$.
:::

::: lean exr:hmec-lean
:::
