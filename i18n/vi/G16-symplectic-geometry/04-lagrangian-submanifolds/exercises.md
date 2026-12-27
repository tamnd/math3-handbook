---
title: "Bài tập"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: exercise exr:lagr-four-planes {level=1}
Những mặt phẳng nào sau đây trong $\mathbb{R}^4$ là không gian con Lagrange: mặt phẳng sinh bởi $\partial_{q_1}$ và $\partial_{p_2}$, mặt phẳng $q_1 = q_2$, $p_1 = p_2$, mặt phẳng $p_1 = q_2$, $p_2 = q_1$, và mặt phẳng $p_1 = -q_2$, $p_2 = q_1$?
:::

::: exercise exr:lagr-curves {level=1}
Chứng tỏ rằng mỗi đường cong nhúng trong một mặt có dạng diện tích là một đa tạp con Lagrange. Một đường cong trong một đa tạp symplectic có số chiều lớn hơn có khi nào là Lagrange không?
:::

::: exercise exr:lagr-line-graph {level=1}
Vẽ đồ thị của $\alpha = 2q\,dq$ trên $\mathbb{R}$. Tìm $S$ với $dS = \alpha$. $S(c) - S(0)$ đo cái gì trong hình, và đồ thị gặp lát cắt không ở đâu?
:::

::: exercise exr:lagr-cylinder-circle {level=1}
Cho $u$ là một hàm trơn trên $\mathbb{R}/\mathbb{Z}$, và cho $L$ là đường cong $p = u(q)$ trong $T^*S^1$.

1. Chứng tỏ rằng $L$ khớp khi và chỉ khi phần nằm trên và phần nằm dưới lát cắt không của miền giữa $L$ và lát cắt không có cùng diện tích.
2. Trong trường hợp này, tìm một hàm $H$ có giá compact sao cho $\varphi_H$ biến lát cắt không thành toàn bộ $L$.
:::

::: exercise exr:lagr-local-function {level=2}
Cho $L \subset T^*Q$ là một đa tạp con Lagrange sao cho $\pi|_L$ là một vi phôi lên một tập mở $U \subseteq Q$. Chứng tỏ rằng mỗi điểm của $U$ có một lân cận cùng một hàm $S$ sao cho ở đó $L$ là đồ thị của $dS$. Khi nào có một hàm $S$ duy nhất dùng được trên toàn bộ $U$?
:::

::: exercise exr:lagr-conormal-point {level=2}
Chứng tỏ rằng phân thớ đối pháp của một điểm là thớ của $T^*Q$ trên điểm đó. Với những $K \subseteq Q$ khác rỗng nào thì $N^*K$ compact?
:::

::: exercise exr:lagr-two-circles {level=2}
Cho $C_1$ và $C_2$ là các đường tròn trên $S^2$ bao các chỏm có diện tích $a$ và $b$, với $0 < a, b < 4\pi$. Chứng tỏ rằng $C_1 \times C_2$ là một xuyến Lagrange trong $S^2 \times S^2$ với dạng $\sigma \oplus \sigma$. Chứng tỏ rằng một vi phôi Hamilton dời nó khỏi chính nó nếu $a \ne 2\pi$ hoặc $b \ne 2\pi$.
:::

::: exercise exr:lagr-antidiagonal {level=2}
Trên $S^2 \times S^2$ lấy dạng $a\sigma \oplus b\sigma$ với $a, b > 0$. Với những $a$ và $b$ nào thì phản đường chéo $\{ (x, -x) \}$ là Lagrange? Với những $a$ và $b$ nào thì đường chéo là Lagrange? Trong các trường hợp mà bạn tìm được, hãy cho một phép đối hợp như trong @prop:lagr-involution.
:::

::: exercise exr:lagr-characteristics {level=2}
Cho $S$ là một siêu mặt trong $(M, \omega)$, và cho $L \subseteq S$ là một đa tạp con Lagrange của $M$. Chứng tỏ rằng $(T_xS)^\omega \subseteq T_xL$ với $x \in L$. Giả sử $L$ còn là một tập con đóng của $S$. Chứng tỏ rằng $L$ chứa toàn bộ đường đặc trưng của $S$ đi qua mỗi điểm của nó. Theo kết quả này, những đường cong nào nằm trong xuyến $T(a, b)$, nếu $S$ là mặt cầu chứa xuyến đó?
:::

::: exercise exr:lagr-displace-compact {level=2}
Cho $K \subset \mathbb{R}^{2n}$ compact. Tìm một hàm $H$ có giá compact sao cho $\varphi_H(K) \cap K = \emptyset$.
:::

::: exercise exr:lagr-genus-two {level=2}
Chứng tỏ rằng một mặt đóng, liên thông, định hướng được có giống $2$ không là một đa tạp con Lagrange của $\mathbb{R}^4$. Tìm một đa tạp symplectic có số chiều $4$ mà trong đó nó là một đa tạp con Lagrange, và tính $L \cdot L$ ở đó.
:::

