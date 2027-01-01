---
title: "Đại số nguyên thủy và phép toán phân biệt"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/08-jns-primal.md
source_hash: "aad511c7"
translator: agent
reviewed_by: ""
---

Trong đại số Boole có hai phần tử, mỗi phép toán trên $\{0, 1\}$ là một phép toán hạng thức. Đây là tính đầy đủ hàm. Mục này hỏi những đại số hữu hạn nào có chung tính chất này, và trả lời bằng @thm:jns-baker-pixley.

::: definition def:jns-primal (Đại số nguyên thủy) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Một đại số hữu hạn $A$ là một **đại số nguyên thủy** (tiếng Anh: primal algebra; ở đây “nguyên thủy” không mang nghĩa “primitive” như trong “phần tử nguyên thủy”) khi với mỗi $n \ge 1$, mỗi phép toán $f \colon A^n \to A$ là một phép toán hạng thức của $A$.
:::

Đây là định nghĩa của Burris và Sankappanavar [@burrissankappanavar1981, Chapter IV, Definition 7.2, p. 150]. Mỗi phép toán hạng thức bảo toàn mỗi đại số con của mỗi lũy thừa của $A$, theo @prop:hsp-term-preserved (3) và (4). Một tập con khác rỗng của một lũy thừa của $A$ đóng đối với các phép toán hằng thì chứa mọi bộ hằng. Vậy tính nguyên thủy là một điều kiện mạnh.

::: proposition prop:jns-primal (Các ví dụ và một phép thử) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
1. Đại số Boole có hai phần tử $\mathbf{2}$ là nguyên thủy.
2. Cho $A$ là một đại số hữu hạn có một hạng thức đa số. Khi đó $A$ là nguyên thủy khi và chỉ khi đường chéo $\Delta_A$ và $A^2$ là hai đại số con duy nhất của $A^2$.
3. Với mỗi số nguyên tố $p$, trường $\mathbb{Z}/p$, với các phép toán $+$, $-$, $\cdot$, $0$ và $1$, là nguyên thủy.
:::

::: proof
(1) Đọc phần bù như $\neg$. Khi đó một công thức trên $\{\neg, \wedge, \vee\}$ theo các biến $v_1, \dots, v_n$ là một hạng thức theo $x_1, \dots, x_n$. Hàm Boole của công thức là phép toán hạng thức của hạng thức này trên $\mathbf{2}$. Theo @thm:bool-functional-completeness, mỗi phép toán $\{0, 1\}^n \to \{0, 1\}$ với $n \ge 1$ xuất hiện theo cách này.

(2) Cho $A$ là nguyên thủy, và cho $R$ là một đại số con của $A^2$. Cho $c \in A$. Phép toán hằng $A \to A$ có giá trị $c$ là một phép toán hạng thức, và $R$ khác rỗng, nên $(c, c) \in R$. Do đó $\Delta_A \subseteq R$. Giả sử $R \ne \Delta_A$, và lấy $(a, b) \in R$ với $a \ne b$. Với $(c, d) \in A^2$, có ít nhất một $g \colon A \to A$ với $g(a) = c$ và $g(b) = d$. Nó là một phép toán hạng thức, nên $(c, d) = (g(a), g(b)) \in R$. Do đó $R = A^2$. Ngoài ra $\Delta_A$ và $A^2$ là các đại số con, vì các phép toán tác động theo từng tọa độ.

Ngược lại, cho $\Delta_A$ và $A^2$ là hai đại số con duy nhất của $A^2$, và cho $f \colon A^n \to A$. Khi đó $f$ bảo toàn $A^2$, và nó bảo toàn $\Delta_A$, vì $f((a_1, a_1), \dots, (a_n, a_n)) = (f(a), f(a))$ với $a = (a_1, \dots, a_n)$. Một hạng thức đa số là một hạng thức gần nhất trí có số ngôi $3$. Vậy $f$ là một phép toán hạng thức theo @thm:jns-baker-pixley với $d = 2$.

(3) Cho $A = \mathbb{Z}/p$, và đặt $\chi = 1 - (x - y)^{p-1}$ và $m = \chi x + (1 - \chi) z$. Theo định lý nhỏ Fermat, $\chi^A(a, b) = 1$ nếu $a = b$ và $\chi^A(a, b) = 0$ nếu $a \ne b$. Vậy $m^A(a, b, c) = a$ nếu $a = b$, và $m^A(a, b, c) = c$ nếu $a \ne b$. Điều này cho $m(x, x, y) \approx x$ và $m(x, y, x) \approx x$. Ngoài ra $m(y, x, x) \approx x$: nếu $y = x$ thì giá trị là $y = x$, và nếu không thì giá trị là $x$. Vậy $m$ là một hạng thức đa số cho $A$.

Cho $R$ là một đại số con của $A^2$ với $R \ne \Delta_A$. Nó chứa $1 = (1, 1)$, nên nó chứa $\Delta_A$, tập các tổng $1 + \dots + 1$. Lấy $(a, b) \in R$ với $a \ne b$. Khi đó $(a - b, 0) = (a, b) - (b, b) \in R$, và $(a - b, 0)^{p-1} = (1, 0) \in R$ theo định lý nhỏ Fermat. Vậy $(0, 1) = (1, 1) - (1, 0) \in R$. Với $(c, d) \in A^2$, ta được $(c, d) = (c, c)(1, 0) + (d, d)(0, 1) \in R$. Vậy $R = A^2$, và $A$ là nguyên thủy theo (2).
:::

