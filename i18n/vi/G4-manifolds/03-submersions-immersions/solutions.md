---
title: Lời giải
source: content/G4-manifolds/03-submersions-immersions/solutions.md
source_hash: "bb3a8b3e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sie-rank
1. Ma trận Jacobi là $\operatorname{diag}(2x, 1)$. Hạng của nó là $2$ khi $x \ne 0$ và là $1$ trên đường thẳng $x = 0$. Vậy $F$ là một phép ngập đúng trên tập mở $\{ x \ne 0 \}$.
2. Vận tốc $(-\sin t, \cos t, 1)$ không bao giờ bằng không, nên đường đinh ốc là một phép dìm. Vi phân của $x^2 + y^2$ có ma trận $(2x, 2y, 0)$, bằng không trên trục $z$. Vậy ánh xạ này không phải là một phép ngập, dù nó là phép ngập trên phần bù của trục $z$.
3. Một phép dìm cần một ánh xạ tuyến tính đơn ánh $T_pS^3 \to \mathbb{R}^2$, từ một không gian có số chiều $3$ vào một không gian có số chiều $2$. Không có ánh xạ nào như vậy.
:::

::: answer chk:sie-rank-theorem
1. $\varphi^{-1}(u, v) = (u - v^2, v)$, và $F \circ \varphi^{-1}(u, v) = u - v^2 + v^2 = u$.
2. Ở đây $Q(x, y) = x + y$ và $\varphi(x, y) = (x + y, y)$. Khi đó $F \circ \varphi^{-1}(u, y) = (u, u^2)$, nên $\tilde{R}(u, y) = u^2$ và $S(u) = u^2$.
3. Hạng của $x^3$ là $0$ tại $0$ và là $1$ tại các điểm khác, nên nó không là hằng gần $0$. Dạng với $r = 0$ sẽ làm $F$ là hằng gần $0$. Dạng với $r = 1$ sẽ làm $F = \psi^{-1} \circ \varphi$ là một vi phôi địa phương, với $F'(0) \ne 0$. Cả hai đều sai.
:::

::: answer chk:sie-embeddings
1. Không. Ánh xạ không trơn tại $t = 0$, vì $|t|$ không khả vi tại đó.
2. Nó là một phép dìm đơn ánh, và ánh xạ ngược của nó trên ảnh là góc trong $(0, 2\pi)$, liên tục trên đường tròn bỏ đi điểm $(1, 0)$. Vậy nó là một phép nhúng trơn. Nó không riêng: nghịch ảnh của đường tròn compact là $(0, 2\pi)$, không compact.
3. Khi đó $\gamma(t + 2) = \gamma(t)$, nên $\gamma$ không đơn ánh. Ảnh của nó là một đường cong đóng, ảnh của phép nhúng $[t] \mapsto \gamma(t)$ của đường tròn $\mathbb{R}/2\mathbb{Z}$, và nó không trù mật.
:::

::: answer chk:sie-submanifolds
1. Bản đồ đồng nhất của $\mathbb{R}^2$ là một bản đồ lát cắt có số chiều $1$ tại mỗi điểm, vì nó biến trục thành $\mathbb{R} \times 0$. Bản đồ $\hat\varphi$ tương ứng của nó là $(x, 0) \mapsto x$.
2. Không. Nó không mở trong $\mathbb{R}^2$ và không rời rạc, nên số chiều của nó phải là $1$. Theo @prop:sie-tangent-subspace, sẽ có một đường cong trơn $\gamma(t) = (\gamma_1(t), 0)$ trong nửa đường thẳng với $\gamma(0) = (0, 0)$ và $\gamma'(0) \ne 0$. Nhưng $\gamma_1 \ge 0$ và $\gamma_1(0) = 0$, nên $\gamma_1$ đạt cực tiểu tại $0$ và $\gamma_1'(0) = 0$.
3. Đường cong $t \mapsto (t, t^2)$ nằm trong $S$ và có vận tốc $(1, 2)$ tại $t = 1$. Vậy $T_{(1,1)}S$ là đường thẳng gồm các vectơ $(a, 2a)$.
:::

