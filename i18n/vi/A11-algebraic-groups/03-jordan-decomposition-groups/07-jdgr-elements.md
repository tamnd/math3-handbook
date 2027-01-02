---
title: "Các tập đóng gồm các phần tử"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/07-jdgr-elements.md
source_hash: "a5b1447f"
translator: agent
reviewed_by: ""
---

Các tập $G_s$ và $G_u$ là các hợp của các lớp liên hợp. Mục này hỏi tập nào trong hai tập đó là đóng, và lớp liên hợp nào là đóng. Các phần tử lũy đơn luôn tạo thành một tập đóng. Các phần tử nửa đơn không nhất thiết như vậy, và trong $\mathrm{SL}_2$ các lớp đóng chính là các lớp của các phần tử nửa đơn.

## Các tập $G_u$ và $G_s$

::: proposition prop:jdgr-closed-sets (Tập các phần tử lũy đơn và tập các phần tử nửa đơn) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G$ là một nhóm đại số.

1. Tập $G_u$ đóng trong $G$.
2. Cho $n \ge 2$. Trong $\mathrm{GL}_n$ tập các phần tử nửa đơn là trù mật, và tập này không đóng.
3. Ánh xạ $N \mapsto 1 + N$ là một đẳng cấu đa tạp từ tập $\mathcal{N}$ các ma trận lũy linh cỡ $n \times n$ lên $(\mathrm{GL}_n)_u$, và $1 + xNx^{-1} = x(1 + N)x^{-1}$ với $x \in \mathrm{GL}_n$. Vậy ánh xạ này đưa các quỹ đạo của $\mathrm{GL}_n$ trong $\mathcal{N}$ lên các lớp liên hợp lũy đơn, và ánh xạ này giữ số chiều và bao đóng của chúng.
:::

::: proof
*Phần 1.* Lấy $G \subseteq \mathrm{GL}_n$ đóng (@prop:lnag-embedding). Theo @thm:jdgr-jordan, phần 3, một phần tử $g \in G$ lũy đơn khi và chỉ khi $(g - 1)^n = 0$. Các phần tử của $(g - 1)^n$ là các đa thức theo các phần tử của $g$, nên $G_u$ là tập không điểm trong $G$ của $n^2$ đa thức.

*Phần 2.* Cho $\chi_g$ là đa thức đặc trưng của $g$, và cho $D(g)$ là biệt thức của đa thức đó. Các hệ số của $\chi_g$ là các đa thức theo các phần tử của $g$, và biệt thức là một đa thức theo các hệ số này, nên $D$ là một hàm chính quy trên $\mathrm{GL}_n$. Trường $k$ vô hạn, nên trường này có $n$ phần tử khác không đôi một khác nhau $\lambda_1, \dots, \lambda_n$, và $D(\operatorname{diag}(\lambda_1, \dots, \lambda_n)) \neq 0$. Vậy $\{D \neq 0\}$ là một tập con mở khác rỗng của đa tạp bất khả quy $\mathrm{GL}_n$, và tập này trù mật. Một ma trận với $D(g) \neq 0$ có $n$ trị riêng khác nhau, nên ma trận đó chéo hóa được. Do đó các phần tử nửa đơn tạo thành một tập trù mật. Ma trận $1 + E_{12}$ không nửa đơn, nên tập này không phải là cả $\mathrm{GL}_n$, và do đó tập này không đóng.

*Phần 3.* Ánh xạ $N \mapsto 1 + N$ là hạn chế của một phép tịnh tiến của không gian mọi ma trận, với nghịch đảo $g \mapsto g - 1$. Một ma trận $1 + N$ lũy đơn khi và chỉ khi $N$ lũy linh. Công thức cho phép liên hợp là hiển nhiên. Một đẳng cấu đa tạp chuyển tác động này thành tác động kia thì giữ các quỹ đạo, số chiều và bao đóng.
:::

