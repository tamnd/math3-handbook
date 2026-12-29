---
title: "Mỗi nón như vậy có phải là một lát cắt của nón nửa xác định không?"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/07-hpbl-lax.md
source_hash: "5f58cba1"
translator: agent
reviewed_by: ""
---

Mọi ví dụ về đa thức hyperbolic ở các mục trước đều là một định thức của các ma trận đối xứng, hoặc một nhân tử của một định thức như vậy. Mục này hỏi điều đó đúng đến đâu.

::: lemma lem:hpbl-determinantal (Định thức của chùm ma trận đối xứng) {lean="none: Mathlib có các trị riêng của ma trận Hermite nhưng không có các đa thức hyperbolic"}
Cho $A_1, \dots, A_n \in \mathbb{S}^d$, cho $M(x) = \sum_j x_j A_j$, và cho $e \in \mathbb{R}^n$ với $M(e) \succ 0$. Khi đó $p(x) = \det M(x)$ hyperbolic theo hướng $e$, bậc $d$, và $\Lambda_+(p, e) = \{ x : M(x) \succeq 0 \}$ [@lewisparriloramana2005, Proposition 2].
:::

::: proof
Đặt $G = M(e)$ và cho $G^{-1/2}$ là nghịch đảo của căn bậc hai xác định dương của nó (@thm:spec-square-root). Khi đó
$$ p(x - t e) = \det\big( M(x) - t G \big) = \det G \cdot \det\big( G^{-1/2} M(x) G^{-1/2} - t I \big) . $$
Ma trận $G^{-1/2} M(x) G^{-1/2}$ đối xứng, nên các trị riêng của nó là thực (@thm:spectral-real), và chúng là các nghiệm. Ngoài ra $p(e) = \det G > 0$, và $p$ thuần nhất bậc $d$ vì các phần tử của $M(x)$ là tuyến tính. Mọi nghiệm đều $\ge 0$ khi và chỉ khi $G^{-1/2} M(x) G^{-1/2} \succeq 0$, tức là khi $v^{\mathsf T} M(x) v \ge 0$ với mọi $v = G^{-1/2} w$, và đó là mọi vectơ.
:::

Một **biểu diễn định thức** của một đa thức $p$ hyperbolic theo hướng $e$ là một đẳng thức $p(x) = \det(\sum_j x_j A_j)$ với $A_j \in \mathbb{S}^d$ và $\sum_j e_j A_j \succ 0$. Một nón có dạng $\{ x : \sum_j x_j A_j \succeq 0 \}$ với $\sum_j e_j A_j \succ 0$ được gọi là *nón phổ diện*; nó là một phổ diện theo nghĩa của @def:cprg-spectrahedron. Theo bổ đề, mọi nón phổ diện đều là một nón hyperbolic. Năm 1958 Lax đặt giả thuyết về một chiều ngược lại trong ba biến. Helton và Vinnikov đã chứng minh giả thuyết đó.

::: theorem thm:hpbl-helton-vinnikov (Helton và Vinnikov; giả thuyết Lax) {lean="none: Mathlib không có các đa thức hyperbolic, và chứng minh dùng các mặt Riemann"}
Một đa thức $p$ trên $\mathbb{R}^3$ hyperbolic bậc $d$ theo hướng $e = (1, 0, 0)$ với $p(e) = 1$ khi và chỉ khi có $B, C \in \mathbb{S}^d$ với
$$ p(x, y, z) = \det(x I + y B + z C) . $$
:::

Chiều từ đẳng thức suy ra tính hyperbolic là @lem:hpbl-determinantal. Chiều còn lại là định lý của Helton và Vinnikov về các đa thức chỉ có không điểm thực theo hai biến [@heltonvinnikov2007, Theorem 2.2]. Lewis, Parrilo và Ramana phát biểu dạng ở trên thành giả thuyết Lax và chứng minh rằng nó tương đương với định lý Helton-Vinnikov [@lewisparriloramana2005, Conjecture 4 and Theorem 8]. Chứng minh dùng lý thuyết mặt Riemann, và cuốn sách này không trình bày nó.

Một đường bậc ba có một ôvan cho thấy hình dạng của định lý. Đặt $p = (x^2 - y^2 - z^2)(x - \frac12 y)$, tích của một dạng Lorentz và một dạng tuyến tính, cả hai đều dương tại $e$. Trong mặt phẳng $x = 1$, tập không điểm của nó là đường tròn $y^2 + z^2 = 1$ và đường thẳng $y = 2$. Ở đây
$$ p = \det \begin{pmatrix} x + y & z & 0 \\ z & x - y & 0 \\ 0 & 0 & x - \frac12 y \end{pmatrix} , \quad B = \operatorname{diag}\big( 1, -1, -\tfrac12 \big) , \quad C = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} . $$

## Các đa thức đối xứng sơ cấp