::: answer chk:sie-level-sets
1. Vi phân có ma trận $(2x, -2y)$, chỉ bằng không tại gốc tọa độ. Vì $f(\mathbf{0}) = 0$, giá trị $0$ là tới hạn và không chính quy. Tập mức $f^{-1}(1)$ không chứa gốc tọa độ, nên $1$ là một giá trị chính quy.
2. $\dim O(4) = 4 \cdot 3/2 = 6$, và $\dim SL(3, \mathbb{R}) = 9 - 1 = 8$.
3. Với $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$, ta có $df_{\mathbf{p}}(\mathbf{v}) = 2\,\mathbf{p} \cdot \mathbf{v}$. Hạt nhân của nó là $\mathbf{p}^\perp$.
:::

::: answer chk:sie-submersions
1. $H(1/\sqrt{2}, i/\sqrt{2}) = \big( 2 \cdot \tfrac{1}{\sqrt{2}} \cdot \tfrac{-i}{\sqrt{2}}, \ \tfrac12 - \tfrac12 \big) = (-i, 0)$, tức là điểm $(0, -1, 0)$ của $S^2$.
2. Không. Tại $(x, y) \in S^1$, đường tiếp xúc được sinh bởi $(-y, x)$, và vi phân biến vectơ này thành $-y$. Giá trị này bằng không tại $(\pm 1, 0)$, và đó là các điểm tới hạn.
3. Theo @prop:sie-open-map, ảnh sẽ vừa mở vừa compact, nên đóng. Vì $S^1 \times \mathbb{R}$ liên thông, ảnh sẽ là toàn bộ không gian này. Nhưng $S^1 \times \mathbb{R}$ không compact.
:::

::: answer chk:sie-immersed
1. Chỉ tại gốc tọa độ. Tập $E \setminus \{(0, 0)\}$ mở trong cả hai cấu trúc, và nó là một đa tạp con nhúng (@exr:sie-eight-not-submanifold). Theo tính duy nhất trong @thm:sie-slice-chart, cả hai cấu trúc thu hẹp thành cùng một cấu trúc trên tập này, với cùng các đường tiếp xúc.
2. Có. Với tôpô và cấu trúc thu hẹp, phép bao hàm là hợp của phép bao hàm của một tập con mở, vốn là một vi phôi địa phương, và phép bao hàm của $S$. Cả hai đều là phép dìm.
3. Có. Xem như một ánh xạ vào $E_\beta$, nó là hợp của $\beta$ với $t \mapsto t/2$, và $\beta$ là một vi phôi từ $(-\pi, \pi)$ lên $E_\beta$.
:::

::: answer chk:sie-link-g3
1. Nó là $f^{-1}(4)$ với $f = x^2 + y^2 + z^2$. Tại $(0, 0, 2)$, gradient là $(0, 0, 4)$, nên mặt phẳng tiếp xúc là tập các vectơ $(a, b, 0)$.
2. Ánh xạ $(x, y, z) \mapsto (x, y, z - x^2 + y^2)$ là một vi phôi của $\mathbb{R}^3$ biến mặt này lên mặt phẳng $z = 0$.
:::

## Bài tập

::: solution exr:sie-rank-square
Trong tọa độ thực, $F(x, y) = (x^2 - y^2, 2xy)$, với ma trận Jacobi
$$ \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix} , \qquad \det = 4(x^2 + y^2) . $$
Hạng bằng $2$ khi $z \ne 0$ và bằng $0$ tại $z = 0$. Theo định lý hàm ngược, $F$ là một vi phôi địa phương trên $\mathbb{C} \setminus \{0\}$. Điểm tới hạn duy nhất là $0$, nên giá trị tới hạn duy nhất là $F(0) = 0$. Mỗi $w \ne 0$ có hai căn bậc hai $\pm\sqrt{w}$, nên $F^{-1}(w)$ có hai điểm, còn $F^{-1}(0) = \{0\}$ có một điểm.
:::

::: solution exr:sie-torus-critical
Với $c = 0$, phương trình $(2 + \cos v)\sin u = 0$ nghĩa là $\sin u = 0$, vì $2 + \cos v \ge 1$. Vậy $u = 0$ hoặc $u = \pi$, và $h^{-1}(0)$ là hợp của hai đường tròn $v \mapsto X(0, v)$ và $v \mapsto X(\pi, v)$.