Theo phần 3, @ex:lnag-nilpotent-orbits cho các lớp lũy đơn của $\mathrm{GL}_3$. Đó là các lớp có kiểu Jordan $(3)$, $(2, 1)$ và $(1, 1, 1)$, có số chiều $6$, $4$ và $0$. Bao đóng của lớp kiểu $(3)$ là cả $(\mathrm{GL}_3)_u$. Thật vậy, với $s \neq 0$, phép liên hợp bởi $\operatorname{diag}(1, 1, s^{-1})$ đưa $1 + E_{12} + E_{23}$ đến $1 + E_{12} + sE_{23}$. Ánh xạ $s \mapsto 1 + E_{12} + sE_{23}$ liên tục, và $k \setminus \{0\}$ trù mật trong $k$. Vậy bao đóng của lớp này chứa giá trị $1 + E_{12}$ tại $s = 0$, là một phần tử có kiểu $(2, 1)$. Bao đóng của một lớp bất biến dưới phép liên hợp, nên bao đóng đó chứa cả lớp kiểu $(2, 1)$. Theo cách tương tự, phép liên hợp bởi $\operatorname{diag}(s, 1, 1)$ đưa $1 + E_{12}$ đến $1 + sE_{12}$, nên bao đóng cũng chứa $1$.

Milne phát biểu phần 1, và ông ghi chú rằng $G_s$ nói chung không đóng [@milne2015a, 11.21]. Phép thử của ông cho phần 1 là đa thức đặc trưng $(T - 1)^n$.

## Các lớp liên hợp của $\mathrm{SL}_2$

Cho $G = \mathrm{SL}_2$ và $u = 1 + E_{12}$. Với $g$ có các hàng $(a, b)$ và $(c, d)$, đặt $t = a + d$. Đa thức đặc trưng của $g$ là $x^2 - tx + 1$. Các nghiệm của đa thức này là $\lambda$ và $\lambda^{-1}$, và $(\lambda - \lambda^{-1})^2 = t^2 - 4$. Vậy $g$ có hai trị riêng khác nhau khi và chỉ khi $t^2 \neq 4$. Ta viết $C(g)$ cho lớp liên hợp của $g$ trong $\mathrm{SL}_2$.

Ta dùng một sự kiện hai lần. Cho $h \in \mathrm{SL}_2$ và $y \in \mathrm{GL}_2$. Nếu có một $z \in \mathrm{GL}_2$ với $\det z = \det y$ giao hoán với $h$, thì $yhy^{-1} = (yz^{-1})h(yz^{-1})^{-1}$ với $\det(yz^{-1}) = 1$. Vậy $yhy^{-1} \in C(h)$.

::: proposition prop:jdgr-sl2-classes (Các lớp liên hợp của $\mathrm{SL}_2$) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Cho $G = \mathrm{SL}_2$ và $t \in k$.

1. Nếu $t^2 \neq 4$, thì tập $\{g \in G : \operatorname{tr} g = t\}$ là một lớp liên hợp. Lớp này đóng, và các phần tử của nó là nửa đơn.
2. Tập $\{g \in G : \operatorname{tr} g = 2\}$ là tập $G_u$. Tập này là hợp của hai lớp $\{1\}$ và $C(u)$. Bao đóng của $C(u)$ là $C(u) \cup \{1\}$, nên $C(u)$ không đóng.
3. Tập $\{g \in G : \operatorname{tr} g = -2\}$ là hợp của hai lớp $\{-1\}$ và $C(-u)$, và bao đóng của $C(-u)$ là $C(-u) \cup \{-1\}$.

Vậy lớp của $g \in \mathrm{SL}_2$ đóng khi và chỉ khi $g$ nửa đơn.
:::

::: proof
*Phần 1.* Cho $\operatorname{tr} g = \operatorname{tr} g' = t$. Cả hai ma trận có hai trị riêng khác nhau $\lambda$ và $\lambda^{-1}$, nên cả hai chéo hóa được. Vậy $g = yhy^{-1}$ và $g' = y'hy'^{-1}$ với $h = \operatorname{diag}(\lambda, \lambda^{-1})$ và một $y, y' \in \mathrm{GL}_2$ nào đó. Ma trận $z = \operatorname{diag}(1, \det y)$ giao hoán với $h$, nên $g \in C(h)$ theo sự kiện ở trên, và theo cách tương tự $g' \in C(h)$. Vậy tập này là một lớp. Tập này là tập không điểm của $\operatorname{tr} - t$, nên tập này đóng.

