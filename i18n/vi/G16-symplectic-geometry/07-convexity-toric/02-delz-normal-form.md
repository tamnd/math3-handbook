---
title: "Dạng chuẩn địa phương"
source: content/G16-symplectic-geometry/07-convexity-toric/02-delz-normal-form.md
source_hash: "ddbfc904"
translator: agent
reviewed_by: ""
---

Cho $T = \mathbb{R}^k/\mathbb{Z}^k$ là một xuyến có đại số Lie $\mathfrak{t} = \mathbb{R}^k$. Ta viết $\mathfrak{t}^* = \mathbb{R}^k$ với dàn $\mathbb{Z}^k$, và $\langle a, \xi\rangle$ cho phép ghép cặp của $a \in \mathfrak{t}^*$ và $\xi \in \mathfrak{t}$. Trong chương này, mỗi tác động của $T$ trên một đa tạp symplectic là trơn và giữ nguyên dạng. Tác động không nhất thiết trung thành.

## Các trọng

Các vectơ $w_1, \dots, w_m \in \mathbb{Z}^k$ xác định một tác động trên $\mathbb{C}^m$ với một ánh xạ mômen:
$$ (t \cdot z)_j = e^{-2\pi i\langle w_j, t\rangle}z_j , \qquad \mu(z) = \pi\sum_{j = 1}^m \lvert z_j\rvert^2\,w_j . $$ {#eq:delz-linear-model}
Ta gọi các $w_j$ là các *trọng* của tác động. Với $m = k$ và cơ sở chuẩn, đây là tác động của @ex:momt-torus. Trường hợp tổng quát suy ra từ @prop:momt-linear, hoặc từ trường $-2\pi i\langle w_j, \xi\rangle z_j$ trong mỗi tọa độ.

::: lemma lem:delz-weights (Các trọng của một biểu diễn) {lean="none: planned for a later Lean file of this chapter"}
Cho $H$ là một nhóm Lie giao hoán compact tác động lên một không gian vectơ symplectic $(V, \omega)$ có số chiều $2m$ bởi các ánh xạ symplectic tuyến tính. Khi đó có một đẳng cấu tuyến tính $A \colon \mathbb{C}^m \to V$ với $A^*\omega = \omega_0$ mà qua đó mỗi phần tử của $H$ trở thành một ma trận unita chéo. Nếu $H = T$, thì tác động trở thành @eq:delz-linear-model với các trọng $w_1, \dots, w_m \in \mathbb{Z}^k$ nào đó.
:::

::: proof
Trung bình của một tích trong trên $H$ là một tích trong mà $H$ giữ nguyên. Theo @prop:slin-polar-structure, nó cho một cấu trúc phức tương thích $J$, và $H$ giao hoán với $J$. Vậy $H$ gồm các ánh xạ unita của không gian phức $(V, J)$ với tích Hermite thuộc về $\omega$ và $J$ (@prop:slin-unitary). Các ánh xạ này giao hoán, nên có một cơ sở trực chuẩn chung gồm các vectơ riêng (@thm:spec-commuting). Nó xác định $A$, và $A^*\omega = \omega_0$ theo @lem:slin-unitary-basis.

Cho $H = T$. Trên một vectơ cơ sở, $T$ tác động bởi một đồng cấu trơn $\chi$ từ $T$ đến đường tròn đơn vị. Với $\xi \in \mathfrak{t}$, hàm $s \mapsto \chi(s\xi)$ là một đồng cấu, nên đạo hàm của nó là một hằng số nhân với hàm đó. Vậy $\chi(\xi) = e^{-2\pi i\langle w, \xi\rangle}$ với $w \in \mathfrak{t}^*$. Vì $\chi = 1$ trên $\mathbb{Z}^k$, các số $\langle w, e_i\rangle$ là các số nguyên, và $w \in \mathbb{Z}^k$.
:::

## Ở gần một điểm bất động

::: theorem thm:delz-normal-form (Dạng chuẩn tại một điểm bất động) {lean="none: Mathlib has no symplectic manifolds"}
Cho $T$ tác động lên $(M, \omega)$ với một ánh xạ mômen $\mu$, cho $\dim M = 2n$, và cho $x$ là một điểm bất động. Khi đó có các trọng $w_1, \dots, w_n \in \mathbb{Z}^k$, một hình cầu $B \subseteq \mathbb{C}^n$ quanh $0$ và một phép nhúng symplectic đẳng biến $F \colon B \to M$ lên một lân cận mở của $x$ với $F(0) = x$ và
$$ \mu(F(z)) = \mu(x) + \pi\sum_{j = 1}^n \lvert z_j\rvert^2\,w_j . $$ {#eq:delz-normal-form}
:::

::: proof
Nhóm $T$ tác động lên $T_xM$ bởi các đạo hàm tại $x$. Lấy $A \colon \mathbb{C}^n \to T_xM$ từ @lem:delz-weights. Chọn một mêtric trên $M$ mà $T$ giữ nguyên, một trung bình như trong @eq:darb-mean. Ánh xạ mũ của nó thỏa mãn $t \cdot \exp_x(v) = \exp_x(t \cdot v)$ theo @eq:darb-exp. Vậy $F_0 = \exp_x \circ A$ đẳng biến trên một hình cầu nhỏ. Nó là một vi phôi lên một tập mở, và $dF_0 = A$ tại $0$.

Dạng $F_0^*\omega$ bất biến và symplectic, và tại $0$ nó bằng $\omega_0$. Theo @cor:darb-equivariant với $Q = \{0\}$, có một vi phôi đẳng biến $\varphi$ giữa các lân cận của $0$ với $\varphi(0) = 0$ và $\varphi^*F_0^*\omega = \omega_0$. Cho $F = F_0 \circ \varphi$ trên một hình cầu nhỏ $B$. Khi đó $\mu \circ F$ và vế phải của @eq:delz-normal-form là các ánh xạ mômen của cùng một tác động trên $B$. Chúng trùng nhau tại $0$, nên chúng bằng nhau theo @prop:momt-existence.
:::

Ta có ngay hai hệ quả. Tập các điểm bất động ở gần $x$ là không gian con gồm các $z$ với $z_j = 0$ với mỗi $w_j \ne 0$. Trên không gian con này, $\mu$ là hằng.

## Ở gần một quỹ đạo

Cho $x$ là một điểm bất kỳ và cho $H$ là nhóm con ổn định của nó, với đại số Lie $\mathfrak{h}$ và thành phần đơn vị $H_0$. Ta viết $\mathfrak{h}^\circ \subseteq \mathfrak{t}^*$ cho tập các $a$ bằng không trên $\mathfrak{h}$. Nhóm $H$ có thể không liên thông. Với trọng $2$ trên $\mathbb{C}$, mỗi điểm $z \ne 0$ có nhóm con ổn định $\{0, \frac12\}$.

::: lemma lem:delz-subtorus (Phần bù của một xuyến) {lean="none: planned for a later Lean file of this chapter"}
Có một xuyến $K \subseteq T$ với $T = K \times H_0$, và $\mathbb{Z}^k = (\mathfrak{k} \cap \mathbb{Z}^k) \oplus (\mathfrak{h} \cap \mathbb{Z}^k)$. Nhóm $\Gamma = K \cap H$ là hữu hạn, và $H = \Gamma \times H_0$.
:::

::: proof
Ánh xạ $\mathfrak{h} \to H_0$ là toàn ánh có hạt nhân $\Lambda = \mathfrak{h} \cap \mathbb{Z}^k$. Vì $H_0$ compact, $\Lambda$ sinh ra $\mathfrak{h}$. Nếu $pv \in \Lambda$ với $v \in \mathbb{Z}^k$ và một số nguyên $p \ne 0$, thì $v \in \mathfrak{h}$, nên $\mathbb{Z}^k/\Lambda$ không có phần tử xoắn. Nó tự do theo @cor:fab-torsion-free. Các phần tử nâng của một cơ sở sinh ra một phần bù $\Lambda'$ của $\Lambda$ trong $\mathbb{Z}^k$. Cho $\mathfrak{k}$ là không gian sinh bởi $\Lambda'$ và $K = \mathfrak{k}/\Lambda'$. Nhóm compact $H$ có hữu hạn thành phần. Mỗi thành phần gặp $K$ tại một điểm, vì $H_0$ là nhân tử thứ hai của $T$.
:::

Ta tách $\mathfrak{t}^* = \mathfrak{h}^\circ \oplus \mathfrak{k}^\circ$ và đồng nhất $\mathfrak{k}^* = \mathfrak{h}^\circ$ và $\mathfrak{h}^* = \mathfrak{k}^\circ$. Cho $r = \dim K$ là số chiều của quỹ đạo của $x$. Chọn một cơ sở của $\mathfrak{k} \cap \mathbb{Z}^k$, và cho $q_1, \dots, q_r$ và $a_1, \dots, a_r$ là các tọa độ trên $K$ và $\mathfrak{k}^*$.

::: corollary cor:delz-orbit-form (Dạng chuẩn ở gần một quỹ đạo) {lean="none: Mathlib has no symplectic manifolds"}
Có các trọng $w_1, \dots, w_{n - r} \in \mathfrak{h}^*$ của $H_0$, các hình cầu $D \subseteq \mathfrak{k}^*$ và $B \subseteq \mathbb{C}^{n - r}$ quanh $0$, và một ánh xạ $F \colon K \times D \times B \to M$ với $F(0, 0, 0) = x$ và các tính chất sau.

1. $F$ là một vi phôi địa phương lên một tập mở bất biến, và $F^*\omega = \sum_i dq_i \wedge da_i + \omega_0$.
2. $F(q + s, a, h \cdot z) = (s + h) \cdot F(q, a, z)$ với $s \in K$ và $h \in H_0$.
3. $\mu(F(q, a, z)) = \mu(x) + a + \pi\sum_j \lvert z_j\rvert^2\,w_j$.
4. $\Gamma$ tác động lên $\mathbb{C}^{n - r}$ bởi các ma trận unita chéo. Hai điểm có cùng ảnh qua $F$ khi và chỉ khi chúng là $(q, a, z)$ và $(q - \gamma, a, \gamma \cdot z)$ với $\gamma \in \Gamma$.
:::

::: proof
*Không gian tiếp xúc.* Cho $W = T_x(T \cdot x) = \{\xi_M(x) : \xi \in \mathfrak{k}\}$. Nó đẳng hướng theo @prop:momt-torus-orbits. Nhóm $H$ tác động lên $T_xM$, và nó giữ cố định mỗi vectơ của $W$ vì $T$ giao hoán. Chọn $J$ như trong chứng minh của @lem:delz-weights, tương thích và bất biến dưới $H$. Khi đó $H$ cũng giữ cố định các vectơ của $JW$. Không gian $JW$ đẳng hướng, $W \cap JW = 0$, và $\omega$ ghép cặp $W$ với $JW$ mà không có hạt nhân. Vậy có đúng một ánh xạ tuyến tính $L \colon \mathfrak{k}^* \to JW$ với
$$ \omega(\xi_M(x), La) = \langle a, \xi\rangle , \qquad \xi \in \mathfrak{k} . $$ {#eq:delz-l-map}
Cho $V = (W \oplus JW)^\omega$. Nó là một không gian symplectic có số chiều $2(n - r)$ mà $H$ giữ nguyên, và $T_xM = W \oplus JW \oplus V$. @lem:delz-weights cho $A \colon \mathbb{C}^{n - r} \to V$, mà qua đó $H_0$ tác động bởi các trọng và $\Gamma$ tác động bởi các ma trận unita chéo.

*Một ánh xạ đầu tiên.* Với một mêtric bất biến, cho $F_0(q, a, z) = q \cdot \exp_x(La + Az)$ với $a$ và $z$ nhỏ. Vì $h \in H$ giữ cố định $x$ và $La$, tính chất 2 đúng với $F_0$. Ngoài ra $F_0(q - \gamma, a, \gamma \cdot z) = F_0(q, a, z)$. Tại $(0, 0, 0)$, đạo hàm của $F_0$ biến $(\xi, a, z)$ thành $\xi_M(x) + La + Az$. Đây là một đẳng cấu, và theo @eq:delz-l-map, nó kéo lùi $\omega$ thành $\omega_1 = \sum_i dq_i \wedge da_i + \omega_0$. Cả $F_0^*\omega$ và $\omega_1$ đều bất biến dưới $K$, nên chúng trùng nhau tại mọi điểm của $Q = K \times \{0\} \times \{0\}$.

*Ánh xạ đúng.* Nhóm compact $K \times H_0 \times \Gamma$ tác động ở gần $Q$, trong đó $\gamma$ tác động bởi $(q, a, z) \mapsto (q - \gamma, a, \gamma \cdot z)$. Nó giữ nguyên $Q$ và cả hai dạng. Theo @cor:darb-equivariant, có một vi phôi đẳng biến $\varphi$ giữa các lân cận của $Q$ với $\varphi^*F_0^*\omega = \omega_1$, và nó là ánh xạ đồng nhất trên $Q$. Cho $F = F_0 \circ \varphi$, trên một tập $K \times D \times B$ với các hình cầu nhỏ. Điều này cho các tính chất 1 và 2 và một nửa của tính chất 4. Trong tính chất 3, cả hai vế là các ánh xạ mômen đối với $\omega_1$ trên một tập liên thông, và chúng trùng nhau tại $(0, 0, 0)$.

*Nửa còn lại của tính chất 4.* Giả sử nó sai với mọi $D$ và $B$ nhỏ. Khi đó có các điểm $p_j$ và $p'_j$ có cùng ảnh mà không liên hệ với nhau bởi $\Gamma$, và các tọa độ $a$ và $z$ của chúng tiến đến $0$. Chuyển sang một dãy con với $p_j \to (q, 0, 0)$ và $p'_j \to (q', 0, 0)$. Khi đó $q \cdot x = q' \cdot x$, nên $q' = q - \gamma$ với $\gamma \in \Gamma$. Áp dụng $\gamma^{-1}$ cho các $p'_j$. Bây giờ cả hai dãy có cùng một giới hạn, và $F$ đơn ánh ở gần giới hạn đó. Vậy các điểm bằng nhau khi $j$ lớn. Đây là một mâu thuẫn.
:::

## Nón địa phương

Cho $C_x \subseteq \mathfrak{t}^*$ là tập
$$ C_x = \mathfrak{h}^\circ + \Bigl\{ \sum_j s_jw_j : s_j \ge 0 \Bigr\} . $$ {#eq:delz-local-cone}
Nó là một nón lồi, và nó chứa không gian con $\mathfrak{h}^\circ$ (@fig:delz-cones).

::: figure fig:delz-cones {fig=g16-delz-cones width=0.95}
Các nón địa phương của một tác động trung thành của $T^2$ trên một đa tạp có số chiều $4$. Điểm được đánh dấu là $\mu(x)$. (a) Một điểm bất động với các trọng $w_1$ và $w_2$. (b) Nhóm con ổn định là một đường tròn với trọng $w_1$, và đường thẳng là $\mathfrak{h}^\circ$. (c) Nhóm con ổn định tầm thường, và nón là cả mặt phẳng.
:::

::: lemma lem:delz-cone-open (Tổng các trọng) {lean="none: planned for a later Lean file of this chapter"}
Cho $v_1, \dots, v_m \in \mathbb{R}^k$ và $L(s) = \sum_j s_jv_j$ với $s \in [0, \infty)^m$.

1. Có một hằng số $R$ sao cho mỗi $c$ trong ảnh của $L$ là $c = L(s)$ với $\lvert s\rvert \le R\lvert c\rvert$. Vậy ảnh là đóng.
2. $L$ là một ánh xạ mở lên ảnh của nó.
:::

::: proof
1. Viết $c = L(s)$ với ít $s_j$ dương nhất có thể. Khi đó các $v_j$ với $s_j > 0$ độc lập tuyến tính. Nếu không, có một hệ thức $\sum_j \lambda_jv_j = 0$ giữa chúng với một $\lambda_j > 0$ nào đó. Trừ khỏi $s$ bội lớn nhất của $\lambda$ mà vẫn giữ mọi tọa độ $\ge 0$. Điều này làm thêm một tọa độ bằng không. Đây là một mâu thuẫn. Với một họ độc lập, các hệ số phụ thuộc tuyến tính vào $c$. Có hữu hạn họ như vậy, nên một hằng số $R$ là đủ cho tất cả. Nếu $c_i = L(s_i)$ hội tụ, thì các $s_i$ bị chặn, và một dãy con có giới hạn.
2. Cho $c = L(s)$ và cho $c_i \to c$ là các điểm của ảnh. Ta tìm các $s_i \to s$ với $L(s_i) = c_i$. Vectơ $c_i - c$ là một tổng của các $v_1, \dots, v_m$ và $-c$ với các hệ số $\ge 0$. Theo phần 1 cho $m + 1$ vectơ này, $c_i - c = L(u_i) - \lambda_ic$ với $u_i \to 0$, $\lambda_i \to 0$ và $\lambda_i \ge 0$. Vậy $c_i = L\bigl((1 - \lambda_i)s + u_i\bigr)$, và với $\lambda_i \le 1$ đối số ở đây là một điểm của $[0, \infty)^m$.
:::

::: corollary cor:delz-local-cone (Nón địa phương) {lean="none: Mathlib has no moment maps"}
Cho $T$ tác động lên $M$ với một ánh xạ mômen $\mu$, và cho $x \in M$. Khi đó $C_x$ là một nón lồi đóng. Mỗi lân cận của $x$ chứa một lân cận mở $U$ của $x$ với các tính chất sau.

1. $\mu(U) \subseteq \mu(x) + C_x$, và $\mu \colon U \to \mu(x) + C_x$ là một ánh xạ mở.
2. Với mỗi giá trị $c$, tập $U \cap \mu^{-1}(c)$ là liên thông.
:::

::: proof
Nón $C_x$ là ảnh của ánh xạ $L$ của @lem:delz-cone-open cho các vectơ $w_j$ và $\pm b_i$, trong đó các $b_i$ là một cơ sở của $\mathfrak{h}^\circ$. Vậy nó đóng.

Lấy $F$ từ @cor:delz-orbit-form. Ở gần $(0, 0, 0)$ nó là một vi phôi. Cho $P \subseteq K$ và $D' \subseteq D$ là các hình cầu nhỏ quanh $0$, và cho $B' = \{z : \pi\sum_j \lvert z_j\rvert^2 < \varepsilon\}$. Đặt $U = F(P \times D' \times B')$. Trong các tọa độ này, $\mu$ là hợp thành của ba ánh xạ mở. Ánh xạ thứ nhất biến $(q, a, z)$ thành $(a, z)$, và ánh xạ thứ hai biến $(a, z)$ thành $(a, s)$ với $s_j = \pi\lvert z_j\rvert^2$. Ánh xạ thứ ba là $(a, s) \mapsto \mu(x) + a + \sum_j s_jw_j$. Nó là ánh xạ mở lên $\mu(x) + C_x$ theo @lem:delz-cone-open, vì $\mathfrak{t}^* = \mathfrak{h}^\circ \oplus \mathfrak{h}^*$. Các tập $D'$ và $B'$ là mở, nên tính chất 1 được suy ra.

Một thớ trong $U$ là một tích. Điểm $a$ cố định, $q$ chạy khắp $P$, và $z$ chạy khắp các điểm của $B'$ với $\sum_j \pi\lvert z_j\rvert^2w_j = b$ với một $b$ cố định. Tập
$$ S = \Bigl\{ s \in [0, \infty)^{n - r} : \sum_j s_jw_j = b , \ \sum_j s_j < \varepsilon \Bigr\} $$
là lồi. Các điểm $z$ là ảnh của $S \times (\mathbb{R}/2\pi\mathbb{Z})^{n - r}$ qua $z_j = \sqrt{s_j/\pi}\,e^{i\theta_j}$, một ánh xạ liên tục. Vậy thớ là liên thông.
:::

Ảnh ở gần $\mu(x)$ chỉ phụ thuộc vào đại số Lie $\mathfrak{h}$ và các trọng của nó. Nhóm hữu hạn $\Gamma$ không làm thay đổi nó.

::: check chk:delz-normal-form
1. Đường tròn tác động lên $\mathbb{C}^2$ với các trọng $1$ và $-1$. $C_0$ là gì? Thớ $\mu^{-1}(0)$ là gì, và nó có liên thông không?
2. Một đường tròn tác động lên $\mathbb{C} \times \mathbb{C}$ với các trọng $2$ và $1$. Tìm $H$, $\Gamma$ và tác động của $\Gamma$ lên $\mathbb{C}^{n - r}$ tại điểm $(1, 0)$.
3. Tính chất nào của @cor:delz-local-cone sai với hàm $(x, y) \mapsto x^2 - y^2$ trên $\mathbb{R}^2$ ở gần gốc tọa độ?
:::