Một dàn hữu hạn $L$ có ít nhất hai phần tử thì không nguyên thủy. Thứ tự $\{(a, b) : a \le b\}$ là một dàn con của $L^2$. Lấy $u \ne v$ trong $L$; khi đó $u \wedge v < u \vee v$. Vậy thứ tự chứa $(u \wedge v, u \vee v)$, là phần tử không nằm trong $\Delta_L$, và không chứa $(u \vee v, u \wedge v)$. Theo @prop:jns-primal (2), với hạng thức đa số của @prop:jns-majority-cd, $L$ không nguyên thủy. Nói bằng lời, mỗi phép toán hạng thức của một dàn là đơn điệu, còn một phép toán đảo ngược $u \wedge v < u \vee v$ thì không đơn điệu. @exr:jns-lattice-two-clone tìm mọi phép toán hạng thức của dàn $\mathbf{2}$.

Phép toán $m^A$ trong chứng minh của (3) chọn $a$ hoặc $c$ tùy theo $a = b$ hay không. Phép toán đối xứng với nó, đổi vai trò của hai trường hợp, có một tên riêng.

::: definition def:jns-discriminator (Hạng thức phân biệt) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
*Phép toán phân biệt* trên một tập $A$ là phép toán trên $A^3$ biến $(a, b, c)$ thành $a$ nếu $a \ne b$, và thành $c$ nếu $a = b$. Một **hạng thức phân biệt** cho một đại số $A$ là một hạng thức $t \in T(\{x, y, z\})$ sao cho $t^A$ là phép toán phân biệt trên $A$.
:::

Đây là định nghĩa của Burris và Sankappanavar [@burrissankappanavar1981, Chapter IV, Definition 9.1, p. 164]. Với $A = \mathbb{Z}/p$, hạng thức $x + (z - x)(1 - (x - y)^{p-1})$ là một hạng thức phân biệt, theo định lý nhỏ Fermat. Một đại số nguyên thủy có một hạng thức phân biệt, vì phép toán phân biệt là một phép toán trên $A$.

::: example ex:jns-discriminator (Một hạng thức phân biệt cho ta điều gì)
Cho $A$ có một hạng thức phân biệt $t$. Khi đó $t^A(a, b, b) = a$, $t^A(a, b, a) = a$ và $t^A(a, a, b) = b$ với mọi $a, b \in A$, trong cả hai trường hợp $a = b$ và $a \ne b$. Vậy $t$ là một hạng thức Pixley cho $\{A\}$. Theo @lem:hsp-identities-preserved, nó là một hạng thức Pixley cho $\mathsf{V}(A)$, và $\mathsf{V}(A)$ là đa tạp số học theo @thm:jns-pixley.

Giả sử thêm rằng $A$ có ít nhất hai phần tử, và cho $\theta \ne \Delta_A$ là một tương đẳng của $A$. Lấy $(a, b) \in \theta$ với $a \ne b$, và cho $c \in A$. Theo @prop:hsp-term-preserved (2),
$$ c = t^A(a, a, c) \mathrel{\theta} t^A(a, b, c) = a . $$
Vậy mỗi phần tử có quan hệ với $a$, và $\theta = \nabla_A$. Do đó $A$ là đại số đơn. Mỗi đại số con $B$ của $A$ cũng có hạng thức phân biệt $t$, theo @prop:hsp-term-preserved (4). Vậy mỗi đại số con có ít nhất hai phần tử là đại số đơn.
:::

Đoạn thứ hai là phần (b) của một bổ đề của Burris và Sankappanavar [@burrissankappanavar1981, Chapter IV, Lemma 9.2, pp. 164-165]. Họ gọi một đại số hữu hạn có một hạng thức phân biệt là *tựa nguyên thủy* (quasiprimal, khác với “nhóm tựa nguyên thủy”) [@burrissankappanavar1981, Chapter IV, Definition 10.6, p. 173]. Sau đây là định lý Pixley về các đại số này; sách này chỉ phát biểu, không chứng minh.

> Một đại số hữu hạn $A$ là tựa nguyên thủy khi và chỉ khi $\mathsf{V}(A)$ là đa tạp số học và mỗi đại số con $B$ của $A$ có $|B| \ge 2$ là đại số đơn [@burrissankappanavar1981, Chapter IV, Theorem 10.7, p. 173].

Burris và Sankappanavar xem các đại số có một phần tử là đại số đơn [@burrissankappanavar1981, Chapter II, Definition 8.8, p. 59]. Vì thế họ phát biểu định lý với các đại số *đơn di truyền*, tức là các đại số mà mỗi đại số con của nó là đại số đơn [@burrissankappanavar1981, Chapter IV, Definition 10.5, p. 173]. @ex:jns-discriminator chứng minh một chiều. Chứng minh chiều kia của họ dùng trường hợp hạng thức đa số của @thm:jns-baker-pixley. Burris và Sankappanavar cũng rút ra một tiêu chuẩn cho tính nguyên thủy [@burrissankappanavar1981, Chapter IV, Corollary 10.8, p. 174]. Một đại số hữu hạn là nguyên thủy khi và chỉ khi nó tựa nguyên thủy, đại số con duy nhất của nó là chính nó, và tự đẳng cấu duy nhất của nó là ánh xạ đồng nhất. Burris và Sankappanavar ghi công các đại số tựa nguyên thủy cho Pixley [@burrissankappanavar1981, Chapter IV, §10, p. 169]. Tài liệu tham khảo của họ cho mục đó có bài báo năm 1971 của ông [@pixley1971]; sách này đã không mở bài báo đó.

::: check chk:jns-primal

1. Dàn có hai phần tử $\mathbf{2}$, không có phần bù, có nguyên thủy không? Đại số con nào của $\mathbf{2}^2$ cho thấy câu trả lời?
2. Hãy tìm một hạng thức phân biệt cho đại số Boole có hai phần tử.
:::
