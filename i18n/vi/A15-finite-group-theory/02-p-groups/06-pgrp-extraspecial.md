---
title: "Nhóm siêu đặc biệt"
source: content/A15-finite-group-theory/02-p-groups/06-pgrp-extraspecial.md
source_hash: "9c1e86c8"
translator: agent
reviewed_by: ""
---

Các nhóm không abel cấp $p^3$ là những $p$-nhóm nhỏ nhất không abel. Trong mục này, ta dán các bản sao của chúng với nhau dọc theo các tâm. Kết quả là một họ nhóm mà đại số tuyến tính cho câu trả lời đầy đủ.

## Tích tâm

::: definition def:pgrp-central-product (Tích tâm) {lean="none: không có trong Mathlib"}
Một nhóm $G$ là **tích tâm** của các nhóm con $H$ và $K$ của nó nếu $G = HK$ và mỗi phần tử của $H$ giao hoán với mỗi phần tử của $K$. Nếu $H$ và $K$ là các $p$-nhóm có tâm cấp $p$, thì gọi $H \circ K$ là thương của $H \times K$ theo nhóm con gồm mọi $(z, \varphi(z)^{-1})$, trong đó $\varphi : Z(H) \to Z(K)$ là một đẳng cấu.
:::

Trong một tích tâm, nhóm $H \cap K$ nằm trong tâm. Trong $H \circ K$, hai tâm được dán thành một nhóm con cấp $p$, nên $|H \circ K| = |H||K|/p$. Các ảnh của $H$ và $K$ đẳng cấu với $H$ và $K$, và $H \circ K$ là tích tâm của chúng. Với $p = 2$, chỉ có một cách chọn $\varphi$. Với các nhóm dưới đây, cách chọn cũng không quan trọng, theo @thm:pgrp-extraspecial.

::: definition def:pgrp-extraspecial (Nhóm siêu đặc biệt) {lean="none: không có trong Mathlib"}
Một $p$-nhóm $P$ là một **nhóm siêu đặc biệt** nếu $|Z(P)| = p$ và $P/Z(P)$ là một nhóm abel sơ cấp có nhiều hơn một phần tử.
:::

Khi đó $P$ không abel, và $1 \ne P' \le Z(P)$. Vậy $P' = Z(P)$. Ngoài ra $\Phi(P) = P'P^p \le Z(P)$, và ta được $P' = Z(P) = \Phi(P)$. Mỗi nhóm không abel cấp $p^3$ là siêu đặc biệt (@exr:pgrp-order-p-cubed). Nếu $H$ và $K$ là siêu đặc biệt, thì $H \circ K$ cũng vậy. Thật vậy, lớp của $(h, k)$ nằm trong tâm chỉ khi $h$ và $k$ nằm trong tâm, và thương theo tâm là $H/Z(H) \times K/Z(K)$.

## Hoán tử và lũy thừa xem như các dạng

Cho $P$ là siêu đặc biệt, cho $z$ sinh ra $Z(P)$, và viết $V = P/Z(P)$ cho thương, xem như một không gian vectơ trên $\mathbb{F}_p$. Ta viết các phần tử của nó là $\bar x$, và ta cộng chúng.

::: lemma lem:pgrp-commutator-form (Các dạng của một nhóm siêu đặc biệt) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm siêu đặc biệt.

1. Công thức $[x, y] = z^{\beta(\bar x, \bar y)}$ xác định một dạng symplectic $\beta$ trên $V$, tức là một dạng thay phiên với $\beta(v, \cdot) \ne 0$ với mỗi $v \ne 0$. Vậy $\dim V = 2n$ là số chẵn, và $|P| = p^{1 + 2n}$.
2. Nếu $p$ lẻ, thì $x^p = z^{\lambda(\bar x)}$ xác định một dạng tuyến tính $\lambda$ trên $V$.
3. Nếu $p = 2$, thì $x^2 = z^{q(\bar x)}$ xác định một dạng toàn phương $q$ trên $V$ với $q(v + w) = q(v) + q(w) + \beta(v, w)$.
:::

