---
title: "Gradient liên tục Hölder"
source: content/N11-elliptic-equations/11-quasilinear-equations/06-eql-gradient-holder.md
source_hash: "471cba53"
translator: agent
reviewed_by: ""
---

## Các đạo hàm của một nghiệm

Ta đã có một cận cho $|\nabla u|$, và cần một cận cho $[\nabla u]_\gamma$. Từ đây phương trình có dạng divergence
$$ \operatorname{div} \nabla G(\nabla u) = 0 , \qquad G \in C^\infty(\mathbb{R}^n) , \quad D^2 G(p) \ \text{xác định dương với mỗi } p . $$ {#eq:eql-divergence}
Giả sử $u$ là một nghiệm với $|\nabla u| \le K$. Khi đó $v = \partial_k u$ thỏa mãn
$$ \operatorname{div} \big( A(x) \nabla v \big) = 0 , \qquad A(x) = D^2 G(\nabla u(x)) . $$ {#eq:eql-derivative}
Ta không biết gì về tính liên tục của $A$, vì muốn vậy ta cần tính liên tục của $\nabla u$ kèm theo một cận, và đó chính là điều ta muốn chứng minh. Nhưng ta biết tính eliptic. Các giá trị riêng của $D^2 G(p)$ với $|p| \le K$ nằm giữa hai số dương $a_0$ và $a_1$. Đây là tình huống của Chương 9, và đó là lý do De Giorgi và Nash đi tìm định lý của họ.

::: theorem thm:eql-gradient-holder (Cận Hölder của gradient)
Giả sử $U$ bị chặn và trơn, $G$ như trong @eq:eql-divergence, và $K, L \ge 0$. Có $\gamma \in (0, 1)$ và $C$ chỉ phụ thuộc vào $U$, $G$, $K$ và $L$ với tính chất sau. Giả sử $g \in C^\infty(\bar U)$ với $\lVert g \rVert_{C^2(\bar U)} \le L$, và $u \in C^2(\bar U)$ thỏa mãn
$$ \operatorname{div} \nabla G(\nabla u) = 0 \ \text{ trong } U , \qquad u = g \ \text{ trên } \partial U , \qquad |\nabla u| \le K . $$
Khi đó $\lVert u \rVert_{C^{1,\gamma}(\bar U)} \le C$.
:::

Bên trong $U$, đây là định lý De Giorgi-Nash-Moser cho @eq:eql-derivative. Tại biên, ta làm phẳng $\partial U$. Khi đó các đạo hàm dọc theo biên có giá trị biên đã biết, và một phép phản xạ lẻ đưa ta trở về trường hợp bên trong. Đạo hàm theo hướng vuông góc với biên không có giá trị biên đã biết. Với đạo hàm này, ta dùng phương trình, và ta so sánh các năng lượng thay vì các giá trị.

::: proof
Với $n = 1$, nghiệm là hàm afin trên mỗi khoảng, nên ta xét $n \ge 2$. Trong chứng minh, $C$ là một số chỉ phụ thuộc vào $U$, $G$, $K$ và $L$, và có thể thay đổi từ dòng này sang dòng khác. Số $\gamma$ cũng thay đổi, nhưng chỉ hữu hạn lần.

*Bên trong.* Giả sử $B_R(x_0) \subset U$ và đặt $v = \partial_k u \in C^1(U)$. Với $\varphi \in C_c^\infty(U)$, ta dùng $\partial_k \varphi$ làm hàm thử trong phương trình và tích phân từng phần:
$$ 0 = \int_U \nabla G(\nabla u) \cdot \nabla \partial_k \varphi \, dx = - \int_U D^2 G(\nabla u) \, \nabla v \cdot \nabla \varphi \, dx . $$
Vậy $v$ là một nghiệm yếu của @eq:eql-derivative với $|v| \le K$. Theo @thm:edg-holder, $|v(x) - v(y)| \le C R^{-\gamma} |x - y|^\gamma$ với $x, y \in B_{R/2}(x_0)$.

*Làm phẳng.* Lấy $x_0 \in \partial U$. Sau một phép dời hình và một phép thay đổi tỉ lệ, ánh xạ $\Phi$ của @eq:edq-flatten xác định trên $\bar B_1$ với $\Phi(0) = x_0$. Nó đưa $B_1^+$ vào $U$ và đưa phần phẳng $\{ y \in B_1 : y_n = 0 \}$ vào $\partial U$, và $\det D\Phi$ là hằng số. Đặt
$$ \hat g = g \circ \Phi , \qquad w = (u - g) \circ \Phi , \qquad E(y) = (D\Phi(y))^{-1} . $$
Khi đó $w \in C^2(\bar B_1^+)$, $w = 0$ trên phần phẳng, và $(\nabla u) \circ \Phi = E^{\mathsf T} (\nabla w + \nabla \hat g)$. Trong tích phân $\int \nabla G(\nabla u) \cdot \nabla \varphi \, dx$ ta đổi biến và đặt $\psi = \varphi \circ \Phi$. Ta được
$$ \int_{B_1^+} P(y, \nabla w) \cdot \nabla \psi \, dy = 0 , \qquad P(y, q) = E \, \nabla G \big( E^{\mathsf T} (q + \nabla \hat g(y)) \big) , $$ {#eq:eql-flat}
với $\psi \in C_c^\infty(B_1^+)$. Hàm $P$ trơn. Đặt
$$ A(y) = D_q P(y, \nabla w(y)) = E \, D^2 G \big( (\nabla u) \circ \Phi \big) \, E^{\mathsf T} , \qquad F_k(y) = (\partial_{y_k} P)(y, \nabla w(y)) . $$
Vì $|\nabla u| \le K$, ma trận $A$ đối xứng với các giá trị riêng nằm giữa hai số dương thuộc loại $C$. Ta cũng có $|F_k| \le C$, vì $F_k$ chỉ chứa $\nabla u$ và các đạo hàm của $E$ và của $\hat g$ đến cấp $2$.

*Các đạo hàm dọc theo biên.* Lấy $k < n$ và đặt $v = \partial_k w \in C^1(\bar B_1^+)$. Khi đó $v = 0$ trên phần phẳng. Ta dùng $\partial_k \psi$ làm hàm thử trong @eq:eql-flat và được
$$ \int_{B_1^+} (A \nabla v + F_k) \cdot \nabla \psi \, dy = 0 . $$ {#eq:eql-tangential}
Điều này đúng với $\psi \in C_c^\infty(B_1^+)$, và do đó đúng với $\psi \in H_0^1(B_1^+)$. Đặt $S(y', y_n) = (y', -y_n)$. Với $y_n < 0$ ta đặt
$$ v^*(y) = -v(Sy) , \qquad A^*(y) = S A(Sy) S , \qquad F^*(y) = - S F_k(Sy) , $$
và với $y_n \ge 0$ ta giữ nguyên $v$, $A$ và $F_k$. Hàm $v^*$ liên tục Lipschitz, vì $v = 0$ trên phần phẳng. Với $y_n < 0$ ta có $\nabla v^*(y) = -S (\nabla v)(Sy)$, nên $A^* \nabla v^* + F^* = -S (A \nabla v + F_k)(Sy)$. Với $\varphi \in C_c^\infty(B_1)$, phép đổi biến $y \to Sy$ ở nửa dưới cho
$$ \int_{B_1} (A^* \nabla v^* + F^*) \cdot \nabla \varphi \, dy = \int_{B_1^+} (A \nabla v + F_k) \cdot \nabla (\varphi - \varphi \circ S) \, dy = 0 . $$
Ở đây $\varphi - \varphi \circ S$ bằng $0$ trên phần phẳng và ở gần mặt cầu. Theo @prop:esb-zero-boundary, hàm này thuộc $H_0^1(B_1^+)$, nên ta dùng được @eq:eql-tangential. Vậy $v^*$ là một nghiệm yếu của $-\operatorname{div}(A^* \nabla v^*) = \operatorname{div} F^*$ trong $B_1$. Các hàm $v^*$ và $F^*$ bị chặn bởi $C$. Áp dụng @thm:edg-holder với $q = 2n$, ta được $|v^*(x) - v^*(y)| \le C |x - y|^\gamma$ trong $B_{1/2}$.

*Sự tăng của năng lượng.* Lấy $y_0 \in B_{1/4}^+$ và $0 < r \le \frac18$. Ta áp dụng @lem:edg-caccioppoli trong $B_{2r}(y_0) \subset B_{1/2}$ cho $v^* - v^*(y_0)$ và cho hàm đối của nó, với mức $0$, $\eta = 1$ trên $B_r(y_0)$ và $|\nabla \eta| \le \frac Cr$. Trên $B_{2r}(y_0)$ ta có $|v^* - v^*(y_0)| \le C r^\gamma$. Số hạng thứ nhất ở vế phải không vượt quá $C r^{-2} \, r^{n + 2\gamma}$. Trong số hạng thứ hai, $\delta = \frac12$ và $N_{2r} \le C r^{1/2} \, r^{n/q}$, nên số hạng này không vượt quá $C r^{2n/q} \, r^{n - 2n/q} = C r^n$. Kết hợp lại, ta được
$$ \int_{B_r(y_0) \cap B_1^+} |\nabla \partial_k w|^2 \, dy \le C r^{n - 2 + 2\gamma} \qquad \text{với } k < n . $$ {#eq:eql-energy-growth}

*Đạo hàm theo hướng vuông góc với biên.* Đặt $z = \partial_n w$. Phương trình $\sum_i \partial_i \big( P_i(y, \nabla w) \big) = 0$ đúng tại mỗi điểm của $B_1^+$. Nó có nghĩa là $\sum_{i,j} A_{ij} \, \partial_{ij} w + \sum_i (\partial_{y_i} P_i)(y, \nabla w) = 0$. Số $A_{nn}$ không nhỏ hơn giá trị riêng nhỏ nhất của $A$, nên ta có thể giải theo $\partial_{nn} w$:
$$ |\partial_{nn} w| \le C \Big( 1 + \sum_{k < n} |\nabla \partial_k w| \Big) . $$
Vậy mỗi đạo hàm cấp hai của $w$ có cận @eq:eql-energy-growth, và $\int_{B_r(y_0) \cap B_1^+} |\nabla z|^2 \le C r^{n - 2 + 2\gamma}$. Đặt $z^*(y) = z(Sy)$ với $y_n < 0$ và $z^* = z$ với $y_n \ge 0$. Hàm này liên tục Lipschitz. Với $y_0 \in B_{1/4}^+$, phép phản xạ đưa phần dưới của $B_r(y_0)$ vào phần trên. Vậy năng lượng của $z^*$ trong $B_r(y_0)$ không vượt quá hai lần năng lượng của $z$ trong phần trên. Theo bất đẳng thức Poincaré trong @cor:esm-sobolev-poincare
$$ J(z^*, B_r(y_0)) \le C r^2 \int_{B_r(y_0)} |\nabla z^*|^2 \, dy \le C r^{n + 2\gamma} \qquad \text{với } y_0 \in B_{1/4}^+ , \ r \le \tfrac18 . $$
Bây giờ, theo @thm:esc-campanato với tập mở $B_{1/2}$, $V = B_{1/4}^+$ và $R_0 = \frac18$, ta có $|z(x) - z(y)| \le C |x - y|^\gamma$ với $x, y \in B_{1/4}^+$ và $|x - y| \le \frac1{16}$. Với các khoảng cách lớn hơn, điều này suy ra từ $|z| \le C$.

*Kết luận.* Vậy toàn bộ $\nabla w$ liên tục Hölder trong $B_{1/4}^+$ với một cận thuộc loại $C$. Điều này cũng đúng với $\nabla u = \big( E^{\mathsf T} (\nabla w + \nabla \hat g) \big) \circ \Phi^{-1}$ trong $\Phi(B_{1/4}^+)$. Hữu hạn tập trong các tập $\Phi(B_{1/4})$ phủ $\partial U$. Chúng cũng phủ mọi điểm có khoảng cách đến $\partial U$ không vượt quá $3d$, với một $d > 0$ nào đó. Ta giảm $d$ sao cho với mỗi điểm $x$ như thế, một trong các tập này chứa $\bar U \cap B_d(x)$. Lấy $x, y \in U$. Nếu $|x - y| \ge d$ thì $|\nabla u(x) - \nabla u(y)| \le 2K d^{-\gamma} |x - y|^\gamma$. Nếu $|x - y| < d$ và khoảng cách từ $x$ đến $\partial U$ không vượt quá $3d$, ta dùng ước lượng trong một trong các tập này. Trong trường hợp còn lại, $B_{2d}(x) \subset U$, và ta dùng ước lượng bên trong. Ta lấy $\gamma$ là số nhỏ nhất trong hữu hạn số mũ này. Cuối cùng, $|u| \le \max |g|$ theo @cor:eql-unique.
:::

Hàm $g$ chỉ có mặt qua các cận của các đạo hàm đến cấp hai, và với $tg$, $0 \le t \le 1$, các cận này không lớn hơn. Vậy cùng một $\gamma$ và cùng một $C$ dùng được cho mọi bài toán trong @eq:eql-gradient-bound.

::: example ex:eql-film-constants (Ảnh hưởng của các hằng số đối với một màng)
Với phương trình mặt cực tiểu và $|\nabla u| \le K$, các số này là $a_0 = (1 + K^2)^{-3/2}$ và $a_1 = 1$ (@ex:edg-area). Với $K = 2$, tỉ số $\frac{a_1}{a_0}$ là $11.2$, và với $K = 10$ nó là $1015$. Số mũ $\gamma$ của định lý tiến tới $0$ khi tỉ số tăng. Điều này không gây hại gì. Chỉ cần một $\gamma > 0$ bất kỳ là ta áp dụng được lý thuyết Schauder, và cuối cùng $u$ trơn tới biên.
:::

::: pitfall
Ta dễ nghĩ đến việc dùng đạo hàm $\partial_k u$ tại một biên cong. Nhưng $\partial_k u$ không có giá trị biên đã biết, ngay cả với $g = 0$: ở đó $\nabla u$ là một bội của vectơ pháp tuyến, với một thừa số chưa biết. Sau khi làm phẳng, các đạo hàm *dọc theo* biên bằng $0$. Cái giá phải trả là trường $F_k$, và Chương 9 cho phép có trường này.
:::

::: check chk:eql-gradient-holder
1. Vì sao ta không thể dùng các ước lượng Schauder của Chương 6 cho @eq:eql-derivative?
2. Chứng minh dùng $|\nabla u| \le K$ ở đâu?
3. Vì sao không dùng được một phép phản xạ lẻ của $\partial_n w$?
4. Giả sử $u$ là một nghiệm của @eq:eql-divergence trong toàn bộ $\mathbb{R}^n$ với $|\nabla u| \le K$. Hãy chứng tỏ rằng $u$ là một hàm afin.
:::
