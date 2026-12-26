---
title: "Vi phân"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/03-tspc-differential.md
source_hash: "3da4c263"
translator: agent
reviewed_by: ""
---


## Một ánh xạ tuyến tính cho mỗi cấu xạ

Cho $\varphi : X \to Y$ là một cấu xạ giữa các đa tạp tựa xạ ảnh với $\varphi(p) = q$. Phép kéo lùi $\varphi^* : \mathcal{O}_{Y,q} \to \mathcal{O}_{X,p}$ biến các hàm triệt tiêu tại $q$ thành các hàm triệt tiêu tại $p$. Vậy nó đưa $\mathfrak{m}_q$ vào $\mathfrak{m}_p$ và $\mathfrak{m}_q^2$ vào $\mathfrak{m}_p^2$, và nó cho một ánh xạ tuyến tính $\mathfrak{m}_q/\mathfrak{m}_q^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$.

::: definition def:tspc-differential (Vi phân) {lean="none: thư viện này chỉ có ma trận các đạo hàm riêng như một ánh xạ tuyến tính, chưa có ánh xạ giữa các không gian tiếp xúc của các đa tạp"}
Ta gọi **vi phân của một cấu xạ** $\varphi : X \to Y$ tại $p$ là ánh xạ tuyến tính $d_p\varphi : T_pX \to T_{\varphi(p)}Y$ đối ngẫu với ánh xạ $\mathfrak{m}_{\varphi(p)}/\mathfrak{m}_{\varphi(p)}^2 \to \mathfrak{m}_p/\mathfrak{m}_p^2$ của $\varphi^*$. Với các phép đạo hàm nó là $D \mapsto D \circ \varphi^*$.
:::

