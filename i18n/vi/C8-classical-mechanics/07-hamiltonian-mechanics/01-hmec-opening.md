---
title: "Từ vận tốc đến động lượng"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/01-hmec-opening.md
source_hash: "631c03a3"
translator: agent
reviewed_by: ""
---

Các phương trình Lagrange có dạng $\frac{d}{dt}(\partial L/\partial v^i) = \partial L/\partial q^i$. Đại lượng có tốc độ biến thiên được cho ở vế trái không phải là vận tốc. Nó là đạo hàm của $L$ theo vận tốc, và @pit:lagm-canonical-momentum gọi nó là động lượng chính tắc.

## Động lượng là một đối vectơ

Cho $L$ là một [[lagrangian-function|Lagrangian]] trên một đa tạp $Q$ có số chiều $n$ (@def:lagm-lagrangian). Trên không gian tiếp xúc $T_qQ$, hàm $v \mapsto L(q, v)$ là một hàm trơn trên một không gian vectơ. Đạo hàm của nó tại $v$ là một ánh xạ tuyến tính $T_qQ \to \mathbb{R}$, tức là một phần tử của [[cotangent-bundle|không gian đối tiếp xúc]] $T_q^*Q$ của @def:tgt-cotangent-space.

::: definition def:hmec-legendre-map (Ánh xạ Legendre) {lean="none: math3-lean có định nghĩa này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Với một Lagrangian $L$ trên $Q$, **ánh xạ Legendre** là ánh xạ $\mathbb{F}L \colon TQ \to T^*Q$ với
$$ \mathbb{F}L(q, v)(w) = \frac{d}{ds}L(q, v + sw)\Big|_{s = 0} , \qquad v, w \in T_qQ . $$ {#eq:hmec-legendre-map}
Đối vectơ $p = \mathbb{F}L(q, v)$ là **động lượng liên hợp** tại $(q, v)$. Trong một bản đồ tự nhiên các thành phần của nó là
$$ p_i = \frac{\partial L}{\partial v^i}(q, v) , \qquad i = 1, \dots, n . $$ {#eq:hmec-momentum}
Nếu $L$ phụ thuộc $t$, thì mỗi thời điểm có một ánh xạ như vậy.
:::

Định nghĩa chỉ dùng không gian vectơ $T_qQ$, nên nó không phụ thuộc vào bản đồ. Các thành phần cũng cho thấy điều này. Dưới một phép đổi bản đồ $\tilde{q} = \tau(q)$ các vận tốc biến đổi theo $\tilde{v} = D\tau(q)v$. Quy tắc dây chuyền cho $p = D\tau(q)^{\mathsf T}\tilde{p}$, và đó là quy tắc @eq:tgt-covector-change cho các đối vectơ. Vận tốc và động lượng không phải là các vectơ cùng loại, và chỉ có thể so sánh chúng khi đã cho $L$.

::: example ex:hmec-polar-momentum (Các động lượng trong tọa độ cực)
Với một điểm tự do có khối lượng $m$ trong mặt phẳng, $L = \frac12m(r'^2 + r^2\theta'^2)$. Vậy $p_r = mr'$ và $p_\theta = mr^2\theta'$. Đại lượng thứ hai là mômen động lượng của @eq:nwtn-m-polar. Nó không phải là khối lượng nhân với một thành phần của vận tốc, và nó có đơn vị khác với $p_r$. Tích $p_r \cdot r' + p_\theta \cdot \theta'$ có đơn vị của năng lượng, như trong mọi bản đồ.
:::

## Lagrangian chính quy và siêu chính quy

Để dùng $(q, p)$ thay cho $(q, v)$, ta phải quay trở lại được. Trong một bản đồ tự nhiên, cho $W = (\partial^2L/\partial v^i\partial v^j)$ là ma trận của @prop:lagm-second-order-field. Đạo hàm của $\mathbb{F}L$ trong các tọa độ $(q, v)$ và $(q, p)$ là
$$ \begin{pmatrix} I & 0 \\ * & W \end{pmatrix} , \qquad \text{với định thức} \quad \det W . $$ {#eq:hmec-fl-derivative}

::: definition def:hmec-hyperregular (Lagrangian chính quy và siêu chính quy) {lean="none: math3-lean có định nghĩa này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Một Lagrangian $L$ trên $Q$ được gọi là chính quy nếu $W$ khả nghịch tại mọi điểm của $TQ$. Nó là một **Lagrangian siêu chính quy** nếu $\mathbb{F}L \colon TQ \to T^*Q$ là một vi phôi. Nếu $L$ phụ thuộc $t$, điều này phải đúng tại mỗi thời điểm.
:::

Theo @eq:hmec-fl-derivative và định lý hàm ngược (@thm:inverse-function), $L$ là chính quy khi và chỉ khi $\mathbb{F}L$ là một [[local-diffeomorphism|vi phôi địa phương]]. Vậy một $L$ siêu chính quy là chính quy, nhưng điều ngược lại sai.

::: example ex:hmec-three-lagrangians (Ba Lagrangian trên đường thẳng)
1. Với $L = \frac12mv^2 - U(q)$ và $m > 0$ ta có $p = mv$. Lagrangian $L$ này là siêu chính quy.
2. Với $L = e^v$ ta có $p = e^v$ và $W = e^v > 0$. Lagrangian $L$ này là chính quy. Nhưng chỉ các động lượng $p > 0$ xuất hiện, nên $L$ không siêu chính quy.
3. Với $L = \frac14v^4$ ta có $p = v^3$. Ánh xạ là một song ánh, nhưng $W = 3v^2$ bằng $0$ tại $v = 0$, và nghịch đảo $v = p^{1/3}$ không trơn ở đó. Vậy $L$ không chính quy.
:::

Với một hệ cơ học, động năng là một [[riemannian-metric|mêtric Riemann]], và mọi thứ đều tốt đẹp.

::: proposition prop:hmec-natural-legendre (Ánh xạ Legendre của một hệ tự nhiên) {lean="none: math3-lean chứng minh điều này cho không gian cấu hình là một tập mở của một không gian vectơ, chưa cho mọi đa tạp"}
Cho $L = \frac12\langle v, v\rangle_q - U(q)$ là Lagrangian của một [[natural-mechanical-system|hệ cơ học tự nhiên]]. Khi đó $L$ là siêu chính quy, và
$$ \mathbb{F}L(q, v) = \langle v, \cdot\,\rangle_q . $$
Trong một bản đồ tự nhiên $p = W(q)v$, trong đó $W(q) = (g_{ij}(q))$ là ma trận của mêtric. Vậy trên mỗi không gian tiếp xúc $\mathbb{F}L$ là đẳng cấu tuyến tính $T_qQ \to T_q^*Q$ mà mêtric cho.
:::

::: proof
Ta có $L(q, v + sw) = L(q, v) + s\langle v, w\rangle_q + \frac12s^2\langle w, w\rangle_q$. Đạo hàm tại $s = 0$ là $\langle v, w\rangle_q$. Trong một bản đồ nó là $\sum g_{ij}(q)v^iw^j$, nên $p = W(q)v$ và ma trận của @def:hmec-hyperregular là $W(q)$. Nó xác định dương, nên $v = W(q)^{-1}p$. Do đó $\mathbb{F}L$ là một song ánh, và nghịch đảo của nó có các thành phần trơn, vì các phần tử của $W(q)^{-1}$ là trơn.
:::

@fig:hmec-legendre-map cho thấy ánh xạ này với một hạt cườm trên một elip. Không gian cấu hình là một đường tròn, và cả $TQ$ lẫn $T^*Q$ đều là hình trụ. Nhưng một đường tròn có vận tốc không đổi trong $TQ$ không phải là một đường tròn có động lượng không đổi trong $T^*Q$.

::: figure fig:hmec-legendre-map {fig=c8-hmec-legendre-map width=1.0}
Ánh xạ Legendre của một hạt cườm tự do có khối lượng $1$ trên một elip, tại điểm $(1.3\cos q, 0.7\sin q)$. (a) Phân thớ tiếp xúc với các đường cong $v = 0$, $v = \pm\frac12$ và $v = \pm1$. (b) Ảnh của chúng trong phân thớ đối tiếp xúc, với $p = (1.69\sin^2q + 0.49\cos^2q)\,v$. Mỗi đường thẳng đứng đi tới đường thẳng đứng có cùng $q$ bằng một ánh xạ tuyến tính, và hệ số phụ thuộc $q$.
:::

Với con lắc, hệ số là hằng: $p = m\ell^2v$. Vì vậy hai bức tranh pha của nó trông giống nhau.

::: check chk:hmec-opening
1. Tìm động lượng liên hợp của $L = \frac12m\ell^2v^2 + bv$ với một hằng số $b$. $L$ có siêu chính quy không?
2. Một điểm chuyển động với $L = -mc_0^2\sqrt{1 - v^2/c_0^2}$ khi $\lvert v\rvert < c_0$. Chứng tỏ rằng $v \mapsto p$ là một song ánh từ $(-c_0, c_0)$ lên $\mathbb{R}$, và tìm $v$ từ $p$.
3. Trong tọa độ cực, biểu diễn $p_r$ và $p_\theta$ qua $x$, $y$, $p_x$ và $p_y$.
:::
