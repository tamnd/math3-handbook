---
title: "Sự tách"
source: content/G26-convex-geometry/01-helly/06-cvxh-separation.md
source_hash: "8339851a"
translator: agent
reviewed_by: ""
---

Lấy hình tròn đơn vị đóng và điểm $z = (3, 4)$ ở ngoài nó. Điểm của hình tròn gần $z$ nhất là $p = (\frac35, \frac45)$, nằm trên tia từ $0$ đến $z$. Đường thẳng đi qua trung điểm $(\frac95, \frac{12}{5})$ của $p$ và $z$ với vectơ pháp tuyến $z - p$ là $3x + 4y = 15$. Hình tròn nằm trong $3x + 4y \le 5$, còn $z$ cho giá trị $25$. Vậy đường thẳng này tách hình tròn khỏi $z$. Cùng cách dựng này dùng được cho mọi tập lồi đóng (@fig:cvxh-separation, trái).

::: proposition prop:cvxh-nearest (Điểm gần nhất) {lean="none: Mathlib có kết quả này dưới tên exists_norm_eq_iInf_of_complete_convex"}
Cho $C \subseteq \mathbb{R}^n$ là tập đóng, lồi và khác rỗng, và cho $z \in \mathbb{R}^n$. Khi đó có đúng một điểm $p \in C$ gần $z$ nhất. Một điểm $p \in C$ là điểm này khi và chỉ khi $\langle z - p, y - p \rangle \le 0$ với mọi $y \in C$.
:::

::: proof
Cố định $y_0 \in C$ và đặt $\rho = |z - y_0|$. Tập các $y \in C$ với $|z - y| \le \rho$ là tập compact và khác rỗng. Theo @thm:extreme-value-rn, khoảng cách đến $z$ có một giá trị nhỏ nhất trên tập này, tại một điểm $p$. Các điểm của $C$ nằm ngoài tập này cách $z$ xa hơn $\rho$, nên $p$ là điểm của $C$ gần $z$ nhất. Với $y \in C$ và $t \in (0, 1]$, điểm $p + t(y - p)$ nằm trong $C$, nên
$$0 \le |z - p - t(y - p)|^2 - |z - p|^2 = -2t\langle z - p, y - p \rangle + t^2|y - p|^2.$$
Chia cho $t$ và cho $t \to 0$: ta được $\langle z - p, y - p \rangle \le 0$. Ngược lại, giả sử một điểm $p \in C$ có tính chất này. Khi đó với mọi $y \in C$
$$|z - y|^2 = |z - p|^2 - 2\langle z - p, y - p \rangle + |y - p|^2 \ge |z - p|^2 + |y - p|^2.$$
Vậy mỗi $y \ne p$ cách $z$ xa hơn $p$, và điểm gần nhất là duy nhất.
:::

::: figure fig:cvxh-separation {fig=g26-cvxh-separation width=0.9}
Trái: một tập lồi đóng $C$, một điểm $x$ ở ngoài nó và điểm gần nhất $p$. Đường thẳng qua $p$ vuông góc với $x - p$ tựa vào $C$, và đường thẳng song song qua trung điểm của $p$ và $x$ tách ngặt $x$ khỏi $C$. Phải: các tập lồi đóng $\{xy \ge 1, x > 0\}$ và $\{y \le 0\}$ không cắt nhau, nhưng không có đường thẳng nào tách ngặt chúng.
:::

Cho $H = \{x : \langle u, x \rangle = c\}$ với $u \ne 0$ là một siêu phẳng. Nó tách hai tập $A$ và $B$ nếu $\langle u, a \rangle \ge c \ge \langle u, b \rangle$ với mọi $a \in A$ và $b \in B$. Nó tách ngặt chúng nếu cả hai bất đẳng thức đều ngặt, như trong @sec:cvxh-uses. Nó tách thực sự chúng nếu nó tách chúng và $A \cup B \not\subseteq H$. Đổi $u$ thành $-u$ thì đổi vai trò của $A$ và $B$.

::: lemma lem:cvxh-point-separation (Một điểm nằm ngoài phần trong) {lean="none: Mathlib có các dạng gần với nó, chẳng hạn geometric_hahn_banach_point_closed"}
Cho $C \subseteq \mathbb{R}^n$ là tập lồi, và cho $z \notin \operatorname{int} C$. Khi đó có một vectơ $u \ne 0$ với $\langle u, x \rangle \ge \langle u, z \rangle$ với mọi $x \in C$.
:::

::: proof
Nếu $C = \varnothing$, mọi $u \ne 0$ đều dùng được. Cho $C \ne \varnothing$. Theo @prop:cvxh-closure, bao đóng $\overline{C}$ là tập lồi, và nó là tập đóng.

Trước hết cho $z \notin \overline{C}$, và gọi $p$ là điểm của $\overline{C}$ gần $z$ nhất. Đặt $u = p - z \ne 0$. Theo @prop:cvxh-nearest, $\langle u, x \rangle \ge \langle u, p \rangle = \langle u, z \rangle + |u|^2$ với mọi $x \in C$.

