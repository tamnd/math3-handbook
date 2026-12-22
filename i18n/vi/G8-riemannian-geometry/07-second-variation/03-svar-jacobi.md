---
title: "Điểm liên hợp và đường cong ngắn nhất"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/03-svar-jacobi.md
source_hash: "e3d5d419"
translator: agent
reviewed_by: ""
---

Từ đây về sau, $\gamma \colon [0, b] \to M$ là một đường trắc địa có tốc độ đơn vị từ $p = \gamma(0)$. Chừng nào chưa có điểm liên hợp, các trường Jacobi là lời giải của một bài toán cực tiểu.

## Bổ đề chỉ số

::: lemma lem:svar-index-lemma (Bổ đề chỉ số)
Giả sử không điểm $\gamma(t)$ nào với $0 < t \le b$ liên hợp với $p$ dọc theo $\gamma$. Cho $V$ là một trường trơn từng khúc dọc theo $\gamma$ với $V \perp \gamma'$, và cho $J$ là trường Jacobi với $J(0) = V(0)$ và $J(b) = V(b)$. Khi đó
$$ I(J, J) \le I(V, V) , $$ {#eq:svar-index-lemma}
với đẳng thức chỉ khi $V = J$. Nói riêng, $I(V, V) > 0$ với mỗi $V \ne 0$ trong $\mathcal{V}$.
:::

::: proof
*Ý tưởng: so sánh $V$ với các trường Jacobi bắt đầu từ $0$, bằng phương pháp biến thiên hằng số. Hàm dưới dấu tích phân trở thành một bình phương cộng với một đạo hàm.*

Trường $J$ tồn tại và duy nhất theo @exr:jac-boundary-values. Theo @eq:jac-tangential, $\langle J, \gamma' \rangle$ là hàm tuyến tính của $t$ và bằng $0$ tại hai đầu mút, nên $J \perp \gamma'$.

*Trường hợp $V(0) = 0$.* Trong một khung trực chuẩn song song $E_1, \dots, E_{n-1}$ của không gian vuông góc với $\gamma'$, ta có $V = \sum_a v_a E_a$ với một hàm vectơ $v$. Gọi $r$ là ma trận của $R_\gamma$ và $A$ là ma trận của @eq:jac-matrix, nên $A'' + rA = 0$, $A(0) = 0$ và $A'(0) = 1$. Vì không có điểm liên hợp, $A(t)$ khả nghịch với $0 < t \le b$, và ta viết $v = Aw$ với $w = A^{-1}v$. Hàm $w$ trơn từng khúc trên $(0, b]$. Nó cũng trơn tại $0$. Thật vậy, ở đó $A$ và $v$ trơn và triệt tiêu, nên $A(t) = tB(t)$ và $v(t) = tv_1(t)$ với $B$ và $v_1$ trơn, và $B(0) = A'(0) = 1$. Vậy $w = B^{-1} v_1$ gần $0$.

Ta có $v' = A'w + Aw'$. Theo @eq:jac-lagrange, $\langle Aw, A'w' \rangle = \langle A'^{\mathsf{T}} A w, w' \rangle = \langle A^{\mathsf{T}} A' w, w' \rangle = \langle A'w, Aw' \rangle$. Do đó $\langle Aw, A'w \rangle' = |A'w|^2 + 2 \langle A'w, Aw' \rangle - \langle rAw, Aw \rangle$, và
$$ |v'|^2 - \langle rv, v \rangle = |Aw'|^2 + \langle Aw, A'w \rangle' . $$ {#eq:svar-square}
Hàm $\langle Aw, A'w \rangle$ liên tục và bằng $0$ tại $t = 0$. Vậy
$$ I(V, V) = \int_0^b |Aw'|^2 \, dt + \langle v(b), A'(b) w(b) \rangle . $$ {#eq:svar-index-square}
Với trường $J$, vị trí của $w$ là hàm hằng $w(b)$, vì $Aw(b)$ cho một trường Jacobi có đúng các giá trị cần thiết tại $0$ và $b$. Vậy $I(V, V) - I(J, J) = \int_0^b |Aw'|^2 \, dt \ge 0$. Nếu hiệu này bằng $0$, thì $w' = 0$, nên $w = w(b)$ và $V = J$. Với $V(b) = 0$ ta có $J = 0$, và từ đó có khẳng định cuối cùng.

*Trường hợp tổng quát.* Trường $W = V - J$ thuộc $\mathcal{V}$. Theo @eq:svar-parts, $I(J, W) = 0$, nên $I(V, V) = I(J, J) + I(W, W)$. Theo trường hợp thứ nhất, $I(W, W) \ge 0$, với đẳng thức chỉ khi $W = 0$.
:::

Các số hạng hỗn hợp là một đạo hàm vì $A'^{\mathsf{T}} A$ đối xứng. Chương 9 dùng bổ đề này với $V(0) = 0$.

## Trước điểm liên hợp đầu tiên

::: proposition prop:svar-near (Ngắn nhất so với các đường cong ở gần)
Giả sử không $\gamma(t)$ nào với $0 < t \le b$ liên hợp với $p$ dọc theo $\gamma$. Khi đó có một $\varepsilon > 0$ sao cho $L(c) \ge b$ với mỗi đường cong trơn từng khúc $c \colon [0, b] \to M$ từ $\gamma(0)$ đến $\gamma(b)$ thỏa mãn $d(c(t), \gamma(t)) < \varepsilon$ với mọi $t$.
:::

::: proof
*Ý tưởng: nâng các đường cong ở gần lên không gian tiếp xúc, rồi dùng bổ đề Gauss ở đó.* Đặt $\xi = \gamma'(0)$, và đặt $\Phi(t, u) = (t, \exp_p u)$ với $u$ trong miền xác định của $\exp_p$. Theo @thm:jac-conjugate-critical, đạo hàm của $\exp_p$ khả nghịch tại mỗi $t\xi$ với $0 \le t \le b$. Vậy $\Phi$ là một vi phôi địa phương tại mỗi điểm của tập compact $C = \{(t, t\xi) : 0 \le t \le b\}$, và nó đơn ánh trên $C$.

Khi đó $\Phi$ đơn ánh trên một tập mở chứa $C$. Nếu không, có các điểm $x_k \ne y_k$ với $\Phi(x_k) = \Phi(y_k)$ mà khoảng cách đến $C$ tiến đến $0$. Với một dãy con, $x_k \to x \in C$ và $y_k \to y \in C$. Vậy $\Phi(x) = \Phi(y)$ và $x = y$. Nhưng $\Phi$ đơn ánh gần $x$, mâu thuẫn. Vậy $\Phi$ biến một tập mở $U \supset C$ vi phôi lên một tập mở $W$. Tập $W$ chứa tập compact gồm các điểm $(t, \gamma(t))$. Vậy với một $\varepsilon > 0$ nào đó, nó chứa mọi $(t, q)$ với $0 \le t \le b$ và $d(q, \gamma(t)) < \varepsilon$.

Với một đường cong $c$ như trong mệnh đề, đặt $(t, u(t)) = \Phi^{-1}(t, c(t))$. Khi đó $u$ là một đường cong trơn từng khúc trong $T_pM$ với $c = \exp_p \circ \, u$, $u(0) = 0$ và $u(b) = b\xi$. Ở nơi $u \ne 0$, bổ đề Gauss cho $|c'| \ge \big| |u|' \big|$, như trong chứng minh của @thm:rgeo-locally-shortest. Sau không điểm cuối cùng của $u$, hàm $|u|$ đi từ $0$ đến $b$, nên $L(c) \ge b$.
:::

Điều kiện “ở gần” là cần thiết. Trên mặt trụ $S^1 \times \mathbb{R}$, không đường trắc địa nào có điểm liên hợp. Nhưng một cung tròn đi quá nửa vòng thì dài hơn đường đi ở phía bên kia.

## Sau điểm liên hợp đầu tiên

::: theorem thm:svar-jacobi (Jacobi)
Cho $\gamma(t_0)$ liên hợp với $\gamma(0)$ dọc theo $\gamma$, với $0 < t_0 < b$. Khi đó với mỗi $\varepsilon > 0$ có một đường cong $c$ từ $\gamma(0)$ đến $\gamma(b)$ ngắn hơn $\gamma$ và thỏa mãn $d(c(t), \gamma(t)) < \varepsilon$ với mọi $t$. Nói riêng, $d(\gamma(0), \gamma(b)) < b$.
:::

::: proof
*Ý tưởng: một trường đi theo một trường Jacobi cho đến $t_0$ và sau đó bằng $0$ có $I = 0$ và có một chỗ gãy. Ta được lợi khi cắt bớt chỗ gãy.*

Cho $J \ne 0$ là một trường Jacobi với $J(0) = 0$ và $J(t_0) = 0$. Nó vuông góc với $\gamma'$, và $J'(t_0) \ne 0$, vì $J \ne 0$. Đặt $V = J$ trên $[0, t_0]$ và $V = 0$ trên $[t_0, b]$. Khi đó $V \in \mathcal{V}$, và bước nhảy duy nhất của nó là $\Delta V'(t_0) = -J'(t_0)$. Theo @eq:svar-parts, $I(V, W) = \langle J'(t_0), W(t_0) \rangle$ với $W \in \mathcal{V}$, nên $I(V, V) = 0$. Chọn một $W \in \mathcal{V}$ với $W(t_0) = -J'(t_0)$. Khi đó $I(V + \eta W, V + \eta W) = -2\eta \, |J'(t_0)|^2 + \eta^2 I(W, W)$, và số này âm với $\eta > 0$ nhỏ. Theo @cor:svar-minimum, các đường cong $\exp(s(V + \eta W))$ ngắn hơn $\gamma$ với $s \ne 0$ nhỏ. Khi $s \to 0$, chúng tiến đến $\gamma$ đều theo $t$.
:::

Trên mặt cầu, ta nhìn thấy được lập luận này (@fig:svar-corner). Hãy đi đến $-p$ dọc theo một nửa đường tròn lớn khác, rồi đi tiếp dọc theo $\gamma$. Đường cong gấp khúc này dài bằng $\gamma$, và ta có thể cắt bớt chỗ gãy của nó tại $-p$.

::: figure fig:svar-corner {fig=g8-svar-corner width=1.0}
(a) Đường trắc địa $\gamma$ có độ dài $4$ trên $S^2$ đi qua điểm liên hợp $-p$. Đường cong nét đứt đi đến $-p$ dọc theo một nửa đường tròn khác, tạo góc $0.5$ với $\gamma$. Cùng với phần còn lại của $\gamma$, nó cũng có độ dài $4$. Đường cắt ngắn làm cho nó ngắn hơn. (b) Chỗ gãy trong các tọa độ dọc theo $\gamma$ và ngang qua nó, với độ dài của ba phần.
:::

Tại chính điểm liên hợp, với $b = t_0$, ta chưa kết luận được gì. Một nửa đường tròn lớn trên $S^2$ là một đường cong ngắn nhất. Nhưng hãy lấy một mặt và một hướng $\alpha$ mà ở đó khoảng cách $\rho(\alpha)$ đến điểm liên hợp đầu tiên $c(\alpha)$ có $\rho'(\alpha) \ne 0$. Theo @eq:jac-envelope, một đường trắc địa lân cận, nối tiếp bởi một phần của quỹ tích liên hợp, dẫn đến $c(\alpha)$ và có cùng độ dài $\rho(\alpha)$. Ở đó, quỹ tích liên hợp không phải là một đường trắc địa: nếu không, mọi đường trắc địa tiếp xúc với nó sẽ trùng nhau. Vậy ta có thể làm ngắn đường cong này, và $\gamma_\alpha$ kéo đến $c(\alpha)$ không ngắn nhất so với các đường cong ở gần.

::: check chk:svar-jacobi
1. Trong bổ đề chỉ số cho $\mathbb{R}^n$, $A(t) = t$. Hàm $w$ là gì với $V(t) = t^2 E$ trên $[0, 1]$, và $I(V, V)$ và $I(J, J)$ bằng bao nhiêu?
2. Một đường trắc địa có tốc độ đơn vị trong $\mathbb{C}P^2$ có độ dài $1.6$. Nó có phải là một đường cong ngắn nhất không?
3. Một đa tạp đầy đủ có $K \le 0$. Một đường trắc địa trong nó có thể không ngắn nhất giữa hai đầu mút của nó không? Nó có thể không ngắn nhất so với các đường cong ở gần không?
:::