::: proof
1. Một hoán tử không thay đổi khi ta nhân $x$ hoặc $y$ với một phần tử nằm trong tâm, nên $\beta$ xác định tốt. Nó cộng tính theo cả hai biến theo @lem:pgrp-commutator-rules, vì các hoán tử nằm trong tâm, và $\beta(v, v) = 0$. Nếu $\beta(\bar x, \cdot) = 0$, thì $x$ nằm trong tâm và $\bar x = 0$. Số chiều là chẵn theo @thm:form-symplectic-basis.

2. và 3. Vì $V$ là abel sơ cấp, $x^p$ nằm trong $Z(P)$. Với $c \in Z(P)$, ta có $(xc)^p = x^p$. Theo @prop:pgrp-class-two, $(xy)^p = x^py^p[y, x]^{p(p-1)/2}$. Với $p$ lẻ, nhân tử cuối là 1. Với $p = 2$, nó là $[y, x] = [x, y]$.
:::

Bây giờ ta có một cuốn từ điển giữa nhóm và một không gian có dạng. Hai phần tử giao hoán khi và chỉ khi các lớp của chúng trực giao đối với $\beta$. Một nhóm con chứa $Z(P)$ là abel khi và chỉ khi ảnh của nó là một không gian con mà trên đó $\beta$ bằng 0. @fig:pgrp-commutator-form vẽ hai nhóm cấp 32 theo cách này.

::: figure fig:pgrp-commutator-form {fig=a15-pgrp-commutator-form width=1}
Hai nhóm siêu đặc biệt cấp 32. Mười lăm điểm là các vectơ khác 0 của $V = \mathbb{F}_2^4$. Hai lớp giao hoán khi và chỉ khi các điểm của chúng nằm trên một trong 15 đường thẳng, và một số đường thẳng được vẽ thành cung. Một điểm được tô nếu $q = 0$, tức là nếu hai phần tử trong lớp của nó có cấp 2. Trái: $D_4 \circ D_4$ với chín điểm được tô, nằm trên sáu đường thẳng đậm. Phải: $D_4 \circ Q_8$ với năm điểm được tô, và không có hai điểm nào trong số đó giao hoán.
:::

## Hai nhóm cho mỗi cấp

::: theorem thm:pgrp-extraspecial (Phân loại các nhóm siêu đặc biệt) {lean="none: không có trong Mathlib"}
Với mỗi số nguyên tố $p$ và mỗi $n \ge 1$, sai khác một phép đẳng cấu, có đúng hai nhóm siêu đặc biệt cấp $p^{1+2n}$. Mỗi nhóm trong hai nhóm là một tích tâm của $n$ nhóm không abel cấp $p^3$.

1. Nếu $p$ lẻ, thì một nhóm có số mũ $p$ và nhóm kia có số mũ $p^2$.
2. Nếu $p = 2$, thì một nhóm là $D_4 \circ \dots \circ D_4$ với $n$ nhân tử, và trong nó $x^2 = 1$ có $2^{2n} + 2^n$ nghiệm. Nhóm kia là $D_4 \circ \dots \circ D_4 \circ Q_8$ với $n - 1$ nhân tử $D_4$, và trong nó $x^2 = 1$ có $2^{2n} - 2^n$ nghiệm.
:::

Người ta viết $p_+^{1+2n}$ và $p_-^{1+2n}$ cho hai nhóm này, theo thứ tự trong định lý.

::: proof
Kế hoạch là chọn một cơ sở symplectic của $V$ mà trên đó các lũy thừa bậc $p$ nhận những giá trị định trước. Các giá trị như thế xác định nhóm.

*Các giá trị xác định nhóm.* Cho $\bar x_1, \bar y_1, \dots, \bar x_n, \bar y_n$ là một cơ sở symplectic của $V$, sao cho $[x_i, y_i] = z$ và mọi cặp khác của các phần tử này giao hoán. Đặt $x_i^p = z^{a_i}$ và $y_i^p = z^{b_i}$. Gọi $E$ là nhóm có các phần tử sinh $x_i, y_i, z$, các hệ thức này, $z^p = 1$, và các hệ thức nói rằng $z$ giao hoán với mọi phần tử sinh. Trong $E$, mỗi phần tử viết được dưới dạng $x_1^{i_1}y_1^{j_1} \cdots x_n^{i_n}y_n^{j_n}z^k$ với các số mũ từ 0 đến $p - 1$. Vậy $|E| \le p^{1 + 2n}$. Theo @thm:pres-dyck, có một đồng cấu từ $E$ lên $P$, và nó là một đẳng cấu. Vậy hai nhóm siêu đặc biệt có cùng các số $a_i, b_i$ thì đẳng cấu. Hơn nữa, $P$ là tích tâm của các nhóm $\langle x_i, y_i \rangle$, và mỗi nhóm trong số đó có cấp $p^3$ và không abel.