Với $c = 2$, ta cần $\sin u = 2/(2 + \cos v)$, và vế phải không vượt quá $1$ chỉ khi $\cos v \ge 0$. Với $|v| < \pi/2$ có hai nghiệm $u$ và $\pi - u$, với $u \in (0, \pi/2)$, và chúng gặp nhau tại $u = \pi/2$ khi $v = \pm\pi/2$. Vậy các nghiệm tạo thành một đường cong đóng bao quanh điểm cực đại $(\pi/2, 0)$, và $h^{-1}(2)$ là một đường tròn.

Các giá trị $c \ne \pm 1, \pm 3$ là chính quy, nên các tập mức của chúng là nhúng. Với $c = \pm 3$, tập mức là một điểm duy nhất, một đa tạp con nhúng có số chiều $0$. Với $c = 1$, viết $u = \pi/2 + a$ và $v = \pi + b$. Khi đó $\hat{h} = (2 - \cos b)\cos a = 1 + b^2/2 - a^2/2 + O(4)$. Vậy gần điểm tới hạn, tập mức gồm hai đường cong cắt nhau với hệ số góc $\pm 1$, và như trong @exr:sie-eight-not-submanifold, nó không phải là một đa tạp con nhúng tại đó. Giá trị $-1$ cũng vậy, nhờ phép đối xứng $u \mapsto -u$. Vậy câu trả lời là $c = \pm 1$.
:::

::: solution exr:sie-sl2
Gradient của $ad - bc$ là $(d, -c, -b, a)$. Nó chỉ bằng không tại ma trận không, mà ma trận này không thuộc $SL(2, \mathbb{R})$. Vậy $1$ là một giá trị chính quy, và $SL(2, \mathbb{R})$ là một đa tạp con nhúng đóng có số chiều $3$. Tại $I$, gradient là $(1, 0, 0, 1)$, và không gian tiếp xúc là $\{ a + d = 0 \}$, gồm các ma trận có vết $0$. Tại $A = \operatorname{diag}(2, 1/2)$, gradient là $(1/2, 0, 0, 2)$, và không gian tiếp xúc là tập các ma trận $\begin{pmatrix} \alpha & \beta \\ \gamma & \delta \end{pmatrix}$ với $\alpha/2 + 2\delta = 0$. Đó là tập $\{ AB : \operatorname{tr} B = 0 \}$. Các ma trận $\operatorname{diag}(t, 1/t)$ thuộc $SL(2, \mathbb{R})$ với mọi $t > 0$, nên nó không bị chặn và không compact.
:::

::: solution exr:sie-curve-immersion
Vận tốc $c'(t) = (3t^2 - 1, 2t)$ chỉ bằng không nếu $t = 0$ và $3t^2 = 1$, điều này không thể xảy ra. Vậy $c$ là một phép dìm trên mỗi khoảng. Nếu $c(s) = c(t)$ với $s \ne t$, thì $s^2 = t^2$ cho $s = -t$, và $t^3 - t = -(t^3 - t)$ cho $t^3 = t$, nên $\{s, t\} = \{1, -1\}$. Điểm kép duy nhất là $c(1) = c(-1) = (0, 1)$.

- Trên $\mathbb{R}$, $c$ là một phép dìm không đơn ánh.
- Trên $(-1, \infty)$, $c$ là một phép dìm đơn ánh. Khi $t \to -1$, điểm $c(t)$ dần tới $c(1)$, nên như trong @prop:sie-figure-eight, ảnh của $(1/2, 3/2)$ không mở trong ảnh, và $c$ không phải là một phép nhúng.
- Trên $(-1, 1)$, $c$ là một phép nhúng trơn. Nó mở rộng thành một ánh xạ liên tục đơn ánh từ đường tròn $[-1, 1]/(-1 \sim 1)$, là một đồng phôi lên ảnh compact của nó, và $c$ là thu hẹp của ánh xạ này lên đường tròn bỏ đi một điểm.

Ánh xạ $(t^3, t^2)$ là đơn ánh và là một đồng phôi lên ảnh của nó, với ánh xạ ngược $(x, y) \mapsto x^{1/3}$. Vận tốc $(3t^2, 2t)$ của nó bằng không tại $0$, nên nó không phải là một phép dìm, và không phải là một phép nhúng trơn.
:::

