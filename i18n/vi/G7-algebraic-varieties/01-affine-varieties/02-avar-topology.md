---
title: "Các tập đóng"
source: content/G7-algebraic-varieties/01-affine-varieties/02-avar-topology.md
source_hash: "045af898"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}^2$ và $\mathbb{C}^2$ có khoảng cách. Trên bao đóng đại số của $\mathbb{F}_p$ không có khoảng cách nào có ích, nhưng vẫn có các đường cong và phương trình của chúng. Một tôpô chỉ dùng các phương trình và không dùng gì khác thì có nghĩa trên mọi trường.

## Không gian afin và tôpô của nó

::: definition def:avar-affine-space (Không gian afin)
Với $n \geq 0$, **không gian afin $n$ chiều** trên $k$ là tập $\mathbb{A}^n = k^n$ các điểm $a = (a_1, \dots, a_n)$ với $a_i \in k$. Các đa thức $f \in k[x_1, \dots, x_n]$ là các hàm của nó, với giá trị $f(a)$ tại điểm $a$. Ta gọi $\mathbb{A}^1$ là đường thẳng afin và $\mathbb{A}^2$ là mặt phẳng afin.
:::

::: lean def:avar-affine-space
:::

Hãy nhớ lại từ A4, @def:noeth-variety, tập không điểm $V(S)$ của một tập $S$ các đa thức và iđêan $I(X)$ của một tập $X$ các điểm. Một đa tạp afin là một tập $V(S)$, và nó có thể rỗng hoặc có nhiều mảnh. Trong chương này “đa tạp” nghĩa là “đa tạp afin”.

::: definition def:avar-topology (Tôpô Zariski của một đa tạp)
Tôpô Zariski của $\mathbb{A}^n$ là tôpô trong đó các tập đóng là các đa tạp afin trong $\mathbb{A}^n$. Một đa tạp $X \subseteq \mathbb{A}^n$ mang tôpô của một không gian con, và đó là **tôpô Zariski của đa tạp**. Một tập con đóng của $X$ được gọi là một đa tạp con đóng của $X$, hay một đa tạp con.
:::

::: lean def:avar-topology
:::

Đây là một tôpô. Các tập $\emptyset = V(1)$ và $\mathbb{A}^n = V(0)$ là đóng. Hợp của hai tập đóng là đóng, vì $V(J) \cup V(J') = V(JJ')$ (A4, @prop:noeth-variety-operations). Giao của một họ bất kỳ là đóng: một điểm nằm trong mọi $V(J_i)$ khi và chỉ khi nó là không điểm của mọi đa thức trong tất cả các $J_i$. Vì chính $X$ là đóng, các tập con đóng của nó là các đa tạp nằm trong $X$.