*$p$ lẻ.* Nếu $\lambda = 0$, thì mọi $a_i$ và $b_i$ đều bằng 0, và $P$ có số mũ $p$. Giả sử $\lambda \ne 0$. Ánh xạ $v \mapsto \beta(v, \cdot)$ từ $V$ tới không gian đối ngẫu của nó là đơn ánh, nên nó là song ánh, và $\lambda = \beta(v, \cdot)$ với một $v \ne 0$ nào đó. Chọn $w$ với $\beta(v, w) = 1$. Khi đó $V$ là tổng trực tiếp của $\langle v, w \rangle$ và không gian trực giao của nó. Vậy $v, w$ cùng với một cơ sở symplectic của không gian trực giao tạo thành một cơ sở symplectic của $V$. Các giá trị của $\lambda$ trên cơ sở này là $\lambda(w) = 1$ và 0 với mọi vectơ còn lại. Vậy có nhiều nhất một nhóm với $\lambda \ne 0$, và nó có số mũ $p^2$.

Cả hai nhóm đều tồn tại. Trong $U_3(\mathbb{F}_p)$, ánh xạ lũy thừa bằng 0, vì $(a, b, c)^p = 1$ theo @prop:pgrp-class-two. Nhóm $M_{p^3}$ của @eq:pgrp-modular có số mũ $p^2$. Vậy $U_3(\mathbb{F}_p) \circ \dots \circ U_3(\mathbb{F}_p)$ và $M_{p^3} \circ U_3(\mathbb{F}_p) \circ \dots \circ U_3(\mathbb{F}_p)$ là hai nhóm cần tìm.

*Số nguyên tố 2, nhiều nhất hai nhóm.* Cho $W$ là một mặt phẳng với một cơ sở $v, w$ và $\beta(v, w) = 1$. Khi đó $q(v + w) = q(v) + q(w) + 1$. Vậy trong ba vectơ khác 0 của $W$, hoặc có một vectơ có giá trị 1, hoặc cả ba đều có giá trị 1. Trong trường hợp thứ nhất, ta chọn được cơ sở với $q(v) = q(w) = 0$ và gọi $W$ là một $D$-mặt phẳng. Trong trường hợp thứ hai, mọi giá trị là 1, và ta gọi $W$ là một $Q$-mặt phẳng. Chẳng hạn, $V$ là một $D$-mặt phẳng với $D_4$ và là một $Q$-mặt phẳng với $Q_8$.

Không gian $V$ là một tổng trực giao của $n$ mặt phẳng. Giả sử hai trong số đó là $Q$-mặt phẳng, với các cơ sở $v_1, w_1$ và $v_2, w_2$. Tổng của chúng cũng là tổng trực giao của
$$
\langle v_1 + v_2, \ w_1 \rangle \quad \text{và} \quad \langle v_2, \ w_1 + w_2 \rangle .
$$
Thật vậy, $\beta(v_1 + v_2, w_1 + w_2) = 1 + 1 = 0$, và ba tích còn lại giữa hai mặt phẳng đều bằng 0. Ta có $q(v_1 + v_2) = 1 + 1 = 0$ và $q(w_1 + w_2) = 0$. Vậy cả hai mặt phẳng mới là $D$-mặt phẳng. Theo cách này, ta thay được các $Q$-mặt phẳng từng cặp một cho đến khi còn nhiều nhất một $Q$-mặt phẳng. Theo bước thứ nhất, có nhiều nhất hai nhóm. Chúng là hai tích trong định lý, vì tổng của các không gian ứng với tích tâm.

