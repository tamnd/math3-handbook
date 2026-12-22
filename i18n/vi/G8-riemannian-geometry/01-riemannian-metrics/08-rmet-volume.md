---
title: "Thể tích"
source: content/G8-riemannian-geometry/01-riemannian-metrics/08-rmet-volume.md
source_hash: "3449f193"
translator: agent
reviewed_by: ""
---

Trên một đa tạp có định hướng, mêtric cho dạng thể tích $dV_g$, với giá trị $1$ trên các cơ sở trực chuẩn dương (@def:stk-riemannian-volume). Mặt phẳng xạ ảnh không có định hướng, nên nó không có dạng thể tích. Nhưng nó có diện tích, và diện tích không cần dấu.

Tại mỗi điểm $p$, đặt
$$ |dV_g|(v_1, \dots, v_n) = \sqrt{\det \big( \langle v_i, v_j \rangle \big)} \qquad \text{với } v_1, \dots, v_n \in T_pM . $$ {#eq:rmet-density}
Đây là thể tích của hình hộp mà các vectơ này sinh ra (@thm:wedge-gram-volume). Nó bằng $1$ trên mỗi cơ sở trực chuẩn, và một ánh xạ tuyến tính $A$ của $T_pM$ nhân nó với $|\det A|$, trong khi với một $n$-dạng, thừa số là $\det A$. Hàm $|dV_g|$ là **mật độ Riemann** của $g$. Trên một đa tạp có định hướng, nó là giá trị tuyệt đối của $dV_g$, và ta viết $dV_g$ cho nó trong mọi trường hợp. Trong một bản đồ, $|dV_g|(\partial_1, \dots, \partial_n) = \sqrt{\det(g_{ij})}$.

::: proposition prop:rmet-density (Tích phân theo mật độ)
Cho $(M, g)$ là một đa tạp Riemann, liên thông hay không, có hay không có định hướng. Có đúng một ánh xạ tuyến tính $f \mapsto \int_M f \, dV_g$ trên các hàm liên tục có giá compact sao cho, với mỗi bản đồ $x \colon U \to \mathbb{R}^n$ và mỗi $f$ có giá trong $U$,
$$ \int_M f \, dV_g = \int_{x(U)} \big( f \sqrt{\det(g_{ij})} \big) \circ x^{-1} \, dx^1 \cdots dx^n . $$ {#eq:rmet-density-chart}
Tích phân này luôn $\ge 0$ khi $f \ge 0$. Nếu $F \colon N \to M$ là một phép đẳng cự, thì $\int_N (f \circ F) \, dV = \int_M f \, dV$. Nếu $M$ có định hướng và $f$ trơn, thì nó là tích phân của dạng $f \, dV_g$.
:::

::: proof
*Hai bản đồ cho cùng kết quả.* Cho giá của $f$ nằm trong các miền của các bản đồ $x$ và $y$, và đặt $J = \big( \frac{\partial x^i}{\partial y^j} \big)$. Theo @eq:rmet-change, $\sqrt{\det(\tilde{g}_{ij})} = |\det J| \sqrt{\det(g_{ij})}$. Phép đổi biến trong $\mathbb{R}^n$ có cùng thừa số $|\det J|$ (@thm:change-of-variables). Vậy vế phải của @eq:rmet-density-chart như nhau trong cả hai bản đồ.

*Sự tồn tại.* Cho $f$ có giá compact $K$. Lấy các bản đồ $x_\alpha$ trên các tập mở $U_\alpha$ phủ $M$, và một phân hoạch đơn vị $(\rho_\alpha)$ với $\operatorname{supp} \rho_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Chỉ có hữu hạn hàm $\rho_\alpha$ không đồng nhất bằng $0$ trên $K$. Ta định nghĩa
$$ \int_M f \, dV_g = \sum_\alpha I_\alpha(\rho_\alpha f) , $$ {#eq:rmet-density-sum}
trong đó $I_\alpha$ là vế phải của @eq:rmet-density-chart cho bản đồ $x_\alpha$. Biểu thức này tuyến tính theo $f$, và nó $\ge 0$ khi $f \ge 0$. Nếu giá của $f$ nằm trong miền của một bản đồ $x$ với tích phân $I$, thì $I_\alpha(\rho_\alpha f) = I(\rho_\alpha f)$ theo bước đầu tiên. Tổng là $I(\sum_\alpha \rho_\alpha f) = I(f)$, chính là @eq:rmet-density-chart.

*Tính duy nhất.* Một ánh xạ tuyến tính thỏa mãn @eq:rmet-density-chart có giá trị $I_\alpha(\rho_\alpha f)$ trên $\rho_\alpha f$, nên giá trị của nó trên $f = \sum_\alpha \rho_\alpha f$ là @eq:rmet-density-sum. Vậy tổng này không phụ thuộc vào các bản đồ và phân hoạch.

*Hai mệnh đề cuối.* Nếu $F$ là một phép đẳng cự và $x$ là một bản đồ của $M$, thì $x \circ F$ là một bản đồ của $N$ với cùng các thành phần của mêtric. Vậy $f \mapsto \int_N (f \circ F) \, dV$ thỏa mãn @eq:rmet-density-chart, và ta áp dụng tính duy nhất. Nếu $M$ có định hướng, thì tích phân của dạng $f \, dV_g$ thỏa mãn @eq:rmet-density-chart theo @eq:stk-volume-chart. Trong một bản đồ âm, cả dạng và tích phân đều đổi dấu.
:::

Thể tích của một đa tạp compact $M$ là $\mathrm{vol}(M) = \int_M 1 \, dV_g$. Với một tập mở hoặc một đa tạp không compact, $\mathrm{vol}$ là cận trên đúng của các tích phân của các hàm liên tục $0 \le f \le 1$ có giá compact, và nó có thể là $\infty$. Một tập có độ đo không trong mỗi bản đồ, chẳng hạn một đường tròn trong $S^2$, không ảnh hưởng đến kết quả (so sánh @lem:stk-null-sets).

Cho $\pi \colon \tilde{M} \to M$ là một phép đẳng cự địa phương và là một ánh xạ phủ có $k$ lá. Khi đó $\mathrm{vol}(\tilde{M}) = k \, \mathrm{vol}(M)$, nhờ một phân hoạch đơn vị có các giá nằm trong các bản đồ được phủ đều. Vậy $\mathrm{vol}(\mathbb{R}P^2) = \frac12 \cdot 4\pi = 2\pi$. Bằng tích phân trên một ô, $\mathrm{vol}(\mathbb{R}^n/\Lambda) = |\det(v_1, \dots, v_n)|$.

## Tích cong và phép ngập

Trong một bản đồ tích của một tích cong $B \times_f F$ với $\dim F = m$, ma trận của $g$ có các khối $g_B$ và $f^2 g_F$. Vậy định thức của nó là $f^{2m} \det g_B \det g_F$, và
$$ dV_g = f^m \, dV_{g_B} \, dV_{g_F} , \qquad \mathrm{vol}(B \times_f F) = \mathrm{vol}(F) \int_B f^m \, dV_{g_B} $$ {#eq:rmet-warped-volume}
khi $F$ compact. Nếu $B$ không compact, thì tích phân lại là một cận trên đúng. Với một mêtric tròn xoay, hình cầu bán kính $R$ quanh tâm có thể tích $\mathrm{vol}(S^{n-1}) \int_0^R f(r)^{n-1} \, dr$.

::: proposition prop:rmet-submersion-volume (Thể tích và phép ngập)
Cho $\pi \colon M \to N$ là một phép ngập Riemann giữa các đa tạp compact, trong đó mọi thớ có thể tích $c$. Khi đó $\mathrm{vol}(M) = c \cdot \mathrm{vol}(N)$.
:::

::: proof
Gần $p \in M$, lấy một bản đồ $(x, y)$ của $M$ trong đó $\pi$ là $(x, y) \mapsto x$ (@cor:sie-local-forms). Gọi $X_i$ là nâng ngang của trường tọa độ $\partial_{x^i}$ của $N$. Trong $M$, trường $\partial_{x^i} - X_i$ thẳng đứng, nên nó là một tổ hợp của các $\partial_{y^k}$. Vậy phép đổi từ cơ sở $(\partial_{x^i}, \partial_{y^k})$ sang $(X_i, \partial_{y^k})$ có định thức $1$. Các $X_i$ trực giao với các $\partial_{y^k}$, nên $\det(g) = (\det(h) \circ \pi) \cdot \det(g_{\text{thớ}})$.

Theo định lý Fubini, với một hàm liên tục $f$ có giá trong bản đồ này,
$$ \int_M f \, dV_g = \int_N \Big( \int_{\pi^{-1}(q)} f \, dV \Big) dV_h(q) . $$ {#eq:rmet-coarea}
Nhờ một phân hoạch đơn vị, điều này đúng với mỗi hàm liên tục $f$ trên $M$. Với $f = 1$, tích phân bên trong là $c$.
:::

::: example ex:rmet-cpn-volume (Thể tích của không gian xạ ảnh phức)
Các thớ của $S^{2n+1} \to \mathbb{C}P^n$ là các đường tròn lớn có độ dài $2\pi$. Hình cầu đơn vị trong $\mathbb{R}^{2n+2}$ có thể tích $\frac{\pi^{n+1}}{(n+1)!}$ (@thm:volume-ball), và biên của nó có thể tích bằng $2n + 2$ lần số này, theo tọa độ cực. Vậy
$$ \mathrm{vol}(S^{2n+1}) = \frac{2\pi^{n+1}}{n!} , \qquad \mathrm{vol}(\mathbb{C}P^n) = \frac{\mathrm{vol}(S^{2n+1})}{2\pi} = \frac{\pi^n}{n!} . $$
Với $n = 1$, giá trị này là $\pi$, diện tích của mặt cầu bán kính $\frac12$. Với $n = 2$ ta có $\mathrm{vol}(S^5) = \pi^3 = 31.0063$ và $\mathrm{vol}(\mathbb{C}P^2) = \frac{\pi^2}{2} = 4.93480$. Một tổng trên $200000$ điểm ngẫu nhiên, với mật độ của @eq:rmet-fs-chart, cho $3.1460$ với $\mathbb{C}P^1$ và $4.9375$ với $\mathbb{C}P^2$.
:::

::: check chk:rmet-volume
1. Tính thể tích của $\mathbb{R}P^3$.
2. Tìm diện tích của đĩa bán kính $R$ trong $\mathbb{H}^2$.
3. Phần $y \ge 1$, $0 \le x \le 1$ của nửa mặt phẳng có thể tích bằng bao nhiêu?
:::
