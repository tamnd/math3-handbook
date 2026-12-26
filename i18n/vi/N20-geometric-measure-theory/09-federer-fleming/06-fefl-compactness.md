---
title: "Tính đóng và tính compact"
source: content/N20-geometric-measure-theory/09-federer-fleming/06-fefl-compactness.md
source_hash: "bbbd4bb0"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh định lý chính của chương trong ba bước. Định lý đóng nói rằng các giới hạn vẫn là dòng nguyên. Chứng minh của nó chỉ dùng các lát cắt của @sec:fefl-slices-bv, tính compact trong $BV$, và @thm:fefl-rectifiable-slices. Định lý biên dùng cùng các công cụ đó. Định lý biến dạng chỉ tham gia ở bước cuối, khi @cor:fefl-weak-flat biến hội tụ yếu thành hội tụ phẳng.

## Các điểm không thể tan ra

::: lemma lem:fefl-point-sums (Giới hạn của các tổng điểm) {lean="none: Mathlib has no currents"}
Cho $S_j$ là các tổng hữu hạn các điểm của một hình cầu đóng $B$ với số bội nguyên và $\mathbf{M}(S_j) \le C$. Cho $S$ là một độ đo có dấu hữu hạn với $S_j(\varphi) \to S(\varphi)$ với mỗi $\varphi \in C_c(\mathbb{R}^n)$. Khi đó $S$ là một tổng hữu hạn các điểm của $B$ với số bội nguyên, và $\mathbf{M}(S) \le C$.
:::

::: proof
Gọi $q$ là số nguyên lớn nhất với $q \le C$. Lặp lại một điểm có số bội $z$ đúng $|z|$ lần, rồi thêm các số không cho đủ. Do đó $S_j = \sum_{i=1}^q \varepsilon_{ij} [\![x_{ij}]\!]$ với $\varepsilon_{ij} \in \{-1, 0, 1\}$ và $x_{ij} \in B$. Với một dãy con, mọi $\varepsilon_{ij} = \varepsilon_i$ không đổi theo $j$ và $x_{ij} \to x_i$. Khi đó $S_j(\varphi) \to \sum_i \varepsilon_i \varphi(x_i)$, nên $S = \sum_i \varepsilon_i [\![x_i]\!]$.
:::

Các điểm có thể gặp nhau ở giới hạn. Khi đó các số bội của chúng cộng lại, hoặc triệt tiêu nhau. Điều tương tự xảy ra với số chiều cao hơn. Hai đường tròn đơn vị song song cách nhau một khoảng $\frac1j$ tiến tới một đường tròn với số bội $2$, hoặc tới $0$ nếu chúng chạy ngược hướng nhau. Trong trường hợp thứ hai, khối lượng $4\pi$ bị mất.

## Định lý đóng

::: theorem thm:fefl-closure (Định lý đóng) {lean="none: Mathlib has no currents"}
Cho $0 \le m \le n$, cho $B$ là một hình cầu đóng, và cho $T_j$ là các dòng nguyên có số chiều $m$ với $\operatorname{supp} T_j \subset B$ và $\sup_j ( \mathbf{M}(T_j) + \mathbf{M}(\partial T_j) ) < \infty$. Nếu $T_j \to T$ theo nghĩa yếu thì $T$ là một dòng nguyên.
:::

Đây là **định lý đóng** cho các dòng nguyên. Các khối lượng và các khối lượng của biên đều phải bị chặn, như @exr:fefl-dust cho thấy.

::: proof
Với $m = 0$, đây là @lem:fefl-point-sums. Cho $m \ge 1$ và gọi $K$ là cận trên đúng. Giá của $T$ nằm trong $B$, và $\partial T_j \to \partial T$ theo nghĩa yếu. Theo @eq:curr-lsc, $\mathbf{M}(T) \le K$ và $\mathbf{M}(\partial T) \le K$. Vậy $T$ là chuẩn tắc.