Bao đóng của một tập $E \subseteq \mathbb{A}^n$ có thể viết ra được. Nó là
$$ \overline{E} = V(I(E)) . $$ {#eq:avar-closure}
Thật vậy, $V(I(E))$ là đóng và chứa $E$. Nếu một tập đóng $V(J)$ chứa $E$ thì mọi $f \in J$ triệt tiêu trên $E$, nên $J \subseteq I(E)$ và $V(I(E)) \subseteq V(J)$.

::: example ex:avar-line-closed (Đường thẳng afin)
Cho $V(J) \subseteq \mathbb{A}^1$. Iđêan $J$ của $k[x]$ được sinh bởi một đa thức $f$. Nếu $f = 0$ thì $V(J) = \mathbb{A}^1$. Nếu không, $V(J)$ là tập các nghiệm của $f$, một tập hữu hạn. Mọi tập hữu hạn $\{a_1, \dots, a_r\}$ đều xuất hiện, với $f = (x - a_1) \cdots (x - a_r)$. Vậy các tập đóng của đường thẳng là các tập hữu hạn và cả đường thẳng, và tôpô Zariski trên $\mathbb{A}^1$ là tôpô đối hữu hạn.
:::

Trong mặt phẳng, ngoài các tập hữu hạn còn có các đường cong, và không còn gì khác (@fig:avar-closed-sets).

::: proposition prop:avar-plane-closed (Các tập đóng của mặt phẳng) {lean="none: Mathlib has no finiteness of V(f, g) for coprime f, g in k[x, y], which needs resultants or Bezout for plane curves"}
1. Cho $f, g \in k[x, y]$ không có nhân tử chung nào ngoài các hằng số. Khi đó $V(f, g)$ là một tập hữu hạn.
2. Mọi tập đóng trong $\mathbb{A}^2$ khác $\mathbb{A}^2$ là hợp của một tập hữu hạn và một tập $V(d)$ với $d \in k[x, y]$, $d \neq 0$.
:::

::: proof
Ta chứng minh hai phần cùng nhau. Cho $Z = V(f_1, \dots, f_m)$ với các đa thức $f_i$ không cùng bằng $0$ (A4, @prop:noeth-varieties-stop). Cho $d$ là một ước chung lớn nhất của chúng trong $k[x, y]$, một miền phân tích duy nhất, và $f_i = dg_i$. Mọi $dg_i$ bằng $0$ tại một điểm khi và chỉ khi tại đó $d$ bằng $0$ hoặc mọi $g_i$ bằng $0$. Vậy $Z = V(d) \cup V(g_1, \dots, g_m)$, và các $g_i$ không có nhân tử chung nào ngoài các hằng số. Chỉ cần chứng tỏ rằng $V(g_1, \dots, g_m)$ là hữu hạn.

Ta làm việc trong $K[y]$ với $K = k(x)$, một miền iđêan chính. Giả sử các $g_i$ có một nhân tử chung $h \in K[y]$ có bậc ít nhất $1$ theo $y$. Nhân với một phần tử của $K$, ta có thể lấy $h \in k[x][y]$ nguyên bản. Cho $g_i \neq 0$. Khi đó $g_i = (r/s)\,hh_i$ với $r, s \in k[x]$ nguyên tố cùng nhau và $h_i \in k[x][y]$ nguyên bản. Tích $hh_i$ là nguyên bản theo bổ đề Gauss (A4, @thm:pring-gauss-lemma), nên $s\,g_i = r\,hh_i$ cho thấy $s$ là ước của $r$. Do đó $s$ là một hằng số, và $h$ là ước của mỗi $g_i$ trong $k[x, y]$, mâu thuẫn. Vậy các $g_i$ sinh ra iđêan đơn vị của $K[y]$, và $1 = \sum_i c_ig_i$ với $c_i \in K[y]$. Nhân với một mẫu số chung $s(x) \neq 0$ của các hệ số. Khi đó $s(x) = \sum_i b_ig_i$ với $b_i \in k[x, y]$. Tại một không điểm chung $(a, b)$ của các $g_i$ ta được $s(a) = 0$, nên chỉ có hữu hạn giá trị của $a$. Tương tự, đổi vai trò của $x$ và $y$, chỉ có hữu hạn giá trị của $b$. Vậy $V(g_1, \dots, g_m)$ là hữu hạn.
:::

::: figure fig:avar-closed-sets {fig=g7-avar-closed-sets width=0.95}
Ba tập, vẽ bằng các điểm thực. Trái: một tập đóng của đường thẳng là hữu hạn, hoặc là cả đường thẳng. Giữa: một tập đóng của mặt phẳng, là hợp của một parabol, một đường thẳng và hai điểm. Phải: một đĩa gồm các điểm thực không đóng. Bao đóng của nó trong tôpô Zariski là cả mặt phẳng.
:::

Xét cái đĩa của @fig:avar-closed-sets, và cho $f \in \mathbb{C}[x, y]$ triệt tiêu tại mọi điểm thực $(a, b)$ với $a^2 + b^2 < 1$. Với một số thực $a$ cố định thỏa mãn $|a| < 1$, đa thức $f(a, y)$ có vô số nghiệm, nên nó bằng $0$. Vậy mỗi hệ số của $f$, xem như đa thức theo $y$, có vô số nghiệm $a$, và $f = 0$. Theo @eq:avar-closure bao đóng của đĩa là $\mathbb{A}^2$.

Vì thế các tập đóng là nhỏ, còn các tập mở là lớn. Trên đường thẳng, hai phần bù của các tập hữu hạn cắt nhau, vì $k$ là vô hạn. Vậy tôpô Zariski trên $\mathbb{A}^1$ không phải là Hausdorff, tuy các điểm là đóng.

## Đa tạp bất khả quy

::: definition def:avar-irreducible (Đa tạp bất khả quy)
Một đa tạp afin $X$ là một **đa tạp bất khả quy** nếu nó là một không gian tôpô bất khả quy: $X \neq \emptyset$, và $X$ không là hợp của hai tập con đóng đều khác $X$.
:::

::: lean def:avar-irreducible
:::

Đây là A7, @def:prsp-irreducible, cho tôpô Zariski. Một đường thẳng là bất khả quy, còn hai trục $V(xy) = V(x) \cup V(y)$ thì không.

::: proposition prop:avar-dense (Các tập mở là trù mật) {lean="none: the Lean files state the Zariski topology, but Mathlib has no irreducibility of k^n in it as a set of points, nor the density of open sets in an irreducible variety in this form"}
1. $\mathbb{A}^n$ là bất khả quy với mọi $n \geq 0$.
2. Cho $X$ là một đa tạp bất khả quy và $U \subseteq X$ mở và khác rỗng. Khi đó $U$ trù mật trong $X$, và $U$ là bất khả quy. Hai tập con mở khác rỗng bất kỳ của $X$ cắt nhau.
3. Cho $X$ và $U$ như trong phần 2. Một đa thức triệt tiêu trên $U$ thì triệt tiêu trên $X$.
4. Một đa tạp bất khả quy có nhiều hơn một điểm không phải là Hausdorff.
:::

::: proof
1. Một đa thức $f \in k[x_1, \dots, x_n]$ với $f(a) = 0$ với mọi $a \in k^n$ thì bằng $0$. Với $n = 1$ điều này đúng vì $k$ là vô hạn, và bước quy nạp là lập luận cho cái đĩa ở trên. Giả sử $\mathbb{A}^n = Z_1 \cup Z_2$ với các tập đóng $Z_i \neq \mathbb{A}^n$. Chọn $f_i \neq 0$ trong $I(Z_i)$. Khi đó $f_1f_2$ triệt tiêu trên cả $\mathbb{A}^n$, nên $f_1f_2 = 0$. Điều này không thể xảy ra trong một miền nguyên.
2. $X = \overline{U} \cup (X \setminus U)$ là hợp của hai tập đóng, và $X \setminus U \neq X$. Vậy $\overline{U} = X$. Nếu $U'$ là một tập mở khác rỗng khác và $U \cap U' = \emptyset$ thì $U \subseteq X \setminus U'$, một tập đóng nhỏ hơn $X$, và $U$ không trù mật. Cuối cùng, cho $U = (U \cap Z_1) \cup (U \cap Z_2)$ với $Z_1, Z_2$ đóng trong $X$. Khi đó $U \subseteq Z_1 \cup Z_2$, nên $X = \overline{U} \subseteq Z_1 \cup Z_2$. Do đó một $Z_i$ là $X$, và $U \cap Z_i = U$.
3. Các không điểm của đa thức trong $X$ tạo thành một tập đóng chứa $U$, nên chúng chứa $\overline{U} = X$.
4. Hai điểm khác nhau trong một không gian Hausdorff có các lân cận mở rời nhau, điều mà phần 2 loại trừ.
:::

Phần 3 là một phương pháp chứng minh: chứng tỏ một đồng nhất thức đa thức trên một tập mở khác rỗng, nơi có thêm các điều kiện giúp ta.

::: example ex:avar-cayley-hamilton (Cayley-Hamilton bằng tính trù mật)
Các ma trận cỡ $n \times n$ trên $k$ tạo thành không gian afin $\mathbb{A}^{n^2}$, với các phần tử của ma trận làm tọa độ. Cho $\chi_A$ là đa thức đặc trưng của $A$. Các phần tử của ma trận $\chi_A(A)$ là các đa thức theo các phần tử của $A$, và ta khẳng định rằng chúng đều bằng $0$.

Cho $\lambda_1, \dots, \lambda_n$ là các trị riêng của $A$, kể cả bội. Tích $\prod_{i < j}(\lambda_i - \lambda_j)^2$ là một đa thức đối xứng theo các $\lambda_i$. Vậy nó là một đa thức theo các hệ số của $\chi_A$ (A5, @thm:splf-symmetric-fundamental), và do đó theo các phần tử của $A$. Tập $U$ nơi nó khác $0$, tức tập các ma trận có $n$ trị riêng khác nhau, là mở. Nó khác rỗng, vì nó chứa một ma trận đường chéo có $n$ phần tử khác nhau. Với $A \in U$ có một cơ sở gồm các vectơ riêng $v_i$ với trị riêng $\lambda_i$, và $\chi_A(A)v_i = \chi_A(\lambda_i)v_i = 0$. Vậy $\chi_A(A) = 0$ trên $U$, và theo phần 3 của @prop:avar-dense điều này đúng với mọi ma trận $A$. Đây là định lý Cayley-Hamilton (A2, @thm:minp-cayley-hamilton).
:::

Một xích giảm các tập đóng trong $\mathbb{A}^n$ phải dừng (A4, @prop:noeth-varieties-stop), nên mọi đa tạp là một không gian tôpô Noether (A7, @def:prsp-noetherian-space).

::: check chk:avar-topology
1. Tìm bao đóng trong $\mathbb{A}^2$ trên $\mathbb{C}$ của tập các điểm $(0, 1/n)$ với $n = 1, 2, 3, \dots$.
2. Tìm mọi tập con đóng của parabol $X = V(y - x^2)$.
3. Tập các điểm $(a, b) \in \mathbb{A}^2$ với $ab \neq 0$ có mở không? Nó có trù mật không?
:::