Trong tọa độ ta được ma trận quen thuộc. Cho $X \subseteq \mathbb{A}^m$ và $Y \subseteq \mathbb{A}^n$ là afin, và cho $\varphi = (\varphi_1, \dots, \varphi_n)$ với các đa thức $\varphi_j$. Phép đạo hàm $D_v$ biến kéo lùi $\varphi_j$ của tọa độ $y_j$ thành $d_p\varphi_j(v)$. Vậy
$$ d_p\varphi(v) = \big( d_p\varphi_1(v), \dots, d_p\varphi_n(v) \big) = \left( \frac{\partial \varphi_j}{\partial x_i}(p) \right) v . $$ {#eq:tspc-jacobian}
Định nghĩa cho thấy vectơ này nằm trong $T_{\varphi(p)}Y$, và một cách chọn khác của các đa thức $\varphi_j$ cho cùng một ánh xạ trên $T_pX$. Với $Y = \mathbb{A}^1$ và một đa thức $f$ ta lại được $d_pf$ của @eq:tspc-linear-part.

::: proposition prop:tspc-chain (Quy tắc dây chuyền) {lean="none: the Lean files define the differential of a list of polynomials, but Mathlib has no differential of a morphism of varieties on tangent spaces, which the chain rule needs"}
Cho $\varphi : X \to Y$ và $\psi : Y \to Z$ là các cấu xạ và $p \in X$. Khi đó
$$ d_p(\psi \circ \varphi) = d_{\varphi(p)}\psi \circ d_p\varphi . $$
Vi phân của ánh xạ đồng nhất của $X$ là ánh xạ đồng nhất của $T_pX$. Nếu $\varphi$ là một đẳng cấu thì $d_p\varphi$ là một đẳng cấu. Vi phân của một ánh xạ hằng là $0$.
:::

Chứng minh này ngắn, và đó là @exr:tspc-chain. Với phép nhúng của một tập con đóng, vi phân là phép nhúng $T_pY \subseteq T_pX$ của mục trước.

::: proposition prop:tspc-product (Không gian tiếp xúc của một tích) {lean="none: Mathlib has no product of affine varieties with its ideal, so the tangent space of a product has no statement there"}
Cho $p \in X$ và $q \in Y$. Vi phân của hai phép chiếu cho một đẳng cấu
$$ T_{(p,q)}(X \times Y) \cong T_pX \times T_qY . $$
:::

Với $X \subseteq \mathbb{A}^m$ và $Y \subseteq \mathbb{A}^n$ đẳng cấu này là một đẳng thức giữa các không gian con của $k^{m + n}$. Chứng minh là @exr:tspc-product.

## Các thớ

Cho $F = \varphi^{-1}(q)$ là thớ đi qua $p$. Trên $F$ ánh xạ là hằng. Vi phân của nó làm gì với $T_pF$?

::: proposition prop:tspc-fibre (Không gian tiếp xúc của một thớ) {lean="none: Mathlib has no differential of a morphism of varieties and no ideal of a fibre, so this inclusion has no statement there"}
Cho $\varphi : X \to Y$ là một cấu xạ, $p \in X$ và $F = \varphi^{-1}(\varphi(p))$. Khi đó $T_pF \subseteq \ker d_p\varphi$.
:::

::: proof
Cho $i : F \to X$ là phép nhúng. Ánh xạ $\varphi \circ i$ là hằng. Vậy theo @prop:tspc-chain vi phân $d_p\varphi \circ d_pi$ của nó bằng $0$, và ảnh của phép nhúng $d_pi$ là $T_pF$.
:::

Hai không gian này không nhất thiết bằng nhau. Thớ là một đa tạp, vậy mọi hàm triệt tiêu trên nó đều thuộc iđêan của nó, chứ không chỉ các kéo lùi của những hàm trên $Y$.

::: example ex:tspc-fibre (Các thớ và các hạt nhân)
- Cho $\varphi : \mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^2$. Thớ trên $0$ là điểm $0$, vậy $T_0F = 0$. Ma trận của $d_0\varphi$ là $(2t)$ tại $t = 0$, tức là $0$. Vậy hạt nhân là $k$.
- Cho $\operatorname{char} k = p > 0$. Ánh xạ Frobenius $\mathbb{A}^1 \to \mathbb{A}^1$, $t \mapsto t^p$, là một song ánh. Mọi thớ của nó đều là điểm. Nhưng $d(t^p) = pt^{p - 1} = 0$, vậy vi phân của nó bằng $0$ tại mọi điểm. Đây là một chứng minh khác rằng nó không phải là một đẳng cấu (so sánh với @ex:avar-frobenius).
- Cho $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $(x, y) \mapsto xy$. Thớ trên $0$ là hợp của hai trục. Tại gốc tọa độ không gian tiếp xúc của nó là $k^2$, và $d_0\varphi = 0$. Ở đây hai không gian bằng nhau.
:::

Trong đặc số $0$ trường hợp thứ nhất là đặc biệt: trên một điểm tổng quát $q$ thớ và hạt nhân khớp nhau (@thm:tspc-generic-smooth).

Vi phân cũng cho biết một đường cong được tham số hóa như thế nào. Cho $\operatorname{char} k \ne 2$. Ánh xạ $t \mapsto (t^2 - 1, t^3 - t)$ đi lên đường cong có điểm nút $y^2 = x^2 + x^3$, và cả $t = 1$ lẫn $t = -1$ đều biến thành gốc tọa độ. Vi phân của nó tại $t$ là cột $(2t, 3t^2 - 1)$. Tại $t = 1$ cột này là $(2, 2)$, và tại $t = -1$ nó là $(-2, 2)$. Đó là các hướng của hai cung cắt nhau trong @ex:tspc-orders, và chúng cùng nhau sinh ra $T_0X = k^2$.

::: check chk:tspc-differential
1. Tìm vi phân của $\mathbb{A}^2 \to \mathbb{A}^2$, $(x, y) \mapsto (x, xy)$, tại mọi điểm. So sánh hạt nhân của nó với không gian tiếp xúc của thớ.
2. Cho $\varphi : X \to Y$ là một cấu xạ và $p \in X$ sao cho $d_p\varphi$ không đơn ánh. $\varphi$ có thể là một đẳng cấu lên một tập con đóng của $Y$ không?
3. Ánh xạ $\mathrm{SL}_n(k) \to \mathrm{SL}_n(k)$, $A \mapsto A^2$, có một vi phân tại ma trận đơn vị $E$. Hãy tìm nó.
:::