*Các lát cắt hội tụ.* Cố định một phép chiếu $\pi$ lên $m$ tọa độ. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, gọi $u^j_\varphi$ và $u_\varphi$ là các hàm của @eq:fefl-slice-function ứng với $T_j$ và $T$. Theo phần 2 của @thm:fefl-slices-bv, ta có
$$ \int_{\mathbb{R}^m} |u^j_\varphi| \, dy + |Du^j_\varphi|(\mathbb{R}^m) \le 2K \, \big( \sup |\varphi| + \sup |d\varphi| \big) , $$ {#eq:fefl-closure-bv}
và mọi $u^j_\varphi$ bằng $0$ ở ngoài tập compact $\pi(B)$. Theo @thm:fper-compactness, mỗi dãy con có một dãy con nữa hội tụ trong $L^1(\mathbb{R}^m)$ tới một hàm $u$. Với $\psi \in C_c^\infty(\mathbb{R}^m)$, ta có
$$ \int \psi \, u \, dy = \lim_j T_j\big( (\psi \circ \pi) \, \varphi \, dx^I \big) = T\big( (\psi \circ \pi) \, \varphi \, dx^I \big) = \int \psi \, u_\varphi \, dy . $$
Vậy $u = u_\varphi$, và cả dãy $u^j_\varphi$ hội tụ tới $u_\varphi$ trong $L^1(\mathbb{R}^m)$. Gọi $\mathcal{C}$ là tập hàm đếm được trù mật trong chứng minh của @thm:fefl-slices-bv. Một dãy con đường chéo, mà ta vẫn gọi là $T_j$, thỏa mãn $u^j_\varphi(y) \to u_\varphi(y)$ với hầu hết mọi $y$ và mọi $\varphi \in \mathcal{C}$.

*Các lát cắt giới hạn có số bội nguyên.* Theo bổ đề Fatou (@thm:mct-fatou), ta có
$$ \int_{\mathbb{R}^m} \liminf_j \mathbf{M}(T_{j,y}) \, dy \le \liminf_j \int_{\mathbb{R}^m} \mathbf{M}(T_{j,y}) \, dy \le K . $$
Vì vậy với hầu hết mọi $y$, giới hạn dưới là hữu hạn. Cố định một $y$ như vậy, ở ngoài các tập có độ đo không của các phát biểu trước. Có một số $C$ và một dãy con $j_1 < j_2 < \dots$, phụ thuộc vào $y$, với $\mathbf{M}(T_{j_i, y}) \le C$. Theo @prop:fefl-slices-whole, các lát cắt này là tổng hữu hạn các điểm của $B$ với số bội nguyên. Ta có $T_{j_i, y}(\varphi) \to T_y(\varphi)$ với $\varphi \in \mathcal{C}$. Vì các khối lượng bị chặn và $\mathcal{C}$ trù mật, điều này đúng với $\varphi \in C_c(\mathbb{R}^n)$. Theo @lem:fefl-point-sums, $T_y$ là một tổng hữu hạn các điểm với số bội nguyên. Điều này đúng với mỗi $\pi$, nên $T$ là khả trường theo @thm:fefl-rectifiable-slices.

*Biên.* Với $m = 1$, các $\partial T_j$ là tổng các điểm có khối lượng không quá $K$, và @lem:fefl-point-sums cho thấy $\partial T$ là khả trường. Với $m \ge 2$, các dòng $\partial T_j$ là dòng nguyên có số chiều $m - 1 \ge 1$, vì $\partial \partial T_j = 0$. Theo phần đã chứng minh, giới hạn $\partial T$ của chúng là khả trường.
:::

Bổ đề Fatou giấu một cái bẫy nhỏ. Dãy con có khối lượng bị chặn khác nhau với các $y$ khác nhau, và có thể không có dãy con chung nào. Điều này không gây hại, vì sự hội tụ $u^j_\varphi(y) \to u_\varphi(y)$ đã đúng cho cả dãy con đường chéo. Giới hạn $T_y$ không phụ thuộc vào cách chọn.

## Định lý biên

Trong @def:curr-integral, biên phải là khả trường. Thật ra chỉ cần biên có khối lượng hữu hạn.

::: theorem thm:fefl-boundary-rectifiability (Tính khả trường của biên) {lean="none: Mathlib has no currents"}
Cho $T$ là một dòng khả trường có số chiều $m \ge 1$ trên $\mathbb{R}^n$ với $\mathbf{M}(\partial T) < \infty$. Khi đó $\partial T$ là khả trường. Vậy các dòng nguyên chính là các dòng vừa khả trường vừa chuẩn tắc.
:::

::: proof
*Số chiều $1$.* Lúc này $\mu = \partial T$ là một độ đo có dấu hữu hạn. Cho $x \in \mathbb{R}^n$, $f(z) = |z - x|$, và $r > 0$. Áp dụng định nghĩa của lát cắt cho hàm $1$, ta được
$$ \langle T, f, r \rangle(1) = \partial( T \llcorner \{f \le r\} )(1) - \mu( \overline{B}(x, r) ) = - \mu( \overline{B}(x, r) ) . $$
Theo @prop:curr-integral-slices, đây là một số nguyên với hầu hết mọi $r$. Hàm $r \mapsto \mu(\overline{B}(x, r))$ liên tục phải với $r \ge 0$. Do đó $\mu(\overline{B}(x, r))$ là số nguyên với mỗi $r \ge 0$, và với $r = 0$ ta thấy $\mu(\{x\})$ là số nguyên.

Theo @prop:hcov-polar và @cor:hcov-lebesgue-points, với $|\mu|$-hầu hết mọi $x$, ta có
$$ \lim_{r \to 0} \Big| \frac{\mu( \overline{B}(x, r) )}{|\mu|( \overline{B}(x, r) )} \Big| = 1 . $$ {#eq:fefl-polar-limit}
Cho $x$ là một điểm như vậy, và giả sử $\mu(\{x\}) = 0$. Khi đó $\mu(\overline{B}(x, r)) \to 0$ khi $r \to 0$. Một số nguyên có giá trị tuyệt đối nhỏ hơn $1$ thì bằng $0$, nên $\mu(\overline{B}(x, r)) = 0$ với $r$ nhỏ. Điều này mâu thuẫn với @eq:fefl-polar-limit. Vậy $|\mu|$-hầu hết mọi điểm có $|\mu(\{x\})| \ge 1$. Có không quá $|\mu|(\mathbb{R}^n)$ điểm như vậy, và $\mu$ là một tổng hữu hạn các điểm với số bội nguyên.

*Số chiều $m \ge 2$.* Dòng $\partial T$ là chuẩn tắc, có số chiều $m - 1 \ge 1$. Gọi $\pi$ là phép chiếu lên các tọa độ của một đa chỉ số $J$ có $m - 1$ thành phần. Theo @lem:fefl-iterated, với hầu hết mọi $y_1$, rồi với hầu hết mọi $y_2$, và cứ thế, có một dòng $S_y$ vừa chuẩn tắc vừa khả trường có số chiều $1$ với $\partial S_y = \pm (\partial T)_y$. Theo trường hợp thứ nhất, $(\partial T)_y$ là một tổng hữu hạn các điểm với số bội nguyên. Cho $B$ là một hình cầu đóng chứa $\operatorname{supp} T$. Theo @lem:fefl-point-sums, các tổng thuộc loại này trên $B$ với khối lượng không quá $N$ tạo thành một tập đóng yếu. Vì vậy tập các $y$ mà $(\partial T)_y$ là một tổng như vậy với một $N$ nào đó là tập Borel sai khác một tập có độ đo không. Theo định lý Fubini, nó chứa hầu hết mọi $y$. Điều này đúng với mỗi $J$, và @thm:fefl-rectifiable-slices cho thấy $\partial T$ là khả trường.
:::

Chẳng hạn, một tập bị chặn $E \subset \mathbb{R}^n$ có chu vi hữu hạn cho dòng khả trường $[\![E]\!]$ với $\mathbf{M}(\partial [\![E]\!]) = P(E) < \infty$. Vì vậy biên của nó là khả trường. De Giorgi là người đầu tiên chứng minh điều này, cho các tập có chu vi hữu hạn.

## Định lý compact

::: theorem thm:fefl-compactness (Định lý compact của Federer và Fleming) {lean="none: Mathlib has no currents"}
Cho $0 \le m \le n$, cho $B \subset \mathbb{R}^n$ là một hình cầu đóng và $K > 0$. Mỗi dãy $T_j \in \mathcal{I}_m(B, K)$ có một dãy con và một dòng nguyên $T \in \mathcal{I}_m(B, K)$ với
$$ \mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0 , \qquad \mathbf{M}(T) \le \liminf_j \mathbf{M}(T_j) , \qquad \mathbf{M}(\partial T) \le \liminf_j \mathbf{M}(\partial T_j) $$ {#eq:fefl-compactness}
dọc theo dãy con đó.
:::

Đây là **định lý compact Federer-Fleming** [@federerfleming1960]. Chứng minh đầu tiên dùng một định lý khó về cấu trúc của các tập có độ đo hữu hạn. White [@white1989] tìm ra một chứng minh ngắn không cần định lý đó. Các lát cắt có biến phân bị chặn là công cụ chính của Ambrosio và Kirchheim [@ambrosiokirchheim2000a].

::: proof
Theo @prop:curr-finite-mass, các $T_j$ là các độ đo vectơ trên $\mathbb{R}^n$ có biến phân toàn phần không quá $K$. Theo @thm:hcov-weak-compactness, một dãy con hội tụ yếu tới một dòng $T$, và $\operatorname{supp} T \subset B$. Hai cận cho các khối lượng là @eq:curr-lsc cho $T_j$ và $\partial T_j$. Trước hết hãy lấy một dãy con mà dọc theo nó $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$ hội tụ, nên $\mathbf{M}(T) + \mathbf{M}(\partial T) \le K$. Theo @thm:fefl-closure, $T$ là dòng nguyên. Bây giờ @cor:fefl-weak-flat cho sự hội tụ phẳng.
:::

Vậy $\mathcal{I}_m(B, K)$ với khoảng cách $\mathbf{F}_{\mathbb{Z}}(T - T')$ là một không gian mêtric compact. Mỗi giả thiết đều cần thiết. Không có các số nguyên thì các đoạn thẳng của @ex:fefl-segments tan ra. Không có cận cho các biên thì các mảnh ngắn cũng có thể tan ra (@exr:fefl-dust). Không có hình cầu thì một đường tròn có thể đi ra vô cực. Khi đó nó hội tụ yếu tới $0$, nhưng không hội tụ theo chuẩn phẳng.

::: check chk:fefl-compactness
1. Cho $S_j = [\![\frac1j]\!] - [\![-\frac1j]\!] + [\![2]\!]$ trên đường thẳng. Giới hạn là gì, và bao nhiêu khối lượng bị mất?
2. Định lý nào của mục này cho một chứng minh mới rằng biên của một tập bị chặn có chu vi hữu hạn sống trên một tập khả trường?
3. Cho $T$ là khả trường có số chiều $1$, và cho $\mu = \partial T$ có khối lượng hữu hạn. Vì sao $\mu$ không thể là $\frac12 [\![p]\!] - \frac12 [\![q]\!]$ với $p \ne q$?
:::
