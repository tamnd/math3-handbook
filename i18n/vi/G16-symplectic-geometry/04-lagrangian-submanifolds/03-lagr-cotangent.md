---
title: "Trong một phân thớ đối tiếp xúc"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/03-lagr-cotangent.md
source_hash: "b1bd3b59"
translator: agent
reviewed_by: ""
---

Cho $Q$ là một đa tạp có số chiều $n$, và cho $\pi \colon T^*Q \to Q$ là [[cotangent-bundle|phân thớ đối tiếp xúc]] của nó. Ta viết một điểm của phân thớ này là $(q, p)$ với $q \in Q$ và $p \in T_q^*Q$. 1-dạng chính tắc là $\lambda_{(q, p)}(v) = p(d\pi v)$, và trong tọa độ nó là $\sum_i p_i\,dq_i$. Dạng symplectic là $\omega = -d\lambda$, theo @thm:dfm-symplectic-canonical.

Hai loại đa tạp con Lagrange thấy được ngay. Một thớ $T_q^*Q$ là một đa tạp con Lagrange, vì $d\pi$ bằng không trên các vectơ tiếp xúc của nó, nên $\lambda$ bằng không trên nó. Lát cắt không $\{ p = 0 \}$ là một đa tạp con Lagrange, vì $\lambda$ bằng không tại các điểm của nó. Nó là một bản sao của $Q$, và ta thường viết $Q$ để chỉ nó.

## Các dạng đóng

Một $1$-dạng $\alpha$ trên $Q$ chọn một điểm $\alpha_q \in T_q^*Q$ với mỗi $q$. Vậy nó là một ánh xạ $s_\alpha \colon Q \to T^*Q$, $s_\alpha(q) = (q, \alpha_q)$. Ảnh $\Gamma_\alpha$ của ánh xạ này là đồ thị của $\alpha$.

::: proposition prop:lagr-tautological (Vì sao dạng này được gọi là chính tắc) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
Với mỗi $1$-dạng $\alpha$ trên $Q$ ta có $s_\alpha^*\lambda = \alpha$.
:::

::: proof
Cho $u \in T_qQ$. Vì $\pi \circ s_\alpha$ là ánh xạ đồng nhất của $Q$,
$$ (s_\alpha^*\lambda)_q(u) = \lambda_{(q, \alpha_q)}(ds_\alpha u) = \alpha_q\bigl( d\pi\,ds_\alpha u \bigr) = \alpha_q(u) . $$
:::

::: proposition prop:lagr-graph (Đồ thị của các dạng) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
Đồ thị $\Gamma_\alpha$ là một đa tạp con Lagrange của $T^*Q$ khi và chỉ khi $d\alpha = 0$.
:::