::: exercise exr:lagr-form-without-zeros {level=2}
Cho $Q$ là một đa tạp đóng với một $1$-dạng đóng $\alpha$ không có không điểm nào. Chứng tỏ rằng các vi phôi symplectic $T_{t\alpha}(q, p) = (q, p + t\alpha_q)$ với $t \ne 0$ dời lát cắt không khỏi chính nó. Hãy cho một $\alpha$ như vậy trên $T^n$. Chứng tỏ rằng $\alpha$ không khớp, và rằng $T_{dS}$ không bao giờ dời lát cắt không khỏi chính nó.
:::

::: exercise exr:lagr-torus-everywhere {level=3}
1. Chứng tỏ rằng mỗi tập mở khác rỗng của một đa tạp symplectic có số chiều $4$ chứa một xuyến Lagrange.
2. Chứng tỏ rằng một hình cầu trong $\mathbb{R}^4$ chứa vô hạn xuyến Lagrange rời nhau, sao cho không vi phôi symplectic nào của $\mathbb{R}^4$ biến một xuyến trong số đó thành một xuyến khác.
3. Những mặt đóng, liên thông, định hướng được nào là đa tạp con Lagrange của mỗi đa tạp symplectic khác rỗng có số chiều $4$?
:::

::: exercise exr:lagr-surgery {level=3}
Với một đường cong nhúng $\gamma \subset \mathbb{C} \setminus \{ 0 \}$ cho $\Sigma_\gamma = \{ \zeta x : \zeta \in \gamma ,\; x \in S^1 \subset \mathbb{R}^2 \} \subset \mathbb{C}^2$.

1. Giả sử $\gamma$ nằm trong một hình quạt có góc nhỏ hơn $\pi$. Chứng tỏ rằng $\Sigma_\gamma$ là một đa tạp con Lagrange, vi phôi với $\gamma \times S^1$.
2. Cho một mặt Lagrange đóng được dìm có một điểm kép, và cho nó là $\mathbb{R}^2 \cup i\mathbb{R}^2$ ở gần điểm này trong các tọa độ chính tắc. Hãy loại bỏ điểm kép bằng một $\Sigma_\gamma$ thích hợp. Đặc trưng Euler thay đổi như thế nào?
3. Đường cong $\gamma$ nào cho mặt cầu Whitney trong $\mathbb{C}^2$ không kể điểm kép của nó? Hãy thay đổi $\gamma$ ở gần $0$ để bạn được một mặt xuyến nhúng.
:::

::: exercise exr:lagr-rotation-number {level=3}
Cho $\gamma \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^2$ là một phép dìm. Chỉ số quay của nó là bậc của ánh xạ $\gamma'/|\gamma'|$ đến $S^1$. Chứng tỏ rằng chỉ số Maslov của vòng các tiếp tuyến bằng hai lần chỉ số quay. Những số nguyên nào xuất hiện như một chỉ số Maslov?
:::

::: exercise exr:lagr-klein {level=4 source=evans2022}
Trên $S^2$ dùng góc $\theta$ và độ cao $h$, nên $\sigma = d\theta \wedge dh$ bên ngoài các cực. Cho $L$ là bao đóng của tập mọi cặp $(u, v)$ trong $S^2 \times S^2$ sao cho $u$ có các tọa độ $(\theta, h)$ và $v$ có các tọa độ $(-2\theta, \frac h2)$, với $-1 < h < 1$.

1. Chứng tỏ rằng $L$ là một mặt nhúng, kể cả tại các điểm mà $u$ là một cực.
2. Chứng tỏ rằng $L$ là Lagrange đối với $\sigma \oplus \sigma$.
3. Chứng tỏ rằng $L$ là một chai Klein.
:::

::: exercise exr:lagr-pendulum-image {level=2 compute=true}
Cho $C$ là đường tròn có tâm $1$ và bán kính $1$ trong mặt phẳng của $z = q + ip$. Dời các điểm của nó theo dòng của con lắc, $q' = p$, $p' = -\sin q$, trong thời gian $10$. Tính diện tích và chỉ số Maslov của ảnh bằng một chương trình. Làm lại điều này khi có ma sát, $p' = -\sin q - \frac{1}{10}p$. Giải thích bốn số thu được.
:::

::: exercise exr:lagr-lean-symmetric {level=2 lean=true}
Cho $A$ là một ma trận thực có $n$ hàng và $n$ cột. Chứng minh rằng đồ thị của $A$ là một không gian con Lagrange của $\mathbb{R}^{2n}$ khi và chỉ khi $A$ đối xứng.

```lean
example (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ) :
    (∀ u w : Fin n → ℝ, u ⬝ᵥ (A *ᵥ w) - (A *ᵥ u) ⬝ᵥ w = 0) ↔ A.IsSymm := by
  sorry
```
:::