Tiếp theo cho $\operatorname{int} C = \varnothing$. Khi đó $\dim C < n$, vì nếu không thì $\operatorname{relint} C = \operatorname{int} C$ sẽ khác rỗng theo @prop:cvxh-relative-interior. Viết $\operatorname{aff} C = x_0 + W$ với $W \ne \mathbb{R}^n$. Theo @thm:complement có một vectơ $u \ne 0$ trong $W^\perp$. Khi đó $\langle u, x \rangle = \langle u, x_0 \rangle$ trên $\operatorname{aff} C$, tập chứa $\overline{C}$ theo @prop:cvxh-closure. Vậy nếu $z \in \overline{C}$, vectơ $u$ dùng được.

Cuối cùng cho $z \in \overline{C}$ và $\operatorname{int} C \ne \varnothing$. Khi đó $C$ chứa một hình cầu, nên $\operatorname{aff} C = \mathbb{R}^n$, và $\operatorname{int} \overline{C} = \operatorname{int} C$ theo @prop:cvxh-closure. Vậy $z \notin \operatorname{int}\overline{C}$, và có các điểm $z_k \notin \overline{C}$ với $z_k \to z$. Trường hợp đầu cho các vectơ $u_k$, mà ta lấy có độ dài $1$. Theo @thm:bolzano-weierstrass-rn, một dãy con dần tới một vectơ $u$ có độ dài $1$. Từ $\langle u_k, x \rangle \ge \langle u_k, z_k \rangle$, qua giới hạn ta được $\langle u, x \rangle \ge \langle u, z \rangle$.
:::

::: theorem thm:cvxh-separation (Sự tách các tập lồi) {lean="none: Mathlib có trường hợp compact và đóng dưới tên geometric_hahn_banach_compact_closed"}
Cho $A, B \subseteq \mathbb{R}^n$ là các tập lồi khác rỗng.

1. Nếu $A \cap B = \varnothing$, $A$ là tập đóng và $B$ là tập compact, thì có một siêu phẳng tách ngặt $A$ và $B$.
2. Nếu $A \cap B = \varnothing$, thì có một siêu phẳng tách $A$ và $B$.
3. Nếu $\operatorname{relint} A \cap \operatorname{relint} B = \varnothing$, thì có một siêu phẳng tách thực sự $A$ và $B$.

Ngược lại, nếu một siêu phẳng tách thực sự $A$ và $B$, thì $\operatorname{relint} A \cap \operatorname{relint} B = \varnothing$.
:::

::: proof
Với các tập $X$ và $Y$, viết $X - Y$ cho tập các hiệu $x - y$. Nếu $X$ và $Y$ là tập lồi, thì $X - Y$ cũng vậy.

1. Tập $D = A - B$ là tập lồi, và $0 \notin D$. Nó là tập đóng. Thật vậy, cho $a_k - b_k \to d$. Theo @def:compact-rn, một dãy con của $b_k$ dần tới một $b \in B$ nào đó. Khi đó dọc theo dãy con này $a_k \to d + b$, và $d + b \in A$ vì $A$ là tập đóng. Gọi $p$ là điểm của $D$ gần $0$ nhất. Theo @prop:cvxh-nearest, $\langle p, a - b \rangle \ge |p|^2 > 0$ với mọi $a \in A$ và $b \in B$. Theo @thm:extreme-value-rn, hàm $\langle p, b \rangle$ có một giá trị lớn nhất $\beta$ trên $B$. Với $c = \beta + |p|^2/2$ ta được $\langle p, a \rangle > c > \langle p, b \rangle$.
2. Các tập rời nhau có các phần trong tương đối rời nhau, nên phần 3 dưới đây áp dụng được.
3. Đặt $A' = \operatorname{relint} A$ và $B' = \operatorname{relint} B$. Chúng là tập lồi theo @lem:cvxh-segment, và khác rỗng theo @prop:cvxh-relative-interior. Vậy $D = A' - B'$ là tập lồi, và $0 \notin D$. Gọi $V$ là bao tuyến tính của $D$. Tập $D + V^\perp$ là tập lồi và không chứa $0$: nếu $d + w = 0$ với $d \in D$ và $w \in V^\perp$, thì $d = -w \in V \cap V^\perp = \{0\}$. Theo @lem:cvxh-point-separation có $u \ne 0$ với $\langle u, d + w \rangle \ge 0$ với mọi $d \in D$ và $w \in V^\perp$. Vì có thể thay $w$ bằng $tw$ với mọi $t \in \mathbb{R}$, ta được $\langle u, w \rangle = 0$, nên $u \in (V^\perp)^\perp = V$ theo @thm:complement. Nếu $\langle u, d \rangle = 0$ với mọi $d \in D$, thì $u \perp V$, nên $u = 0$. Do đó $\langle u, a \rangle \ge \langle u, b \rangle$ với mọi $a \in A'$ và $b \in B'$, với bất đẳng thức ngặt cho một cặp nào đó. Chọn $c$ với $\inf_{A'} \langle u, a \rangle \ge c \ge \sup_{B'} \langle u, b \rangle$. Các bất đẳng thức được giữ khi chuyển sang bao đóng, và theo @prop:cvxh-closure các bao đóng chứa $A$ và $B$. Hai điểm của một cặp có bất đẳng thức ngặt không cùng nằm trong $H$.