::: proof
Ánh xạ $s_\alpha$ là một phép nhúng trơn, vì $\pi$ là một nghịch đảo trái trơn của nó. Vậy $\Gamma_\alpha$ là một đa tạp con nhúng có số chiều $n$. Theo @thm:dfm-pullback-d và @prop:lagr-tautological,
$$ s_\alpha^*\omega = -d(s_\alpha^*\lambda) = -d\alpha . $$ {#eq:lagr-graph}
Vế trái bằng không khi và chỉ khi $\omega$ bằng không trên các không gian tiếp xúc của $\Gamma_\alpha$.
:::

Vậy một $1$-dạng đóng *là* một đa tạp con Lagrange, cụ thể là một đa tạp con gặp mỗi thớ tại một điểm, và ở đó hai không gian tiếp xúc chỉ có $0$ chung. Một không điểm của $\alpha$ là một điểm mà tại đó đồ thị gặp lát cắt không. Nếu $\alpha = dS$ là khớp, các điểm này là các điểm tới hạn của $S$.

::: example ex:lagr-gradient (Đồ thị của một dạng khớp)
Trên $\mathbb{R}^2$ cho $S = q_1^2q_2$. Khi đó $dS = 2q_1q_2\,dq_1 + q_1^2\,dq_2$, và đồ thị là mặt
$$ p_1 = 2q_1q_2 , \quad p_2 = q_1^2 . $$
Tại $q = (1, 2)$ các vectơ tiếp xúc là $(1, 0, 4, 2)$ và $(0, 1, 2, 0)$ theo thứ tự $(q_1, q_2, p_1, p_2)$. Dạng $\omega_0$ cho $(1 \cdot 2 - 4 \cdot 0) + (0 \cdot 0 - 2 \cdot 1) = 0$. Hai mặt phẳng $(q_1, p_1)$ và $(q_2, p_2)$ đóng góp $2$ và $-2$. Với $\alpha = q_2\,dq_1$, vốn không đóng, các vectơ là $(1, 0, 0, 0)$ và $(0, 1, 1, 0)$, và giá trị là $1$.
:::

Trong ngôn ngữ này, [[hamilton-jacobi-equation|phương trình Hamilton-Jacobi]] $H(q, dS_q) = E$ của @sec:hjac-equation nói rằng đa tạp con Lagrange $\Gamma_{dS}$ nằm trong mức $\{ H = E \}$.

Một dạng cũng dời các điểm. Cho $T_\alpha(q, p) = (q, p + \alpha_q)$. Khi đó $T_\alpha^*\lambda = \lambda + \pi^*\alpha$, nên $T_\alpha$ là một vi phôi symplectic khi và chỉ khi $\alpha$ đóng. Nó biến lát cắt không thành $\Gamma_\alpha$. Với $\alpha = dS$ nó là dòng của $H = -S \circ \pi$ tại thời điểm $1$, vì $q' = 0$ và $p' = dS_q$. [[cotangent-lift|Nâng đối tiếp xúc]] $\hat h$ của một vi phôi $h$ của $Q$ là một vi phôi symplectic khác. Nó thậm chí giữ nguyên $\lambda$, theo @prop:cano-cotangent-lift, và nó biến lát cắt không thành chính lát cắt không, biến tập hợp các thớ thành chính tập hợp đó.

## Phân thớ đối pháp

Một đồ thị đến từ một dạng. Các ví dụ tiếp theo đến từ các đa tạp con của $Q$ có số chiều bất kỳ.

::: definition def:lagr-conormal (Phân thớ đối pháp) {lean="none: Mathlib has no conormal bundles of submanifolds"}
Cho $K \subseteq Q$ là một đa tạp con nhúng. **Phân thớ đối pháp** của nó là
$$ N^*K = \{ (q, p) \in T^*Q : q \in K, \; p(u) = 0 \text{ với mọi } u \in T_qK \} . $$ {#eq:lagr-conormal}
:::

::: proposition prop:lagr-conormal (Phân thớ đối pháp là Lagrange) {lean="none: Mathlib has no conormal bundles of submanifolds"}
$N^*K$ là một đa tạp con nhúng có số chiều $n$, và $\lambda$ bằng không trên nó. Vậy nó là một đa tạp con Lagrange của $T^*Q$.
:::

::: proof
Cho $k = \dim K$. Theo @thm:sie-slice-chart, quanh mỗi điểm của $K$ có một bản đồ $(q_1, \dots, q_n)$ của $Q$ mà trong đó $K$ là tập $q_{k+1} = \dots = q_n = 0$. Ở đó $T_qK$ được sinh bởi $\partial_{q_1}, \dots, \partial_{q_k}$. Trong các tọa độ chính tắc của $T^*Q$ trên bản đồ này, $N^*K$ là tập
$$ q_{k+1} = \dots = q_n = 0 , \quad p_1 = \dots = p_k = 0 . $$
Đây là một không gian con tọa độ có số chiều $k + (n - k) = n$, nên $N^*K$ là một đa tạp con nhúng. Một vectơ tiếp xúc $v$ của $N^*K$ tại $(q, p)$ có $d\pi v \in T_qK$. Do đó $\lambda(v) = p(d\pi v) = 0$, và $\omega = -d\lambda$ bằng không trên $N^*K$.
:::

Phân thớ đối pháp của một điểm là thớ trên điểm đó, và phân thớ đối pháp của $Q$ là lát cắt không. Các đa tạp con $K$ khác nằm giữa hai thái cực này. Nếu ta dời $K$ bằng một vi phôi $h$ của $Q$, thì $N^*K$ được dời bằng nâng của nó, $\hat h(N^*K) = N^*h(K)$.

::: example ex:lagr-circle-conormal (Một đường tròn trong mặt phẳng)
Cho $K_r \subset \mathbb{R}^2$ là đường tròn bán kính $r$. Theo cách viết phức, $N^*K_r$ gồm các cặp $q = re^{i\theta}$ và $p = se^{i\theta}$ với $s \in \mathbb{R}$. Nó là một mặt trụ với các tọa độ $(\theta, s)$. Trên nó
$$ \lambda = \operatorname{Re}(\bar p\,dq) = \operatorname{Re}\bigl( se^{-i\theta} \cdot ire^{i\theta} \bigr)\,d\theta = 0 . $$
Với $p \ne 0$ cho $H = |p|$. Dòng của nó là $q' = p/|p|$, $p' = 0$. Nó dời $(q, p)$ đến $(q + tp/|p|, p)$. Vậy phần $s > 0$ của $N^*K_r$ đi đến phần $s > 0$ của $N^*K_{r+t}$, và phần $s < 0$ đi đến $N^*K_{r-t}$ với $t < r$. Đây là cách một mặt sóng di chuyển trong một môi trường đồng nhất: ra ngoài và vào trong với tốc độ $1$. Tại $t = r$ mặt sóng bên trong co lại thành một điểm. Đa tạp con Lagrange không nhận thấy điều đó. Phần $s < 0$ đi đến tập mọi $(0, p)$ với $p \ne 0$, vốn nằm trong phân thớ đối pháp của điểm $0$.
:::

@fig:lagr-conormal cho thấy các hướng đối pháp và mặt sóng đang di chuyển.

::: figure fig:lagr-conormal {fig=g16-lagr-conormal width=0.95}
Các hướng đối pháp dọc theo một đường cong trong mặt phẳng, với các đối vectơ được vẽ thành các mũi tên. (a) Một elip $K$. Tại mỗi điểm, các đối vectơ bằng không trên tiếp tuyến tạo thành một đường thẳng. Các đường thẳng này hợp lại là mặt $N^*K$ trong $\mathbb{R}^4$. (b) Dòng của $H = |p|$ trên phân thớ đối pháp của đường tròn bán kính $1$, trong thời gian $t = \frac12$. Các đối vectơ hướng ra ngoài đi đến đường tròn bán kính $\frac32$, và các đối vectơ hướng vào trong đi đến đường tròn bán kính $\frac12$.
:::

::: check chk:lagr-cotangent
1. Với những hằng số $a$ và $b$ nào thì đồ thị của $\alpha = q_2\,dq_1 + aq_1\,dq_2 + b\,dq_1$ trên $\mathbb{R}^2$ là Lagrange? Tìm $S$.
2. Đồ thị của $dS$ với $S = q_1^2q_2$ gặp lát cắt không ở đâu?
3. Mô tả $N^*K$ với một đường thẳng $K$ trong $\mathbb{R}^3$. Các thớ của $N^*K \to K$ có số chiều bao nhiêu?
4. Đồ thị của một dạng đóng khác không có khi nào là một phân thớ đối pháp không?
:::
