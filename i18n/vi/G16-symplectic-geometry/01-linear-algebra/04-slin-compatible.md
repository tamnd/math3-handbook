---
title: "Các cấu trúc phức phù hợp"
source: content/G16-symplectic-geometry/01-linear-algebra/04-slin-compatible.md
source_hash: "29dc4667"
translator: agent
reviewed_by: ""
---

Dạng chính tắc có bạn đồng hành là $J_0$, và $\omega_0(v, J_0w)$ là tích trong thông thường. Một không gian vectơ symplectic tổng quát có nhiều bạn đồng hành như vậy, và không có cái nào được ưu tiên. Mục này chỉ ra rằng tập tất cả chúng có thể co về một điểm. Chương 9 dùng điều này trong các không gian tiếp xúc của một đa tạp.

## Bị thuần hóa và tương thích

::: definition def:slin-compatible (Các cấu trúc bị thuần hóa và tương thích) {lean="none: Mathlib has no tamed or compatible complex structures"}
Cho $(V, \omega)$ là một không gian vectơ symplectic. Một cấu trúc phức trên $V$ là một ánh xạ tuyến tính $J \colon V \to V$ với $J^2 = -1$. Nó là một **cấu trúc phức bị thuần hóa** (tamed) nếu $\omega(v, Jv) > 0$ với mọi $v \ne 0$. Nó là một **cấu trúc phức tương thích** nếu
$$ g_J(v, w) = \omega(v, Jw) $$ {#eq:slin-metric}
là một tích trong trên $V$.
:::

Một cấu trúc tương thích thì bị thuần hóa. Điều kiện được thêm vào là tính đối xứng của $g_J$. Nếu $g_J$ đối xứng, thì $\omega(v, w) = -\omega(v, J(Jw)) = -\omega(Jw, Jv) = \omega(Jv, Jw)$, nên $J$ là một ánh xạ symplectic. Cũng các đẳng thức này, đọc ngược lại, cho thấy một $J$ bị thuần hóa và là symplectic thì tương thích. Vậy $J$ tương thích khi và chỉ khi nó bị thuần hóa và là symplectic.

::: lemma lem:slin-unitary-basis (Một cơ sở unita) {lean="none: Mathlib has no compatible complex structures"}
Cho $J$ tương thích với $\omega$. Khi đó $V$ có một cơ sở symplectic $e_1, \dots, e_n, f_1, \dots, f_n$ với $f_j = Je_j$. Nói riêng, một cấu trúc $J$ trên $\mathbb{R}^{2n}$ tương thích với $\omega_0$ khi và chỉ khi $J = PJ_0P^{-1}$ với một $P \in \operatorname{Sp}(2n)$ nào đó.
:::

::: proof
Cho $n \ge 1$. Chọn $e_1$ với $g_J(e_1, e_1) = 1$ và đặt $f_1 = Je_1$. Khi đó $\omega(e_1, f_1) = 1$. Mặt phẳng $S$ của $e_1$ và $f_1$ là symplectic, và $J$ biến nó thành chính nó. Vì $J$ là một ánh xạ symplectic, nó cũng biến $S^\omega$ thành chính nó. Không gian $S^\omega$ là symplectic, có số chiều $2n - 2$, và $J$ tương thích với $\omega$ trên đó. Vậy phép quy nạp theo $n$ cho cơ sở cần tìm. Với phát biểu cuối, cho $P$ là ma trận có các cột $e_1, \dots, f_n$. Nó là symplectic, và $PJ_0 = JP$. Ngược lại, với một $P$ như vậy ta có $\omega_0(v, PJ_0P^{-1}w) = \omega_0(P^{-1}v, J_0P^{-1}w)$, và đây là một tích trong.
:::

## Phép biến đổi Cayley

Ta viết $\lVert W \rVert$ cho giá trị lớn nhất của $|Wu|$ với $|u| = 1$.

::: theorem thm:slin-cayley (Phép biến đổi Cayley) {lean="none: planned for the Lean file of this chapter"}
Công thức
$$ W = (J + J_0)^{-1}(J - J_0) $$ {#eq:slin-cayley}
xác định một phép đồng phôi từ tập các cấu trúc $J$ trên $\mathbb{R}^{2n}$ bị $\omega_0$ thuần hóa lên tập các ma trận thực $W$ với $\lVert W \rVert < 1$ và $WJ_0 = -J_0W$. Ánh xạ ngược là $J = J_0(1 + W)(1 - W)^{-1}$. Cấu trúc $J$ tương thích khi và chỉ khi $W$ đối xứng.
:::

::: proof
Cho $J$ bị thuần hóa. Nếu $(J + J_0)v = 0$, thì $\omega_0(v, Jv) = -\omega_0(v, J_0v) = -|v|^2$, và do đó $v = 0$. Vậy $J + J_0$ có nghịch đảo. Đặt $A = -J_0J$, nên $J = J_0A$ và
$$ W = (A + 1)^{-1}(A - 1) , \qquad 1 - W = 2(A + 1)^{-1} , \qquad A = (1 + W)(1 - W)^{-1} . $$ {#eq:slin-cayley-a}
Các ma trận $A$ và $W$ giao hoán, và $W$ xác định $A$ và $J$.

Bây giờ cho $A$ là một ma trận khả nghịch bất kỳ sao cho $A + 1$ khả nghịch, và cho $J = J_0A$ và $W$ như ở trên. Ta có $J^2 = -1$ khi và chỉ khi $J_0AJ_0A = -1$, tức là $J_0^{-1}AJ_0 = A^{-1}$. Công thức của $W$ biến $J_0^{-1}AJ_0$ thành $J_0^{-1}WJ_0$, và nó biến $A^{-1}$ thành $(1 + A)^{-1}(1 - A) = -W$. Nó là đơn ánh, nên $J^2 = -1$ khi và chỉ khi $J_0^{-1}WJ_0 = -W$. Đây là điều kiện $WJ_0 = -J_0W$.

Với $v = (1 - W)u$ ta có $Jv = J_0(1 + W)u$, và do đó
$$ \omega_0(v, Jv) = \langle (1 - W)u, (1 + W)u \rangle = |u|^2 - |Wu|^2 . $$ {#eq:slin-cayley-identity}
Vectơ $v$ chạy khắp $\mathbb{R}^{2n}$ khi $u$ chạy như vậy. Vậy $J$ bị thuần hóa khi và chỉ khi $|Wu| < |u|$ với mọi $u \ne 0$, và điều này có nghĩa là $\lVert W \rVert < 1$.

Ngược lại, cho $\lVert W \rVert < 1$ và $WJ_0 = -J_0W$. Khi đó $1 - W$ và $1 + W$ khả nghịch, và $A = (1 + W)(1 - W)^{-1}$ và $A + 1 = 2(1 - W)^{-1}$ cũng vậy. Theo hai bước ở trên, $J = J_0A$ là một cấu trúc bị thuần hóa, và biến đổi của nó là $W$. Cả hai ánh xạ được cho bởi các công thức hữu tỉ, nên chúng liên tục.

Cuối cùng $\omega_0(v, Jw) = \omega_0(v, J_0Aw) = \langle v, Aw \rangle$. Vậy $g_J$ đối xứng khi và chỉ khi $A$ đối xứng. Theo @eq:slin-cayley-a, điều này đúng khi và chỉ khi $W$ đối xứng.
:::

::: corollary cor:slin-contractible (Các tập cấu trúc co rút được) {lean="none: follows from the theorem in the text"}
Tập các cấu trúc bị thuần hóa trên $(V, \omega)$ và tập các cấu trúc tương thích đều co rút được.
:::

::: proof
Một cơ sở symplectic đưa khẳng định về trường hợp $(\mathbb{R}^{2n}, \omega_0)$. Cả hai tập các ma trận $W$ trong @thm:slin-cayley đều chứa $0$, ứng với $J_0$. Nếu $W$ thuộc một trong hai tập, thì $(1 - t)W$ thuộc cùng tập đó với $0 \le t \le 1$. Ánh xạ $(W, t) \mapsto (1 - t)W$ liên tục và co tập này về điểm $0$.
:::

Một ma trận thực $W$ với $WJ_0 = -J_0W$ có dạng $Wz = C\bar z$ với một ma trận phức $C$ cỡ $n \times n$, và $W$ đối xứng khi và chỉ khi $C$ đối xứng. Vậy các cấu trúc bị thuần hóa lập thành một đa tạp có số chiều $2n^2$, và các cấu trúc tương thích lập thành một đa tạp có số chiều $n(n + 1)$. Với $n = 1$ hai đa tạp này là một, và @fig:slin-cayley cho thấy chúng.

::: example ex:slin-plane-structures (Các cấu trúc của mặt phẳng)
Cho $n = 1$ và $Je_1 = (a, c)$ với $e_1 = (1, 0)$. Khi đó $\omega_0(e_1, Je_1) = c$, và mỗi cấu trúc bị thuần hóa có $c > 0$. Từ $J^2 = -1$ ta được $J = \begin{pmatrix} a & -(1 + a^2)/c \\ c & -a \end{pmatrix}$. Đặt $\sigma = (i - a)/c$, một điểm trong nửa mặt phẳng trên. Hàm $q + \sigma p$ thỏa mãn $f(Jv) = if(v)$, nên nó là tọa độ phức của $J$. Ma trận $W$ là $z \mapsto w\bar z$ với
$$ w = \frac{i - \sigma}{i + \sigma} . $$ {#eq:slin-half-plane}
Công thức này ánh xạ nửa mặt phẳng lên đĩa đơn vị, và $\sigma = i$ ứng với $J_0$ được đưa đến $0$.
:::

::: figure fig:slin-cayley {fig=g16-slin-cayley width=0.95}
Các cấu trúc phức bị thuần hóa của mặt phẳng trong hai hình vẽ. (a) Nửa mặt phẳng trên gồm các số $\sigma$. (b) Đĩa đơn vị gồm các số $w$ trong @eq:slin-half-plane. Các đường cong tô màu của hai hình vẽ tương ứng với nhau, và điểm được đánh dấu là $J_0$.
:::

## Từ một tích trong đến một cấu trúc

Con đường thứ hai bắt đầu từ một tích trong $g$ trên $V$. Trên một đa tạp, một mêtric Riemann cho một $g$ như vậy trong mỗi không gian tiếp xúc.

::: proposition prop:slin-polar-structure (Cấu trúc từ một tích trong) {lean="none: Mathlib has no compatible complex structures"}
Cho $g$ là một tích trong trên $(V, \omega)$, và cho $A$ là ánh xạ tuyến tính với $\omega(v, w) = g(Av, w)$. Khi đó $A$ khả nghịch và phản đối xứng đối với $g$, và
$$ J = A(-A^2)^{-1/2} $$ {#eq:slin-polar-structure}
là một cấu trúc phức tương thích với $\omega$. Nó phụ thuộc trơn vào $g$. Nếu $P \colon V \to V'$ là một đẳng cấu symplectic và $g = P^*g'$, thì các cấu trúc thỏa mãn $J = P^{-1}J'P$. Nếu $g = g_K$ với một cấu trúc tương thích $K$, thì $J = K$.
:::

::: proof
Ta có $g(Av, w) = \omega(v, w) = -\omega(w, v) = -g(v, Aw)$, nên $A$ phản đối xứng. Nó là đơn ánh vì $\omega$ không suy biến. Khi đó $g(-A^2v, v) = g(Av, Av) > 0$ với $v \ne 0$, nên $-A^2$ xác định dương đối với $g$ và có một căn bậc hai dương $R$ theo @thm:spec-square-root. Ánh xạ $A$ đưa mỗi không gian riêng của $-A^2$ vào chính nó, và $R$ là phép nhân với một số trên không gian này. Vậy $A$ và $R$ giao hoán, và $J = AR^{-1}$ thỏa mãn $J^2 = A^2R^{-2} = -1$. Là tích của một ánh xạ phản đối xứng và một ánh xạ đối xứng giao hoán với nhau, $J$ phản đối xứng đối với $g$. Điều này cho $\omega(v, Jw) = g(Av, Jw) = -g(JAv, w) = g(Rv, w)$, vì $JA = A^2R^{-1} = -R$. Vế phải là một tích trong, nên $J$ tương thích.

Với sự phụ thuộc trơn, trước hết ta chỉ ra rằng $H \mapsto H^{1/2}$ trơn trên tập mở các ma trận đối xứng xác định dương. Nó là ánh xạ ngược của song ánh $H \mapsto H^2$ của tập này. Đạo hàm của song ánh này tại $H$ là $X \mapsto HX + XH$. Giả sử $HX + XH = 0$ và $Hx = hx$. Khi đó $H(Xx) = -hXx$, và $-h$ không phải là một trị riêng của $H$, nên $Xx = 0$. Các vectơ riêng của $H$ sinh ra cả không gian, nên $X = 0$. Theo @thm:inverse-function và @rem:inv-ck, căn bậc hai là trơn. Bây giờ chọn một cơ sở của $V$ và cho $G$ là ma trận của $g$. Khi đó $A$ là một hàm trơn của $G$. Ma trận $B = G^{1/2}AG^{-1/2}$ phản đối xứng, và $R = G^{-1/2}(-B^2)^{1/2}G^{1/2}$. Vậy $R$ và $J$ là các hàm trơn của $G$.

Cách dựng này chỉ dùng $\omega$ và $g$, nên một đẳng cấu symplectic mang nó theo. Nếu $g = g_K$, thì $g(Kv, w) = \omega(Kv, Kw) = \omega(v, w)$. Vậy $A = K$ và $-A^2 = 1$, và $J = K$.
:::

::: check chk:slin-compatible
1. Trong $J_0$, $-J_0$ và $\begin{pmatrix} 0 & -4 \\ \frac14 & 0 \end{pmatrix}$, những cấu trúc nào tương thích với $\omega_0$ trên $\mathbb{R}^2$?
2. Tìm $w$ ứng với cấu trúc có $Je_1 = 3e_2$, trong đó $e_2 = (0, 1)$.
3. Với $g = 4dq^2 + dp^2$ trên $\mathbb{R}^2$, tìm $A$ và $J$ trong @eq:slin-polar-structure.
:::