::: solution exr:sie-eight-not-submanifold
Giả sử $E$ là một đa tạp con nhúng có số chiều $k$. Nó không rời rạc, nên $k \ge 1$. Các đường cong $\beta$ và $\tilde\beta$ trơn vào $\mathbb{R}^2$, lấy giá trị trong $E$, và đi qua gốc tọa độ tại $t = 0$ với các vận tốc $(2, 1)$ và $(2, -1)$. Theo @prop:sie-tangent-subspace, cả hai vận tốc đều nằm trong $T_{(0,0)}E$, nên $k = 2$. Khi đó $E$ phải mở trong $\mathbb{R}^2$. Nhưng mỗi điểm của $E$ thỏa mãn $x^2 = 4y^2(1 - y^2)$, vì $\sin^2 2t = 4\sin^2 t \cos^2 t$, và một đa thức khác không không thể triệt tiêu trên một đĩa mở. Vậy $E$ không phải là một đa tạp con nhúng.

Tập $E \setminus \{(0, 0)\}$ là ảnh của $(-\pi, 0) \cup (0, \pi)$, và hai phần là các tập mở $\{ y < 0 \}$ và $\{ y > 0 \}$ của nó. Trên $(0, \pi)$, ánh xạ $\beta$ mở rộng thành một ánh xạ liên tục đơn ánh từ đường tròn $[0, \pi]/(0 \sim \pi)$, là một đồng phôi lên ảnh compact của nó. Vậy $\beta$ là một đồng phôi từ $(0, \pi)$ lên vòng tương ứng bỏ đi gốc tọa độ. Trên $(-\pi, 0)$ cũng vậy. Do đó thu hẹp của $\beta$ lên $(-\pi, 0) \cup (0, \pi)$ là một phép nhúng trơn, và ảnh $E \setminus \{(0, 0)\}$ của nó là một đa tạp con nhúng có số chiều $1$.
:::

::: solution exr:sie-tangent-on
Hạt nhân của $dF_A(B) = B^{\mathsf{T}} A + A^{\mathsf{T}} B$: viết $B = AC$ với $C = A^{\mathsf{T}} B$. Khi đó $B^{\mathsf{T}} A = C^{\mathsf{T}} A^{\mathsf{T}} A = C^{\mathsf{T}}$ và $A^{\mathsf{T}} B = C$, nên $dF_A(B) = C^{\mathsf{T}} + C$, bằng không khi và chỉ khi $C$ phản đối xứng.

Bằng đường cong: phép nhân trái $L_A(X) = AX$ là một đẳng cấu tuyến tính của $M(n, \mathbb{R})$ biến $O(n)$ lên chính nó. Một đường cong $\gamma$ trong $O(n)$ qua $I$ với $\gamma'(0) = C$ cho đường cong $A\gamma$ qua $A$ với vận tốc $AC$, và mỗi đường cong qua $A$ đều sinh ra từ đường cong $A^{-1}\gamma$ qua $I$. Theo @prop:sie-tangent-subspace, các vận tốc cho $T_A O(n) = A \, T_I O(n)$.

Với $A = \operatorname{diag}(1, -1)$ và $C = \begin{pmatrix} 0 & -s \\ s & 0 \end{pmatrix}$, ta có $AC = \begin{pmatrix} 0 & -s \\ -s & 0 \end{pmatrix}$. Vậy $T_A O(2)$ là đường thẳng gồm các ma trận đối xứng có đường chéo bằng không.
:::

::: solution exr:sie-graph-saddle
Ánh xạ $\varphi(x, y, z) = (x, y, z - xy)$ là một vi phôi của $\mathbb{R}^3$, với ánh xạ ngược $\varphi^{-1}(u_1, u_2, u_3) = (u_1, u_2, u_3 + u_1 u_2)$, và nó biến $S$ lên mặt phẳng $u_3 = 0$. Gradient của $F = z - xy$ là $(-y, -x, 1)$, không bao giờ bằng không, nên $0$ là một giá trị chính quy và $S = F^{-1}(0)$.