::: proposition prop:hpbl-elementary-determinant (Một định thức cho $e_{n-1}$) {lean="none: Mathlib có định thức và các đa thức đối xứng sơ cấp, nhưng không có các đa thức hyperbolic"}
Cho $n \ge 2$ và cho $J$ là ma trận cỡ $(n - 1) \times (n - 1)$ có mọi phần tử bằng một. Khi đó
$$ e_{n-1}(x_1, \dots, x_n) = \det\big( \operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J \big) . $$
Vậy $\Lambda_+(e_{n-1}, \mathbf{1}) = \{ x : \operatorname{diag}(x_1, \dots, x_{n-1}) + x_n J \succeq 0 \}$ là một nón phổ diện.
:::

::: proof
Cho $\varepsilon_j$ là cơ sở chính tắc của $\mathbb{R}^{n-1}$. Cột $j$ của ma trận là $x_j \varepsilon_j + x_n \mathbf{1}$. Định thức tuyến tính theo từng cột. Tách mỗi cột thành hai phần của nó. Một số hạng có từ hai cột trở lên bằng $x_n \mathbf{1}$ thì có hai cột bằng nhau và bằng không. Số hạng không có cột nào như vậy là $x_1 \cdots x_{n-1}$. Số hạng có cột $j$ bằng $x_n \mathbf{1}$ có các cột $x_i \varepsilon_i$ với $i \ne j$; khai triển theo các cột này còn lại phần tử $x_n$ ở vị trí $(j, j)$, nên số hạng đó là $x_n \prod_{i \ne j, i < n} x_i$. Tổng của mọi số hạng là $e_{n-1}$: mỗi đơn thức của nó hoặc không chứa $x_n$, hoặc chứa $x_n$ và thiếu một $x_j$ với $j < n$. Tại $x = \mathbf{1}$ ma trận là $I + J \succ 0$, nên @lem:hpbl-determinantal cho nón.
:::

Với $n = 3$, đẳng thức này là $x_1 x_2 + x_1 x_3 + x_2 x_3 = \det \begin{pmatrix} x_1 + x_3 & x_3 \\ x_3 & x_2 + x_3 \end{pmatrix}$. Vậy nón tròn của @fig:hpbl-elementary là một lát cắt của $\mathbb{S}^2_+$. Sanyal chứng minh rằng nón của $e_{n-1}$ là nón phổ diện, và Brändén chứng minh rằng các nón của mọi $e_k$ đều là nón phổ diện [@branden2014, Theorem 1.2]. Với $p = \ell_1 \cdots \ell_d$, trong đó các dạng tuyến tính được chuẩn hóa để $\ell_j(e) = 1$, @eq:hpbl-derivatives cho $D_e^k p = k! \, e_{d-k}(\ell_1, \dots, \ell_d)$. Vậy mọi nón đạo hàm của một nón đa diện đều là nón phổ diện [@branden2014, Corollary 1.3].

## Một đa thức bậc bốn không hyperbolic

Không phải mọi miền lồi được bao bởi một đường cong đại số đều là một nón hyperbolic. Cho $q = x_3^4 - x_1^4 - x_2^4$ trên $\mathbb{R}^3$. Mặt phẳng $x_3 = 1$ cắt tập $\{ q \ge 0, x_3 \ge 0 \}$ theo tập lồi $x_1^4 + x_2^4 \le 1$ của @ex:cprg-tv-screen.

::: example ex:hpbl-quartic (Một miền lồi bậc bốn) {lean="none: Mathlib không có các đa thức hyperbolic"}
Cả $q$ và $-q$ đều không hyperbolic theo bất kỳ hướng nào.
:::

::: proof
Đặt $N(u) = (u_1^4 + u_2^4)^{1/4}$, một chuẩn trên $\mathbb{R}^2$. Tập $\{ q \ne 0 \}$ là hợp của ba tập mở rời nhau: $W_+ = \{ x_3 > N(x_1, x_2) \}$, $W_- = -W_+$ và $W_0 = \{ N(x_1, x_2) > \lvert x_3 \rvert \}$. Mỗi tập đều liên thông: $W_\pm$ lồi, và trong $W_0$ một điểm $(u, x_3)$ được nối với $(u, 0)$ bởi một đoạn thẳng, và $\mathbb{R}^2 \setminus \{ 0 \}$ liên thông đường. Vậy mỗi tập là một thành phần liên thông của $\{ q \ne 0 \}$.

Giả sử $q$ hyperbolic theo một hướng $a$. Khi đó $q(a) > 0$, nên $a \in W_+$ hoặc $a \in W_-$; vì $q(-x) = q(x)$, ta có thể giả sử đó là $W_+$. Theo @thm:hpbl-garding, phần 1, $\Lambda_{++}(q, a) = W_+$, và theo phần 2, $q$ hyperbolic theo hướng $(0, 0, 1) \in W_+$. Nhưng $q((1, 0, 0) - t (0, 0, 1)) = t^4 - 1$ có các nghiệm $\pm i$ (@fig:hpbl-quartic). Giả sử $-q$ hyperbolic theo một hướng $a$. Khi đó $a \in W_0$, và theo phần 1, $\Lambda_{++}(-q, a) = W_0$. Theo phần 3, tập này lồi. Nhưng $(\pm 1, 0, 0) \in W_0$ và $0 \notin W_0$.
:::