Với chiều ngược lại, cho $H$ tách thực sự $A$ và $B$, và giả sử $z \in \operatorname{relint} A \cap \operatorname{relint} B$. Khi đó $\langle u, z \rangle = c$. Cho $a \in A$. Với $\varepsilon > 0$ nhỏ, điểm $z - \varepsilon(a - z)$ nằm trong $A$, nên $c - \varepsilon(\langle u, a \rangle - c) \ge c$. Vậy $\langle u, a \rangle \le c$, và do đó $a \in H$. Tương tự $B \subseteq H$, trái với giả thiết rằng $H$ tách thực sự $A$ và $B$.
:::

Phần 3 cho phép $A$ và $B$ cùng nằm trong một siêu phẳng $H_0$. Khi đó $H_0$ không tách thực sự chúng, nhưng một siêu phẳng khác có thể làm được. Các đoạn thẳng $[0, 1] \times \{0\}$ và $[1, 2] \times \{0\}$ nằm trên trục $x$, và đường thẳng $x = 1$ tách thực sự chúng.

Trong phần 1, chữ "compact" là cần thiết (@fig:cvxh-separation, phải). Các tập $A = \{(x, y) : x > 0, xy \ge 1\}$ và $B = \{(x, y) : y \le 0\}$ là tập đóng, lồi và rời nhau. Một đường thẳng tách ngặt chúng không chứa điểm nào của $B$, nên nó song song với trục $x$, chẳng hạn $y = c$. Vì $B$ chứa các điểm có $-y$ lớn, tập $B$ nằm trong $y < c$, và $c > 0$. Nhưng điểm $(k, 1/k) \in A$ có $1/k < c$ với $k$ lớn. Trục $y = 0$ tách hai tập, nhưng không tách ngặt.

::: corollary cor:cvxh-halfspaces (Tập lồi đóng là giao của các nửa không gian) {lean="none: Mathlib không phát biểu nó ở dạng này"}
Một tập lồi đóng $C \subseteq \mathbb{R}^n$ là giao của các nửa không gian đóng chứa nó.
:::

::: proof
Với $C = \mathbb{R}^n$, giao là giao của một họ rỗng, và ta hiểu nó là $\mathbb{R}^n$. Với $C = \varnothing$, hai nửa không gian $x_1 \ge 1$ và $x_1 \le 0$ có giao rỗng. Nếu không, cho $z \notin C$. Phần 1 của @thm:cvxh-separation với $A = C$ và $B = \{z\}$ cho một nửa không gian đóng chứa $C$ và không chứa $z$.
:::

Một siêu phẳng tựa của một tập $C$ tại một điểm $z$ là một siêu phẳng đi qua $z$ sao cho $C$ nằm ở một phía đóng của nó.

::: theorem thm:cvxh-support (Siêu phẳng tựa) {lean="none: Mathlib không phát biểu nó ở dạng này"}
Cho $C \subseteq \mathbb{R}^n$ là tập lồi và $z \in C$.

1. Nếu $z \notin \operatorname{int} C$, thì $C$ có một siêu phẳng tựa tại $z$.
2. Nếu $z \notin \operatorname{relint} C$, thì $C$ có một siêu phẳng tựa tại $z$ không chứa $C$.
:::

::: proof
Phần 1 là @lem:cvxh-point-separation với siêu phẳng $\{x : \langle u, x \rangle = \langle u, z \rangle\}$. Với phần 2, các tập $\{z\}$ và $C$ có các phần trong tương đối rời nhau, vì $\operatorname{relint}\{z\} = \{z\}$. Theo phần 3 của @thm:cvxh-separation, có một siêu phẳng $H = \{\langle u, x \rangle = c\}$ với $\langle u, z \rangle \le c \le \langle u, x \rangle$ với $x \in C$, và $\{z\} \cup C \not\subseteq H$. Vì $z \in C$, ta được $\langle u, z \rangle = c$. Vậy $H$ tựa vào $C$ tại $z$ và không chứa $C$.
:::

Nếu $C$ không có điểm trong, phần 1 nói được ít, vì một siêu phẳng chứa $\operatorname{aff} C$ tựa vào $C$ tại mọi điểm. Khi đó phần 2 là dạng hữu ích.

::: check chk:cvxh-separation

1. Tìm các điểm của hình vuông $[0, 1]^2$ gần $(3, 0.5)$ nhất và gần $(2, 3)$ nhất.
2. Với $c$ nào thì đường thẳng $x + y = c$ tách ngặt hình tròn đơn vị đóng và điểm $(2, 2)$?
3. Có đường thẳng nào tách thực sự các đoạn thẳng $[0, 2] \times \{0\}$ và $[1, 3] \times \{0\}$ không?
:::