*Phần 2.* Nếu $\operatorname{tr} g = 2$, thì đa thức đặc trưng là $(x - 1)^2$, nên $(g - 1)^2 = 0$ và $g$ lũy đơn. Ngược lại, một $g$ lũy đơn chỉ có trị riêng $1$, nên $\operatorname{tr} g = 2$. Cho $g \neq 1$ lũy đơn. Dạng Jordan của $g$ là $u$, nên $g = yuy^{-1}$ với $y \in \mathrm{GL}_2$. Chọn $a \in k$ với $a^2 = \det y$. Ma trận vô hướng $z = a \cdot 1$ giao hoán với $u$ và có $\det z = \det y$, nên $g \in C(u)$. Do đó $G_u = \{1\} \cup C(u)$.

Để tìm bao đóng, cho $v(c) = 1 + cE_{12}$ với $c \in k$. Ánh xạ $v \colon k \to G$ là một cấu xạ. Với $c \neq 0$, chọn $s$ với $s^2 = c$ và đặt $x = \operatorname{diag}(s, s^{-1})$. Khi đó $xux^{-1} = 1 + s^2E_{12} = v(c)$, nên $v(c) \in C(u)$. Tập $k \setminus \{0\}$ trù mật trong $k$, và $v$ liên tục, nên

$$1 = v(0) \in v\big(\overline{k \setminus \{0\}}\big) \subseteq \overline{v(k \setminus \{0\})} \subseteq \overline{C(u)}.$$

Tập $\{\operatorname{tr} = 2\}$ đóng và chứa $C(u)$, nên $\overline{C(u)} = C(u) \cup \{1\}$. Vì $1 \notin C(u)$, lớp $C(u)$ không đóng.

*Phần 3.* Ánh xạ $g \mapsto -g$ là một đẳng cấu từ đa tạp $G$ lên chính nó. Ánh xạ này đưa các lớp liên hợp đến các lớp liên hợp, vì $-1$ thuộc tâm, và ánh xạ này đổi dấu của vết. Áp dụng ánh xạ này cho phần 2. Trong đặc số $2$ các phần 2 và 3 là cùng một phát biểu.

*Phát biểu cuối.* Các phần tử nửa đơn là các phần tử của phần 1 và các phần tử thuộc tâm $\pm 1$. Các lớp của các phần tử này là đóng. Các phần tử khác nằm trong $C(u)$ hoặc $C(-u)$, và các lớp này không đóng.
:::

Vết tách $\mathrm{SL}_2$ thành các tập đóng $\{\operatorname{tr} = t\}$. Mỗi tập này chứa đúng một lớp nửa đơn, và lớp này đóng. Với $t = \pm 2$, lớp của phần tử nửa đơn $\pm 1$ là một điểm, và lớp còn lại chứa điểm đó trong bao đóng của nó (@fig:jdgr-classes).

::: figure fig:jdgr-classes {fig=a11-jdgr-classes width=0.55}
Các thớ của vết trên $\mathrm{SL}_2$. Đặt $x = \frac{1}{2}(a - d)$. Khi đó $\det g = 1$ nói rằng $x^2 + bc = \frac{1}{4}t^2 - 1$, nên thớ $\{\operatorname{tr} = t\}$ là một mặt bậc hai theo các tọa độ $(x, b, c)$. Hình vẽ chỉ các điểm thực với $b = z$ và $c = -z$, tại đó phương trình là $x^2 - z^2 = \frac{1}{4}t^2 - 1$. Hai hyperbol là các thớ với $t^2 > 4$ và với $t^2 < 4$, và mỗi hyperbol là một lớp đóng. Thớ với $t = 2$ là mặt nón: lớp $C(u)$ cùng với điểm $1$ trong bao đóng của nó.
:::

Với $\mathrm{GL}_n$ điều tương tự đúng: lớp của $g$ đóng khi và chỉ khi $g$ nửa đơn, và $g_s$ nằm trong bao đóng của lớp của $g$ (@exr:jdgr-gln-classes).

::: check chk:jdgr-elements
1. Tập các phần tử nửa đơn của $D_n$ có đóng trong $D_n$ không? Tập các phần tử lũy đơn của $B_n$ có đóng trong $B_n$ không?
2. Tìm lớp liên hợp trong $\mathrm{SL}_2$ của ma trận có các hàng $(1, 1)$ và $(1, 2)$. Lớp này đóng trong những đặc số nào?
3. Cho $g \in \mathrm{SL}_2$ có các hàng $(-1, 5)$ và $(0, -1)$. Phần tử nửa đơn nào nằm trong bao đóng của $C(g)$?
:::