::: figure fig:hpbl-quartic {fig=c17-hpbl-quartic width=0.9}
Trái: đường cong $x_1^4 + x_2^4 = 1$, bao một tập lồi, và đường thẳng $x_2 = 0$, chỉ cắt nó tại hai điểm. Một đa thức hyperbolic bậc 4 cho bốn điểm thực trên mỗi đường thẳng đi qua một điểm trong, tính cả bội trong mặt phẳng xạ ảnh. Phải: các nghiệm $\pm 1$, $\pm i$ của $t \mapsto q((1, 0, 0) - t (0, 0, 1)) = t^4 - 1$.
:::

## Giả thuyết Lax tổng quát

Với nhiều hơn ba biến, phép đếm tham số cho thấy một đa thức bậc $d$ không nhất thiết là định thức của một chùm ma trận cỡ $d \times d$. Ma trận lớn hơn và lũy thừa không phải lúc nào cũng giúp được. Một đa thức $f$ trên $\mathbb{R}^n$ là một *đa thức chỉ có không điểm thực* (real zero polynomial) nếu $f(0) \ne 0$ và $t \mapsto f(t x)$ chỉ có nghiệm thực với mỗi $x$. Nếu $p$ hyperbolic theo hướng $e$, thì $p(x + e)$ là một đa thức như vậy.

::: theorem thm:hpbl-branden (Brändén) {lean="none: Mathlib không có các matroid có tính chất nửa mặt phẳng"}
Cho $h_{V_8}$ là đa thức sinh theo cơ sở của khối lập phương Vámos $V_8$, một matroid hạng 4 trên 8 phần tử, và đặt $f(x) = h_{V_8}(x + \mathbf{1}) / h_{V_8}(\mathbf{1})$ với $\mathbf{1} = (1, \dots, 1)$. Khi đó $f$ là một đa thức chỉ có không điểm thực, và không có số nguyên dương $N$ nào sao cho $f^N = \det(I + x_1 A_1 + \dots + x_8 A_8)$ với các ma trận Hermite $A_i$, nói riêng với các ma trận đối xứng thực [@branden2011, Theorem 3.3].
:::

Ở đây $h_{V_8}$ hyperbolic với một nón chứa $\mathbb{R}^8_+$, theo một định lý của Wagner và Wei mà Brändén trích dẫn, và $V_8$ không biểu diễn được trên trường nào. Cuốn sách này không chứng minh khẳng định thứ nhất, còn @exr:hpbl-branden chứng minh khẳng định thứ hai. Mẫu số cho $f(0) = 1$, là giá trị của định thức tại $x = 0$. Brändén bỏ qua mẫu số này trong phát biểu định lý của ông. Định lý không quyết định được *nón* của $h_{V_8}$ có phải là nón phổ diện hay không, vì một nón có thể có nhiều đa thức.

**Giả thuyết Lax tổng quát** phát biểu: với mọi $p$ hyperbolic theo một hướng $e$ trên $\mathbb{R}^n$, có $d$ và $A_1, \dots, A_n \in \mathbb{S}^d$ với $\sum_i e_i A_i \succ 0$ và
$$ \Lambda_+(p, e) = \Big\{ x : \sum_i x_i A_i \succeq 0 \Big\} . $$ {#eq:hpbl-lax}

Giả thuyết đúng với $n = 3$, theo @thm:hpbl-helton-vinnikov, với $p$ bậc 2, và với các đa thức đối xứng sơ cấp [@branden2014, Conjecture 1.1 and Theorem 1.2]. Trong các nguồn của chương này, của các năm 2005 và 2014, giả thuyết còn mở [@lewisparriloramana2005; @branden2014]. @fig:hpbl-lax vẽ sơ đồ các lớp này.

::: figure fig:hpbl-lax {fig=c17-hpbl-lax width=0.9}
Các lớp nón lồi đóng có phần trong khác rỗng. Các nón đa diện nằm trong các nón phổ diện, và các nón phổ diện nằm trong các nón hyperbolic. Các nón đạo hàm của nón đa diện là nón phổ diện (2014). Trong ba biến, mọi nón hyperbolic đều là nón phổ diện (2007, giả thuyết năm 1958). Lũy thừa của đa thức không nhất thiết là định thức (2011). Câu hỏi hai lớp ngoài có bằng nhau hay không chính là giả thuyết Lax tổng quát.
:::

::: check chk:hpbl-lax
(a) Kiểm tra định thức cỡ $2 \times 2$ của $e_2$ ở trên tại $x = (1, 2, 3)$. (b) Tìm $B, C \in \mathbb{S}^2$ với $x^2 - y^2 - z^2 = \det(x I + y B + z C)$. (c) Vì sao $\{ q \ne 0 \}$ không liên thông?
:::
