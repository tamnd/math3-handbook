---
title: Dòng Hamilton và các lát cắt của chúng
source: content/N10-dynamical-systems/12-area-preserving/01-apm-liouville.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một hệ Hamilton có $m$ bậc tự do là $\mathbf{x}' = J \nabla H(\mathbf{x})$ trên một tập mở của $\mathbb{R}^{2m}$ (@eq:lyap-hamiltonian). Ở đây $\mathbf{x} = (\mathbf{q}, \mathbf{p})$ chứa các vị trí và các động lượng, và
$$ J = \begin{pmatrix} 0 & I_m \\ -I_m & 0 \end{pmatrix} , \qquad \omega(\mathbf{u}, \mathbf{w}) = \mathbf{u}^{\mathsf T} J \mathbf{w} = \sum_{k=1}^{m} (u_{q_k} w_{p_k} - u_{p_k} w_{q_k}) $$ {#eq:apm-omega}
là ma trận của dạng thay phiên chuẩn $\omega$ của A2. Với $m = 1$, trường $(H_p, -H_q)$ có độ phân kỳ $H_{pq} - H_{qp} = 0$, nên theo định lý Liouville dòng $\varphi_t$ bảo toàn diện tích (@prop:dep-volume). Điều đó vẫn đúng khi $H$ còn phụ thuộc vào $t$ với chu kỳ $\tau$. Chứng minh của @thm:dep-liouville chỉ dùng phương trình biến phân, mà ma trận của nó có vết $0$ tại mọi thời điểm, nên ánh xạ chu kỳ $\mathbf{x}(0) \mapsto \mathbf{x}(\tau)$ có định thức $1$.

Rôto bị đá của @fig:apm-opening là một giới hạn của các hệ như vậy, với lực $K \sin\theta$ tác động thành những đợt ngắn tại các thời điểm nguyên. Ánh xạ chu kỳ của nó là
$$ T_K(\theta, r) = (\theta + r + K\sin\theta, \ r + K\sin\theta) . $$ {#eq:apm-standard}
Nó là hợp của cú đá $(\theta, r) \mapsto (\theta, r + K\sin\theta)$ với chuyển động tự do $(\theta, r) \mapsto (\theta + r, r)$. Mỗi ánh xạ là một phép trượt có định thức Jacobi bằng $1$, nên $T_K$ có định thức $1$ tại mọi điểm. @fig:apm-area theo dõi hai đĩa dưới $T_{0.97}$.

::: figure fig:apm-area {fig=n10-apm-area panels=2 width=1.0}
Các đĩa và ảnh của chúng qua $T_K$ với $K = 0.97$, trên mặt phẳng. (a)~Đĩa bán kính $0.4$ tâm $(\pi - 1, 0)$ và các ảnh của nó qua $T_K, \dots, T_K^5$. Chúng quay theo chiều kim đồng hồ quanh $(\pi, 0)$ và bị trượt. (b)~Đĩa bán kính $0.3$ tâm $(0.5, 0.2)$ và các ảnh của nó qua $T_K, T_K^2, T_K^3$. Chúng kéo dài dọc theo một đường cong qua $(0, 0)$ thành một cây kim dài hơn ba lần bề rộng của đĩa. Mọi ảnh có diện tích bằng diện tích của đĩa của nó tới ba chữ số.
:::

::: definition def:apm-area-preserving (Ánh xạ bảo toàn diện tích)
Cho $W \subseteq \mathbb{R}^2$ mở. Một ánh xạ $f \colon W \to \mathbb{R}^2$ thuộc lớp $C^1$ là một **ánh xạ bảo toàn diện tích** nếu nó đơn ánh và $\det Df(\mathbf{x}) = 1$ với mọi $\mathbf{x} \in W$. Một ánh xạ của mặt trụ $\mathbb{S} \times I$, với $\mathbb{S} = \mathbb{R}/2\pi\mathbb{Z}$ trong chương này (không phải $\mathbb{R}/\mathbb{Z}$ của @sec:orb-circle) và một khoảng $I$, bảo toàn diện tích nếu một phép nâng $F$ của nó lên $\mathbb{R} \times I$ bảo toàn diện tích, trong đó $F(\theta + 2\pi, r) = F(\theta, r) + (2\pi, 0)$.
:::

Theo định lý hàm ngược, $f$ là một vi phôi từ $W$ lên tập mở $f(W)$. Vì vậy phép đổi biến (@thm:change-of-variables) cho $v(f(D)) = v(D)$ với mọi tập compact đo được Jordan $D \subseteq W$. Ánh xạ $T_K$ bảo toàn diện tích trên mặt phẳng, và vì $T_K(\theta + 2\pi, r) = T_K(\theta, r) + (2\pi, 0)$ và $T_K(\theta, r + 2\pi) = T_K(\theta, r) + (2\pi, 2\pi)$, nó cũng bảo toàn diện tích trên mặt trụ và trên mặt xuyến.

## Lát cắt của các hệ có hai bậc tự do

Với $m = 2$, dòng bảo toàn thể tích trong $\mathbb{R}^4$, và nó bảo toàn năng lượng $H$. Các quỹ đạo trên một tập mức $H = E$ lấp đầy một tập ba chiều, và một lát cắt Poincaré cắt tập đó theo một mặt. Đạo hàm của dòng bảo toàn nhiều hơn thể tích.

::: lemma lem:apm-flow-omega (Dòng bảo toàn $\omega$)
Cho $H$ thuộc lớp $C^2$ và cho $X(t) = D\varphi_t(\mathbf{x})$. Khi đó $X(t)^{\mathsf T} J X(t) = J$, tức là $\omega(X\mathbf{u}, X\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w})$ với mọi vectơ $\mathbf{u}$ và $\mathbf{w}$.
:::

::: proof
Theo @thm:dep-differentiable, $X' = JSX$ với $X(0) = I$, trong đó $S$ là ma trận Hesse của $H$ tại $\varphi_t(\mathbf{x})$, một ma trận đối xứng. Vì $J^{\mathsf T} J = I$ và $J^2 = -I$,
$$ (X^{\mathsf T} J X)' = X^{\mathsf T} \big( S J^{\mathsf T} J + J J S \big) X = X^{\mathsf T} (S - S) X = 0 . $$
Vậy $X^{\mathsf T} J X$ luôn bằng giá trị $J$ của nó tại $t = 0$.
:::

::: theorem thm:apm-poincare-section (Lát cắt Poincaré bảo toàn diện tích)
Cho $H$ thuộc lớp $C^2$ trên một tập mở $W \subseteq \mathbb{R}^4$, cho $E$ là một giá trị của $H$, và cho
$$ \Sigma = \{ \mathbf{x} \in W : q_1 = 0, \ H(\mathbf{x}) = E, \ \partial H / \partial p_1 (\mathbf{x}) > 0 \} . $$
Gần mỗi điểm của nó, $\Sigma$ là một mặt với các tọa độ $(q_2, p_2)$. Cho $U \subseteq \Sigma$ mở và $\tau \colon U \to \mathbb{R}$ thuộc lớp $C^1$ với $P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$. Khi đó $P$, viết trong các tọa độ $(q_2, p_2)$, có định thức Jacobi bằng $1$.
:::

::: proof
Định lý hàm ẩn giải $H(0, q_2, p_1, p_2) = E$ theo $p_1$ gần mỗi điểm của $\Sigma$, nên $(q_2, p_2)$ là các tọa độ. Một vectơ $\mathbf{u}$ tiếp xúc với $\Sigma$ khi $u_{q_1} = 0$ và $\nabla H \cdot \mathbf{u} = 0$. Với hai vectơ như vậy, các số hạng ứng với $k = 1$ trong @eq:apm-omega triệt tiêu, nên $\omega(\mathbf{u}, \mathbf{w}) = u_{q_2} w_{p_2} - u_{p_2} w_{q_2}$. Đây là định thức của các vectơ tọa độ $\bar{\mathbf{u}} = (u_{q_2}, u_{p_2})$ và $\bar{\mathbf{w}}$.

Cho $\mathbf{F} = J \nabla H$ là trường. Quy tắc dây chuyền cho $DP(\mathbf{x})\mathbf{u} = X\mathbf{u} + (D\tau(\mathbf{x})\mathbf{u}) \, \mathbf{F}$, với $X = D\varphi_{\tau(\mathbf{x})}(\mathbf{x})$ và $\mathbf{F}$ lấy tại $P(\mathbf{x})$. Với mọi vectơ $\mathbf{v}$, $\omega(\mathbf{F}, \mathbf{v}) = \nabla H^{\mathsf T} J^{\mathsf T} J \mathbf{v} = \nabla H \cdot \mathbf{v}$. Dòng bảo toàn $H$, nên $\nabla H \cdot X\mathbf{u} = \nabla H \cdot \mathbf{u} = 0$ với $\mathbf{u}$ tiếp xúc với $\Sigma$. Khai triển ra,
$$ \omega(DP\mathbf{u}, DP\mathbf{w}) = \omega(X\mathbf{u}, X\mathbf{w}) + (D\tau \, \mathbf{w}) \, \omega(X\mathbf{u}, \mathbf{F}) + (D\tau \, \mathbf{u}) \, \omega(\mathbf{F}, X\mathbf{w}) = \omega(\mathbf{u}, \mathbf{w}) , $$
theo @lem:apm-flow-omega và $\omega(\mathbf{F}, \mathbf{F}) = 0$. Nếu $N$ là ma trận của $DP$ trong các tọa độ, vế trái là $\det(N\bar{\mathbf{u}}, N\bar{\mathbf{w}}) = \det N \det(\bar{\mathbf{u}}, \bar{\mathbf{w}})$. Vậy $\det N = 1$.
:::

::: example ex:apm-oscillators (Hai bộ dao động)
Cho $H = \frac12 (p_1^2 + \nu_1^2 q_1^2) + \frac12 (p_2^2 + \nu_2^2 q_2^2)$ với $\nu_1, \nu_2 > 0$. Mỗi cặp $(q_k, p_k)$ quay trên một elip với tốc độ góc $\nu_k$, và một quỹ đạo trở lại $q_1 = 0$ với $p_1 > 0$ sau thời gian $2\pi/\nu_1$. Đặt $\beta = 2\pi\nu_2/\nu_1$. Khi đó
$$ P(q_2, p_2) = \Big( q_2 \cos\beta + \frac{p_2}{\nu_2} \sin\beta , \ -\nu_2 q_2 \sin\beta + p_2 \cos\beta \Big) , $$
với định thức $\cos^2\beta + \sin^2\beta = 1$. Lát cắt là đĩa $\frac12 (p_2^2 + \nu_2^2 q_2^2) < E$, và $P$ quay mỗi elip $p_2^2 + \nu_2^2 q_2^2 = c$ một góc $\beta$. Nếu $\nu_2/\nu_1$ hữu tỉ, mọi quỹ đạo của $P$ đều tuần hoàn. Nếu không, mọi quỹ đạo trù mật trong elip của nó, như với các phép quay của @thm:orb-irrational-rotation.
:::

Các bộ dao động là một hệ khả tích: một tích phân đầu thứ hai, $\frac12 (p_2^2 + \nu_2^2 q_2^2)$, chia lát cắt thành các đường cong bất biến. Một liên kết nhỏ giữa hai bộ dao động phá vỡ tích phân đó. @sec:apm-chaos cho thấy lát cắt của một hệ liên kết như vậy, nơi các đường cong bất biến tồn tại ở một số chỗ và nhường chỗ cho một biển hỗn loạn ở những chỗ khác.

::: check chk:apm-liouville
1. Hãy viết $T_K$ thành hợp của hai phép trượt, theo đúng thứ tự, và tìm nghịch đảo của mỗi phép trượt.
2. $(x, y) \mapsto (2x, y/2)$ có bảo toàn diện tích không? Nó có giữ các đường tròn tâm $0$ không?
3. Ánh xạ Poincaré của @ex:apm-oscillators là gì khi $\nu_2 = 2\nu_1$?
:::