Tại $p = (1, 2, 2)$, nơi $(u_1, u_2) = (1, 2)$, các vectơ tọa độ của $\varphi$ là các cột của $D\varphi^{-1}$: $\partial/\partial u_1 = (1, 0, u_2) = (1, 0, 2)$ và $\partial/\partial u_2 = (0, 1, u_1) = (0, 1, 1)$. Theo @eq:sie-kernel, mặt phẳng tiếp xúc là hạt nhân của $\nabla F(p) = (-2, -1, 1)$, tức là mặt phẳng $-2a - b + c = 0$. Cả hai vectơ đều thỏa mãn phương trình này, nên hai mô tả trùng nhau.
:::

::: solution exr:sie-cone
1. Trên tập mở $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, hàm $g = x^2 + y^2 - z^2$ không có điểm tới hạn, nên $C \setminus \{\mathbf{0}\} = g^{-1}(0) \cap (\mathbb{R}^3 \setminus \{\mathbf{0}\})$ là một đa tạp con nhúng của tập mở đó, và các bản đồ lát cắt của tập mở đó là các bản đồ lát cắt của $\mathbb{R}^3$.
2. Phép chiếu liên tục và có ánh xạ ngược liên tục $(x, y) \mapsto (x, y, \sqrt{x^2 + y^2})$.
3. Giả sử $C_+$ là một đa tạp con nhúng. Số chiều của nó là $2$, vì $C_+ \setminus \{\mathbf{0}\}$ là một tập con mở của mặt ở phần 1. Đặt $P = T_{\mathbf{0}} C_+$ và chọn một mặt phẳng tọa độ mà trên đó phép chiếu $p$ của $P$ là đơn ánh. Khi đó $d(p \circ \iota)_{\mathbf{0}}$ là một đẳng cấu. Vậy theo định lý hàm ngược, $p$ biến một lân cận của $\mathbf{0}$ trong $C_+$ một cách vi phôi lên một tập mở của mặt phẳng, và gần $\mathbf{0}$, $C_+$ là đồ thị của một hàm trơn trên tập mở đó. Trên mặt phẳng $(x, y)$, hàm này là $\sqrt{x^2 + y^2}$, không khả vi tại $\mathbf{0}$. Trên mặt phẳng $(x, z)$ thì không thể, vì các điểm $(0, t, t)$ và $(0, -t, t)$ của $C_+$ nằm trên cùng một điểm $(0, t)$. Mặt phẳng $(y, z)$ cũng vậy. Vậy $C_+$ không phải là một đa tạp con nhúng.
:::

::: solution exr:sie-hopf-fibre
$H(1/\sqrt{2}, 1/\sqrt{2}) = (2 \cdot \tfrac12, \tfrac12 - \tfrac12) = (1, 0)$, tức là điểm $(1, 0, 0)$. Theo @prop:sie-hopf-map, thớ là $e^{it}(1, 1)/\sqrt{2}$, gồm các điểm $(\cos t, \sin t, \cos t, \sin t)/\sqrt{2}$ của $\mathbb{R}^4$. Ảnh của nó qua phép chiếu nổi là
$$ t \mapsto \frac{(\cos t, \sin t, \cos t)}{\sqrt{2} - \sin t} , $$
có $x_1 = x_3$. Nó chỉ cắt trục $x_3$ nếu $\cos t = \sin t = 0$, điều này không thể xảy ra.
:::

::: solution exr:sie-rank-normal-form
Ma trận Jacobi là $\begin{pmatrix} 1 & 1 \\ 2(x + y) & 2(x + y) \end{pmatrix}$. Các hàng của nó tỉ lệ với nhau và hàng thứ nhất khác không, nên hạng bằng $1$ tại mọi điểm. Bước 2 của chứng minh dùng $Q(x, y) = x + y$ và $\varphi(x, y) = (x + y, y)$, một đẳng cấu tuyến tính với $\varphi^{-1}(u, v) = (u - v, v)$. Khi đó $F \circ \varphi^{-1}(u, v) = (u, u^2)$, nên $S(u) = u^2$. Bước 4 dùng $\psi(a, b) = (a, b - a^2)$, một vi phôi của $\mathbb{R}^2$ với ánh xạ ngược $(a, b) \mapsto (a, b + a^2)$. Khi đó $\psi \circ F \circ \varphi^{-1}(u, v) = (u, 0)$. Ảnh của $F$ là parabol $b = a^2$, và tập mức trên $(a, a^2)$ là đường thẳng $x + y = a$.
:::

