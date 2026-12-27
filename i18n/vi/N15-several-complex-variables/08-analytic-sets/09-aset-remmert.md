---
title: "Hai định lý lớn hơn"
source: content/N15-several-complex-variables/08-analytic-sets/09-aset-remmert.md
source_hash: "bf3cb695"
translator: agent
reviewed_by: ""
---

Mục này phát biểu hai định lý không kèm chứng minh. Mỗi định lý bỏ đi một giả thiết của hai mục trước. Chứng minh của cả hai có trong Chương II, Mục 8 của [@demailly2012].

Định lý thứ nhất nói về các bao đóng. Cho $B$ là một tập giải tích trong $\Omega$, và cho $A$ là một tập giải tích trong tập mở nhỏ hơn $\Omega \setminus B$. Bao đóng của $A$ trong $\Omega$ có giải tích không?

::: theorem thm:aset-remmert-stein (Remmert và Stein) {lean="none: phát biểu không kèm chứng minh"}
Cho $B$ là một tập giải tích trong một tập mở $\Omega \subseteq \mathbb{C}^n$, và cho $A$ là một tập giải tích trong $\Omega \setminus B$. Nếu có một số $p$ với $\dim B \le p$ và $\dim_x A > p$ với mọi $x \in A$, thì bao đóng $\bar A$ của $A$ trong $\Omega$ là một tập giải tích trong $\Omega$.
:::

Định lý này được lấy từ [@remmertstein1953]. Các số chiều bằng nhau thì không đủ. Cho $B = \{z = 0\}$ trong $\mathbb{C}^2$ và $A = \{(z, w) : z \ne 0, \ w = e^{1/z}\}$. Cả hai tập đều có số chiều 1. Với $w_0 \ne 0$, các số $z_m = (c + 2\pi im)^{-1}$ với $e^c = w_0$ cho các điểm $(z_m, w_0) \in A$, và $z_m \to 0$. Giả sử $\bar A$ giải tích, và cho $f$ là một trong các phương trình của tập này ở gần $(0, w_0)$. Với mỗi $w$ gần $w_0$, hàm $f(\cdot, w)$ có các không điểm hội tụ về $0$, nên $f(\cdot, w) = 0$. Do đó $f = 0$ ở gần $(0, w_0)$, và $\bar A$ chứa một hình cầu. Nhưng $\bar A \subseteq A \cup B$ không có điểm trong. Vậy $\bar A$ không giải tích.

Với định lý này, chứng minh của định lý Chow rất ngắn.

*Chứng minh thứ hai của @thm:aset-chow, từ @thm:aset-remmert-stein.* Cho $V \ne \emptyset$ và cho $C \subseteq \mathbb{C}^{n + 1} \setminus \{0\}$ là nón của $V$. Tại mỗi điểm, số chiều của nón ít nhất là 1, còn $\{0\}$ có số chiều $0$. Vậy $C \cup \{0\}$ giải tích trong $\mathbb{C}^{n + 1}$. Cho $f_1 = \dots = f_m = 0$ là các phương trình của tập này trong một hình cầu quanh $0$, và cho $f_i = \sum_j f_{ij}$ với các đa thức thuần nhất $f_{ij}$ bậc $j$. Với $z \in C$ và mọi $\lambda \ne 0$ nhỏ, ta có $\lambda z \in C$, nên