*Số nguyên tố 2, phép đếm.* Đặt $S(V) = \sum_{v \in V} (-1)^{q(v)}$. Với một tổng trực giao, $S(V_1 \oplus V_2) = S(V_1)S(V_2)$. Một $D$-mặt phẳng có $S = 3 - 1 = 2$, và một $Q$-mặt phẳng có $S = 1 - 3 = -2$. Vậy $S(V) = 2^n$ nếu không có $Q$-mặt phẳng, và $S(V) = -2^n$ nếu có một $Q$-mặt phẳng. Số các $v$ với $q(v) = 0$ là $\frac12(2^{2n} + S(V))$. Mỗi $v$ như thế là lớp của hai phần tử $x$, và cả hai có $x^2 = 1$. Vậy số nghiệm là $2^{2n} + S(V)$. Số này khác nhau với hai nhóm, nên chúng không đẳng cấu.
:::

::: example ex:pgrp-central-products (Cấp 32)
Chứng minh cho thấy $Q_8 \circ Q_8 \cong D_4 \circ D_4$. Trong cả hai nhóm, $x^2 = 1$ có $16 + 4 = 20$ nghiệm, nên có 19 phần tử cấp 2 và 12 phần tử cấp 4. Trong $D_4 \circ Q_8$, nó có $16 - 4 = 12$ nghiệm, nên có 11 phần tử cấp 2 và 20 phần tử cấp 4.

Dễ tìm ra phép đẳng cấu từ các mặt phẳng. Cho $i, j$ sinh ra nhân tử thứ nhất của $Q_8 \circ Q_8$, và cho $i', j'$ sinh ra nhân tử thứ hai. Khi đó $(ii')^2 = i^2i'^2 = z^2 = 1$. Các phần tử $ii'$ và $j$ sinh ra một nhóm $D_4$, các phần tử $i'$ và $jj'$ sinh ra một nhóm $D_4$ khác, và hai nhóm giao hoán với nhau.
:::

::: example ex:pgrp-pauli (Các ma trận Pauli)
Cho $X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $Y = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Khi đó $X^2 = Y^2 = 1$ và $XY = -YX$, nên $X$ và $Y$ sinh ra một nhóm đẳng cấu với $D_4$ có tâm $\{1, -1\}$. Trong vật lý, ma trận thứ hai được gọi là $Z$, còn tên $Y$ được dùng cho $iXZ$. Hãy lấy $n$ nhân tử tensor, và cho $X_i$ và $Y_i$ tác động trong nhân tử thứ $i$. Các ma trận này, gồm $2n$ ma trận cỡ $2^n$, sinh ra nhóm $2_+^{1+2n}$. Trong tính toán lượng tử, một tích của các ma trận như thế mô tả một lỗi trên $n$ bit lượng tử. Dạng $\beta$ quyết định hai lỗi có giao hoán hay không.
:::

Ví dụ này cho một biểu diễn có bậc $2^n$. Theo @exr:pgrp-extraspecial-characters, mỗi đặc trưng bất khả quy của một nhóm siêu đặc biệt cấp $p^{1+2n}$ có bậc 1 hoặc $p^n$. Các nhóm siêu đặc biệt cũng xuất hiện dưới dạng các tâm hóa tử. Trong nhóm đơn $\mathrm{GL}_3(2)$ cấp 168 có 21 phép đối hợp, tất cả đều liên hợp, nên tâm hóa tử của mỗi phép đối hợp có cấp 8. Nó là một 2-nhóm con Sylow, nên nó liên hợp với nhóm $U_3(\mathbb{F}_2)$ gồm các ma trận tam giác đơn vị, và nhóm này đẳng cấu với $D_4$.

::: check chk:pgrp-extraspecial
1. Chứng minh rằng một nhóm con abel của một nhóm siêu đặc biệt cấp $p^{1+2n}$ có cấp nhiều nhất là $p^{1+n}$.
2. $M_{27} \circ M_{27}$ có đẳng cấu với $M_{27} \circ U_3(\mathbb{F}_3)$ không?
3. Nhóm $2_-^{1+6}$ có bao nhiêu phần tử cấp 2?
:::