::: solution exr:sie-level-set-chart
Trên $\{ z > 0 \}$, hệ phương trình $u = x$, $v = y$, $s = x^2 + y^2 + z^2 - 1$ có nghiệm duy nhất $z = \sqrt{1 + s - u^2 - v^2}$ mỗi khi $1 + s - u^2 - v^2 > 0$. Vậy $\varphi$ là một song ánh từ nửa không gian lên tập mở $\{ 1 + s > u^2 + v^2 \}$, với ánh xạ ngược trơn
$$ \varphi^{-1}(u, v, s) = \big( u, v, \sqrt{1 + s - u^2 - v^2} \big) . $$
Một điểm nằm trong $S^2$ khi và chỉ khi $s = 0$, nên $\varphi$ là một bản đồ lát cắt với tọa độ lát cắt đứng cuối. Bản đồ $\hat\varphi(x, y, z) = (x, y)$ tương ứng của nó là phép chiếu bán cầu trên xuống đĩa. Bản đồ đồ thị của @prop:sie-graph cho $z = \sqrt{1 - x^2 - y^2}$ là một bản đồ lát cắt khác, $(x, y, z - \sqrt{1 - x^2 - y^2})$, xác định trên hình trụ dựng trên đĩa mở, nhưng nó cho cùng bản đồ $\hat\varphi$.
:::

::: solution exr:sie-dense-not-embedded
Nếu $(U, \varphi)$ là một bản đồ lát cắt, thì $U \cap S = \varphi^{-1}\big( \varphi(U) \cap (\mathbb{R}^k \times 0) \big)$ đóng trong $U$. Vậy một đa tạp con nhúng là đóng địa phương.

Cho $S$ đóng địa phương và trù mật, và $p \in S$ với $U$ như trên. Vì $U$ mở và $S$ trù mật, $U \cap S$ trù mật trong $U$. Nó cũng đóng trong $U$, nên $U \cap S = U$, và $U \subseteq S$. Vậy $S$ mở.

Với $c \in \mathbb{R}$, đặt $\gamma_c(t) = (e^{2\pi i t}, e^{2\pi i (\alpha t + c)})$. Nếu $\gamma_c(t) = \gamma(s)$, thì $t - s \in \mathbb{Z}$ và $\alpha(t - s) + c \in \mathbb{Z}$, nên $c \in \mathbb{Z} + \alpha\mathbb{Z}$. Tập này đếm được, nên ta có thể chọn $c$ nằm ngoài nó. Khi đó $\gamma_c(\mathbb{R})$ nằm trong $T^2 \setminus L$, và nó trù mật, vì nó là ảnh của $L$ qua phép quay nhân tố thứ hai một góc $e^{2\pi i c}$. Nếu $L$ là nhúng, thì nó sẽ mở và khác rỗng, và nó sẽ cắt tập trù mật $\gamma_c(\mathbb{R})$, điều này không thể xảy ra.
:::

::: solution exr:sie-hopf-cpn
Trong bản đồ trên $\{ z_j \ne 0 \}$, $\pi$ có các thành phần $z_k/z_j$ với $k \ne j$, trơn trên tập mở $z_j \ne 0$ của $\mathbb{C}^{n+1}$. Mỗi đường thẳng chứa các vectơ đơn vị, nên $\pi$ là toàn ánh. Hai vectơ đơn vị sinh ra cùng một đường thẳng khi và chỉ khi $w = \lambda z$ với $|\lambda| = 1$, và điều này cho các thớ.

Cho $z \in S^{2n+1}$ với $z_j \ne 0$, và cho $(c_k)_{k \ne j}$ là một vectơ đích bất kỳ trong $\mathbb{C}^n$. Cho $v$ có $v_j = 0$ và $v_k = c_k z_j$. Đạo hàm của $z_k/z_j$ theo $v$ là $(v_k z_j - z_k v_j)/z_j^2 = c_k$. Các hàm $z_k/z_j$ là hằng dọc theo hướng xuyên tâm $z$, nên điều tương tự đúng với $v' = v - \operatorname{Re}\langle v, z \rangle z$, một vectơ trực giao với $z$ và do đó tiếp xúc với $S^{2n+1}$. Vậy $d\pi_z$ là toàn ánh, và $\pi$ là một phép ngập.