$$ 0 = f_i(\lambda z) = \sum_j \lambda^j f_{ij}(z) . $$ {#eq:aset-homogeneous-parts}

Do đó $f_{ij}(z) = 0$ với mọi $i$ và $j$. Ngược lại, nếu $z \ne 0$ và mọi $f_{ij}(z)$ đều bằng $0$, thì $\lambda z \in C$ với $\lambda \ne 0$ nhỏ, và do đó $z \in C$. Theo @thm:noeth-hilbert-basis, chỉ cần hữu hạn đa thức trong số các $f_{ij}$.

Chứng minh này ngắn hơn, nhưng dùng một định lý khó hơn toàn bộ @sec:aset-chow. Chứng minh thứ nhất còn cho các phương trình mà ta có thể tính được.

Định lý thứ hai nói về các ảnh. Trong @thm:aset-finite, các thớ là hữu hạn.

::: theorem thm:aset-remmert (Định lý ánh xạ riêng của Remmert) {lean="none: phát biểu không kèm chứng minh"}
Cho $X$ là một tập giải tích trong một tập con mở của $\mathbb{C}^N \times \mathbb{P}^M$, và cho $D \subseteq \mathbb{C}^m$ là một tập mở. Nếu $F : X \to D$ là một ánh xạ chỉnh hình riêng, thì $F(X)$ là một tập giải tích trong $D$.
:::

Ở đây giải tích có nghĩa là giải tích trong mỗi bản đồ tọa độ, như đối với $\mathbb{P}^n$. Định lý đúng với mọi không gian phức $X$ [@remmert1957]. Với $M = 0$, tức là với $X \subseteq \mathbb{C}^N$, định lý không nói điều gì mới: khi đó một ánh xạ riêng có các thớ hữu hạn, theo @prop:aset-compact. Trường hợp mới có các thớ compact với số chiều dương. Một ví dụ là phép chiếu $\mathbb{P}^N \times D \to D$ và hạn chế của nó trên một tập giải tích. Trong trường hợp này, định lý nói rằng ta có thể khử các biến thuần nhất.

::: example ex:aset-image (Một ảnh không giải tích)
Cho $F(z, w) = (z, zw)$ trên $\mathbb{C}^2$. Ảnh chứa mỗi $(x, y)$ với $x \ne 0$, cụ thể là $F(x, y/x)$, và chứa $0$. Vậy
$$ F(\mathbb{C}^2) = \{(x, y) : x \ne 0\} \cup \{(0, 0)\} . $$ {#eq:aset-bad-image}
Tập này không đóng (@fig:aset-image), nên không giải tích. Ánh xạ này không riêng: thớ trên $0$ là cả đường thẳng $z = 0$. Nếu ta làm cho đường thẳng này thành compact, thì trở ngại này không còn. Cho $X$ là tập mọi $((x, y), [s : t]) \in \mathbb{C}^2 \times \mathbb{P}^1$ với $xt = ys$, tức là *phép nổ* (blow-up) của $\mathbb{C}^2$ tại $0$. Phép chiếu $X \to \mathbb{C}^2$ là riêng, vì $\mathbb{P}^1$ compact. Ảnh của phép chiếu này là $\mathbb{C}^2$. Ánh xạ $F$ là phép chiếu này trên phần $s \ne 0$, với $z = x$ và $w = t/s$. Các điểm còn thiếu $(0, y)$ với $y \ne 0$ đến từ một điểm duy nhất $s = 0$ của $\mathbb{P}^1$.
:::

::: figure fig:aset-image {fig=n15-aset-image width=1.0 panels=2}
Các điểm thực của các ảnh qua $F(z, w) = (z, zw)$. Bên trái: ảnh của đa đĩa $|z| < 1$, $|w| < 1$ là $|y| < |x| < 1$ cùng với điểm $0$. Bên phải: ảnh của $\mathbb{C}^2$ gồm mọi điểm trừ các điểm $(0, y)$ với $y \ne 0$.
:::

::: check chk:aset-remmert
1. Trong $\mathbb{C}^3$, cho $B = \{0\}$, và cho $A$ là một tập giải tích trong $\mathbb{C}^3 \setminus \{0\}$ có số chiều thuần 1. Tập $\bar A$ có giải tích trong $\mathbb{C}^3$ không?
2. Đưa ra một tập giải tích $A$ trong $\mathbb{C} \setminus \{0\}$ có bao đóng trong $\mathbb{C}$ không giải tích. Giả thiết nào của @thm:aset-remmert-stein không được thỏa mãn?
:::
