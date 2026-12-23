---
title: "Hai phép quay nhỏ"
source: content/G12-lie-groups/01-lie-groups-and-algebras/01-gliea-opening.md
source_hash: "2dd93133"
translator: agent
reviewed_by: ""
---

A9 đã khai triển hoán tử của hai ma trận nhỏ ở gần $I$ đến bậc hai (@prop:lalg-group-commutator). Điều mới ở đây là một công thức chính xác cho bốn phép xoay, đúng với mọi góc.

Đặt một cái hộp lên bàn. Xoay nó một góc $t$ quanh trục $x$, rồi một góc $t$ quanh trục $y$, rồi xoay ngược lại một góc $t$ quanh $x$, và ngược lại một góc $t$ quanh $y$. Các trục cố định trong căn phòng. Cái hộp có trở về vị trí đầu tiên của nó không?

Cho $X = \hat{e}_1$, $Y = \hat{e}_2$ và $Z = \hat{e}_3$ là các ma trận của $\mathfrak{so}(3)$ ứng với ba trục. Theo @prop:lgp-so3-cross, $[X, Y] = Z$. Các phép xoay góc $t$ quanh $x$ và $y$ là $R_x(t) = e^{tX}$ và $R_y(t) = e^{tY}$ (@prop:lgp-rodrigues). Phép xoay thứ nhất đứng ở bên phải, nên bốn phép xoay cùng nhau là
$$ P(t) = R_y(-t) \, R_x(-t) \, R_y(t) \, R_x(t) . $$ {#eq:gliea-four-turns}

::: proposition prop:gliea-four-turns (Góc của bốn phép xoay) {lean="none: phát biểu dùng góc của một phép quay trong không gian, mà thư viện này chưa định nghĩa"}
Với $0 \le t \le \pi$, $P(t)$ là một phép quay góc
$$ \theta(t) = 4 \arcsin\big( \sin^2 \tfrac{t}{2} \big) $$ {#eq:gliea-angle}
quanh một trục nào đó, và $P(t) = I - t^2 [X, Y] + t^3 S(t)$ với $S(t)$ bị chặn khi $0 \le t \le 1$.
:::

::: proof
Đặt $c = \cos \frac t2$, $s = \sin \frac t2$, $p = c + s\mathbf{i}$ và $q = c + s\mathbf{j}$. Theo @thm:lgp-su2-so3, $R_x(t) = \rho(p)$ và $R_y(t) = \rho(q)$, nên $P(t) = \rho(\bar q \bar p q p)$. Bây giờ
$$ pq = c^2 + cs\,\mathbf{i} + cs\,\mathbf{j} + s^2 \mathbf{k} , \qquad qp = c^2 + cs\,\mathbf{i} + cs\,\mathbf{j} - s^2 \mathbf{k} . $$
Phần thực của $\bar q \bar p q p = \overline{pq} \, qp$ là tích vô hướng của $pq$ và $qp$ trong $\mathbb{R}^4$. Nó bằng $c^4 + 2c^2s^2 - s^4 = 1 - 2s^4$, vì $(c^2 + s^2)^2 = 1$. Mặt khác, @thm:lgp-su2-so3 cho phần thực $\cos \frac\theta2 = 1 - 2\sin^2\frac\theta4$ ứng với một phép quay góc $\theta$. Vậy $\sin\frac\theta4 = s^2$ với một $\theta$ nằm giữa $0$ và $2\pi$.

Với khẳng định thứ hai, hãy đặt $-Y$ và $-X$ vào chỗ của $X$ và $Y$ trong @prop:lalg-group-commutator. Số hạng bậc hai là $[-Y, -X] = [Y, X] = -[X, Y]$.
:::

Vì $\sin^2\frac t2 = \frac{t^2}{4} - \frac{t^4}{48} + \cdots$, góc là $\theta(t) = t^2 - \frac{t^4}{12} + \cdots$. @fig:gliea-commutator so sánh nó với $t^2$.

::: figure fig:gliea-commutator {fig=g12-gliea-commutator width=0.85}
Góc $\theta(t)$ của bốn phép xoay theo góc $t$ của mỗi phép xoay (nét liền), và parabol $t^2$ (nét đứt), cả hai tính bằng độ. Với $t$ nhỏ, hai đường cong trùng khớp. Tại $t = 90^\circ$, góc là $120^\circ$ còn parabol cho $141.4^\circ$.
:::

::: example ex:gliea-four-turns (Các phép xoay nhỏ và các phép xoay một phần tư vòng)
Với $t = 0.1$, @eq:gliea-angle cho $\theta = 0.00999$, tức là $0.5725^\circ$. Tích
$$ R_y(-0.1) \, R_x(-0.1) \, R_y(0.1) \, R_x(0.1) $$
có vectơ quay (trục nhân với góc) là $(0.0005, -0.0005, -0.00997)$. Vectơ này gần với vectơ $(0, 0, -0.01)$ của $-[X, Y]/100$. Vậy cái hộp xoay khoảng nửa độ, và nó xoay ngược quanh trục thẳng đứng.

Với $t = 90^\circ$, ta có $\sin^2 45^\circ = \frac12$ và $\theta = 4 \cdot 30^\circ = 120^\circ$. Tích đưa $e_1 \mapsto -e_2$, $e_2 \mapsto e_3$, $e_3 \mapsto -e_1$. Đó là một phần ba vòng quanh đường chéo $(1, -1, -1)$, một trục rất khác trục thẳng đứng.
:::

::: pitfall pit:gliea-moving-axes
Nếu các trục gắn chặt vào cái hộp và xoay cùng nó thì mỗi phép xoay mới đứng ở bên phải. Khi đó tích là $R_x(t) R_y(t) R_x(-t) R_y(-t) = I + t^2[X, Y] + \cdots$, và cái hộp xoay xuôi quanh trục thẳng đứng. Một lỗi về dấu trong một móc thường đến từ một thay đổi thứ tự như vậy.
:::

Hai phần của ví dụ đặt ra hai câu hỏi khác nhau. [[lie-algebra-of-group|Đại số Lie]] có móc, và móc cho tác dụng của các phép xoay nhỏ. Nó biết được bao nhiêu về tác dụng của các phép xoay lớn? Chương 2 cho phần đầu của câu trả lời: ở gần $e$, móc xác định toàn bộ tích. Chương 4 cho phần thứ hai: điều còn lại là hình dạng của nhóm như một không gian. Chương này chuẩn bị cho cả hai. Nó tập hợp các nhóm mà ta nghiên cứu, và nó cho thấy cách đi từ một nhóm đến đại số Lie của nó và trở lại các sự kiện về nhóm.

::: check chk:gliea-opening
1. Tìm $P(t)$ với $t = 180^\circ$ mà không dùng công thức, và so sánh với @eq:gliea-angle.
2. Cái hộp xoay một góc bao nhiêu khi $t = 60^\circ$?
3. Góc $t$ có thể lớn đến đâu nếu cái hộp chỉ được xoay nhiều nhất một độ?
:::