Với $n = 1$, với các tọa độ $(z_1, z_2)$, bản đồ trên $\{ z_2 \ne 0 \}$ là $[z] \mapsto z_1/z_2$. Theo @eq:sie-hopf-chart, $H = \Phi \circ \pi$ với vi phôi $\Phi \colon \mathbb{C}P^1 \to S^2$, $\Phi([z]) = \varphi_N^{-1}(z_1/z_2)$ và $\Phi([1 : 0]) = N$.
:::

::: solution exr:sie-compact-no-submersion
Mỗi $dF_p$ là một ánh xạ tuyến tính đơn ánh giữa hai không gian có cùng số chiều, nên nó là một đẳng cấu, và $F$ là một phép ngập và là một vi phôi địa phương. Theo @prop:sie-open-map, $F$ là toàn ánh và $N$ compact. Mỗi điểm có một lân cận mà trên đó $F$ là đơn ánh, nên mỗi thớ là rời rạc. Thớ cũng đóng trong $M$ compact, nên nó compact và hữu hạn. Mặt phẳng $\mathbb{R}^2$ và mặt trụ $S^1 \times \mathbb{R}$ liên thông và không compact, nên không có phép dìm nào như vậy từ $S^2$ hay $T^2$ vào chúng.
:::

::: solution exr:sie-hopf
Viết $X_3 = x_3/(1 - x_4)$ cho tọa độ thứ ba của ảnh qua phép chiếu nổi.

1. Thớ trên cực nam là $(0, e^{it})$, gồm các điểm $(0, 0, \cos t, \sin t)$, với các ảnh $(0, 0, \cos t/(1 - \sin t))$. Ảnh này chỉ cắt mặt phẳng $X_3 = 0$ tại $t = -\pi/2$, tại gốc tọa độ, là điểm nằm trong $D$. Điểm $t = \pi/2$ là cực của phép chiếu.
2. Đặt $r = \sqrt{1 + |a|^2}$ và giả sử $a \ne 0$. Trên thớ, $x_3 = \cos t/r$ và $x_4 = \sin t/r$, nên $X_3 = 0$ khi và chỉ khi $\cos t = 0$. Tại $t = \pi/2$, điểm $z_1 = ia/r$ chiếu xuống một điểm cách trục một khoảng $(|a|/r)/(1 - 1/r) = |a|/(r - 1)$. Vì $r < 1 + |a|$, khoảng cách này lớn hơn $1$. Tại $t = -\pi/2$, khoảng cách là $|a|/(r + 1) < 1$. Vậy đúng một trong hai điểm nằm trong $D$.
3. Tại $t = -\pi/2$, ta có $dx_3/dt = -\sin t/r = 1/r$ và $x_3 = 0$, nên $dX_3/dt = (1/r)/(1 + 1/r) \ne 0$. Thớ cắt hoành mặt phẳng, và do đó cắt hoành đĩa $D$, tại một điểm, còn giao điểm kia của nó với mặt phẳng nằm ngoài đĩa đóng. Vậy số giao điểm với $D$ đếm có dấu là $\pm 1$, và số móc nối là $\pm 1$. Theo phần 1, điều này cũng đúng với thớ trên cực nam.
:::

::: solution exr:sie-whitney
1. Ma trận Jacobi có các cột $(2x, y, 0)$ và $(0, x, 1)$. Cột thứ hai khác không. Nếu cột thứ nhất là bội $\lambda$ của cột thứ hai, thì các phần tử thứ ba cho $\lambda = 0$, nên $x = y = 0$. Vậy $W$ là một phép dìm trừ tại gốc tọa độ.
2. $X = x^2 \ge 0$ và $Y^2 = x^2 y^2 = XZ^2$. Ngược lại, cho $Y^2 = XZ^2$ và $X \ge 0$. Nếu $Z \ne 0$, thì $W(Y/Z, Z) = (Y^2/Z^2, Y, Z) = (X, Y, Z)$. Nếu $Z = 0$, thì $Y = 0$ và $W(\sqrt{X}, 0) = (X, 0, 0)$.
3. $W(x, y) = W(x', y')$ cho $y = y'$, $x^2 = x'^2$ và $xy = x'y$. Nếu $x' = -x \ne 0$, thì $xy = 0$, nên $y = 0$. Vậy các điểm kép là $W(x, 0) = W(-x, 0) = (x^2, 0, 0)$, trên nửa trục $X > 0$.
4. Sau đây là phác thảo. Các điểm kép của $W$ tạo thành một đường cong kết thúc tại ảnh của gốc tọa độ. Gần một điểm kép mà tại đó hai tấm cắt nhau hoành, các điểm kép của một ánh xạ tạo thành một đường cong không có đầu mút, theo @thm:sie-regular-level-set áp dụng cho hiệu của hai tham số hóa địa phương. Whitney đã chứng minh rằng sau một thay đổi nhỏ, đường cong các điểm kép vẫn có một đầu mút gần gốc tọa độ. Tại một đầu mút như vậy, ánh xạ không thể là một phép dìm với các giao cắt hoành, nên điểm kỳ dị không thể bị xóa đi.
:::

::: solution exr:sie-compute
1. `RankAt` trả về $2$ tại mỗi điểm trong $1000$ điểm. Bằng tay, $X_u = (2 + \cos v)(-\sin u, 0, \cos u)$ và $X_v = (-\sin v \cos u, \cos v, -\sin v \sin u)$. Chúng trực giao, với độ dài $2 + \cos v$ và $1$. Vậy $dX^{\mathsf{T}} dX = \operatorname{diag}\big( (2 + \cos v)^2, 1 \big)$, và các giá trị kỳ dị là $2 + \cos v$ và $1$. `SingularValues` cho kết quả khớp với sai số trong phạm vi $10^{-10}$, và giá trị kỳ dị nhỏ nhất không bao giờ nhỏ hơn $1$.
2. Với $n = 20$ và $n = 200$, chương trình tìm được bốn điểm $(\pm\pi/2, 0)$ và $(\pm\pi/2, -\pi)$. Với $n = 50$, nó liệt kê hai điểm $(\pm\pi/2, 0)$ hai lần. Trong lưới đó, $\pi/2$ nằm chính giữa hai giá trị lưới của $u$, gradient có cùng độ dài tại cả hai giá trị, và cả hai đều vượt qua phép thử cực tiểu địa phương. Phương pháp Newton đưa cả hai về cùng một điểm. Một chương trình dùng chung sẽ gộp các điểm gần nhau hơn một ngưỡng sai số.
3. Gradient là $\big( (2 + \cos v)\cos u - 0.3\sin u, \ -\sin v \sin u \big)$. Nếu $\sin u = 0$, thành phần thứ nhất bằng $\pm(2 + \cos v) \ne 0$. Vậy $\sin v = 0$. Với $v = 0$ ta có $\tan u = 10$, và với $v = \pi$ ta có $\tan u = 10/3$. Có bốn điểm tới hạn, xấp xỉ $(1.4711, 0)$, $(-1.6705, 0)$, $(1.2793, \pi)$ và $(-1.8623, \pi)$, với các giá trị tới hạn $\pm\sqrt{9.09} \approx \pm 3.01496$ và $\pm\sqrt{1.09} \approx \pm 1.04403$. `Critical` tìm được cùng bốn điểm này, với $-\pi$ thay cho $\pi$.
:::

::: solution exr:sie-lean
Bổ đề `contMDiff_coe_sphere` của Mathlib nói rằng phép bao hàm của mặt cầu đơn vị là trơn.

```lean
open Metric Module in
open scoped Manifold ContDiff in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] {n : ℕ}
    [Fact (finrank ℝ E = n + 1)] :
    ContMDiff (𝓡 n) 𝓘(ℝ, E) ∞ ((↑) : sphere (0 : E) 1 → E) := by
  exact contMDiff_coe_sphere
```

Mathlib cho mặt cầu cấu trúc trơn của nó bằng các bản đồ chiếu nổi, như trong Chương 1. Việc phép bao hàm là một phép dìm, tức là mặt cầu là một đa tạp con nhúng, chính là nội dung của @thm:sie-regular-level-set cho $\lVert \mathbf{x} \rVert^2$.
:::
