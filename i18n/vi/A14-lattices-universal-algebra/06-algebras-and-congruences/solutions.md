---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/solutions.md
source_hash: "9ed6c0b2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:alc-opening

1. Các cặp thỏa mãn $6 \mid a - b$. Iđêan $6\mathbb{Z}$ là lớp của $0$.
2. Các lớp là $\{0, 1\}$ và $\{2\}$. Lớp $\{0, 1\}$ là một iđêan. Lớp $\{2\}$ thì không, vì nó không phải là một tập dưới.
:::

::: answer chk:alc-algebras

1. Trong $(\mathbb{Z}, +)$, đó là tập $\{2, 4, 6, \dots\}$ các số chẵn dương. Trong $(\mathbb{Z}, +, -, 0)$, đó là $2\mathbb{Z}$.
2. Có: $\{0, c, 1\}$ là xích $0 < c < 1$, và một xích đóng với $\wedge$ và $\vee$. Không: $a \wedge c = 0$ không nằm trong $\{a, c\}$.
:::

::: answer chk:alc-homomorphisms-products

1. Không phải với vành, vì $1 \mapsto 2 \ne 1$ và $2(1 \cdot 1) = 2 \ne 4 = 2 \cdot 2$. Có với nhóm, vì $2(x + y) = 2x + 2y$, $2(-x) = -2x$ và $0 \mapsto 0$.
2. Các lớp của quan hệ $h(x) = h(y)$ là $\{(1, 1)\}$ và $\{(0, 0), (0, 1), (1, 0)\}$. Ánh xạ bảo toàn $\wedge$ nhưng không bảo toàn $\vee$: $(0, 1) \vee (1, 0) = (1, 1) \mapsto 1$, nhưng $0 \vee 0 = 0$. Vậy nó không phải là một đồng cấu dàn.
:::

::: answer chk:alc-congruences

1. Không. Ở đây $1 \mathrel{\theta} 3$, nhưng $1 + 1 = 2$ và $3 + 1 = 4$ không có quan hệ với nhau.
2. Theo @prop:alc-lattice-classes, các lớp là các khoảng của xích $0 < 1 < 2$. Vậy các tương đẳng là $\Delta$, quan hệ có các lớp $\{0, 1\}, \{2\}$, quan hệ có các lớp $\{0\}, \{1, 2\}$, và $\nabla$. Mỗi phân hoạch thành các khoảng là một tương đẳng, như với mọi xích. Theo tính lồi, $\operatorname{Cg}(0, 2) = \nabla$.
:::

::: answer chk:alc-isomorphism-theorems

1. $\ker h$ là quan hệ $4 \mid m - n$ và $6 \mid m - n$, tức là $12 \mid m - n$. Theo @thm:alc-isomorphism (1), $h(\mathbb{Z}) \cong \mathbb{Z}/12$, nên nó có $12$ trong số $24$ cặp.
2. Chỉ có $\beta$ và $\nabla$: lớp $\{a, b\}$ của $\alpha$ và lớp $\{0, c\}$ của $\gamma$ không chứa $\{0, a, b\}$. Vậy $\operatorname{Con}(N_5/\beta)$ có hai phần tử, và $N_5/\beta$ là đơn. Thật vậy, $N_5/\beta \cong \mathbf{2}$.
:::

::: answer chk:alc-congruence-lattices

1. Hội có các lớp $\{1, 2, 3\}$ và $\{4\}$, theo @eq:alc-join.
2. Cả hai. Ở đây $\alpha \subseteq \beta$, $\alpha \subseteq \gamma$, $\beta \cap \gamma = \alpha$ và $\beta \vee \gamma = \nabla$. Vậy $\Delta \mapsto \varnothing$, $\alpha \mapsto \{1\}$, $\beta \mapsto \{1, 2\}$, $\gamma \mapsto \{1, 3\}$, $\nabla \mapsto \{1, 2, 3\}$ là một đẳng cấu dàn lên một dàn con của $\mathcal{P}(\{1, 2, 3\})$. Một dàn con của một tập lũy thừa là phân phối, và mỗi dàn phân phối là môđula.
:::

::: answer chk:alc-factor-congruences

1. Nếu $\mathbf{3} \cong B \times C$, thì $|B| \cdot |C| = 3$. Vì $3$ là số nguyên tố, $B$ hoặc $C$ có một phần tử.
2. Tương đẳng $\theta \vee \varphi$ chứa $\theta$ và $\varphi$ và có tính bắc cầu, nên nó chứa $\theta \circ \varphi = \nabla_A$.
:::

::: answer chk:alc-subdirect

1. Không. Giao của các tương đẳng theo môđun $2$ và theo môđun $3$ là $\Delta$. Theo @lem:alc-subdirect-congruences, $n \mapsto (n \bmod 2, n \bmod 3)$ là một phép nhúng trực tiếp con vào $\mathbb{Z}/2 \times \mathbb{Z}/3$. Không phép chiếu nào là đơn ánh, vì $2 < 6$ và $3 < 6$.
2. Xích $\mathbf{2}$ là đơn, nên tương đẳng tối tiểu của nó là $\nabla$. Các nhóm con của $\mathbb{Z}/4$ là $\{0\}$, $\{0, 2\}$ và $\mathbb{Z}/4$, lập thành một xích. Vậy tương đẳng tối tiểu của $\mathbb{Z}/4$ có các lớp $\{0, 2\}$ và $\{1, 3\}$.
:::

::: answer chk:alc-next

1. `FirstOrder.Language.quotientStructure`, trên một setoid có instance `FirstOrder.Language.Prestructure`.
2. Các khoảng trong dàn các nhóm con của các nhóm hữu hạn.
:::

## Bài tập

::: solution exr:alc-kernel
Gọi quan hệ đó là $\rho$. Nó có tính phản xạ, đối xứng và bắc cầu, vì $\psi$ có các tính chất đó. Cho $F$ là một phép toán $n$ ngôi, và cho $(a_i, a_i') \in \rho$ với $i \le n$. Khi đó
$$ h(F^A(a_1, \dots, a_n)) = F^B(h(a_1), \dots, h(a_n)) \mathrel{\psi} F^B(h(a_1'), \dots, h(a_n')) = h(F^A(a_1', \dots, a_n')) . $$
Vậy $\rho$ là một tương đẳng. Với $\psi = \Delta_B$, ta được $\rho = \ker h$.

Trong ngôn ngữ rỗng, mỗi ánh xạ là một đồng cấu. Quan hệ các ảnh chứa $(h(1), h(2)) = (x, y)$ và $(h(3), h(4)) = (y, z)$. Nó chỉ chứa $(x, z)$ nếu $(a, a') \in \theta$ với một $a$ nào đó thỏa mãn $h(a) = x$ và một $a'$ nào đó thỏa mãn $h(a') = z$. Điều đó có nghĩa là $(1, 4) \in \theta$, và điều này sai.
:::

::: solution exr:alc-group-class
Đặt $N = 1/\theta$. Khi đó $1 \in N$. Nếu $a, b \in N$, thì $ab \mathrel{\theta} 1 \cdot 1 = 1$ và $a^{-1} \mathrel{\theta} 1^{-1} = 1$. Với mỗi $g$, $g a g^{-1} \mathrel{\theta} g 1 g^{-1} = 1$, vì $\theta$ có tính phản xạ và tương thích với các phép toán. Vậy $N$ là một nhóm con chuẩn tắc.

Cho $N$ chuẩn tắc, và cho $a \mathrel{\theta_N} b$ có nghĩa là $a^{-1} b \in N$. Quan hệ này có tính phản xạ, vì $a^{-1} a = 1$. Nó có tính đối xứng, vì $(a^{-1} b)^{-1} = b^{-1} a$, và có tính bắc cầu, vì $(a^{-1} b)(b^{-1} c) = a^{-1} c$. Cho $n = a^{-1} a' \in N$ và $m = b^{-1} b' \in N$. Khi đó
$$ (ab)^{-1}(a'b') = b^{-1} n b \cdot m \in N, \qquad a a'^{-1} = a n^{-1} a^{-1} \in N . $$
Hệ thức thứ nhất cho $ab \mathrel{\theta_N} a'b'$. Hệ thức thứ hai nói rằng $(a^{-1})^{-1} a'^{-1} \in N$, tức là $a^{-1} \mathrel{\theta_N} a'^{-1}$. Hằng $1$ không cần kiểm tra gì. Lớp của $1$ là $\{b : b \in N\} = N$.

Vậy $1/\theta_N = N$. Theo @sec:alc-congruences, $a \mathrel{\theta} b$ khi và chỉ khi $a^{-1} b \mathrel{\theta} 1$, nên $\theta_{1/\theta} = \theta$. Hai ánh xạ là các song ánh ngược của nhau, và cả hai đều bảo toàn quan hệ bao hàm. Theo @prop:ltc-order-iso, chúng là các đẳng cấu dàn.
:::

::: solution exr:alc-two-simple
Ở đây $s^k(x) = x + k$, với $k$ được đọc theo môđun $n$. Cho $\theta$ là một tương đẳng, và đặt $H = 0/\theta$. Áp dụng $s^{-b}$ và $s^b$ cho thấy rằng $a \mathrel{\theta} b$ khi và chỉ khi $a - b \in H$. Nếu $h, k \in H$, thì $s^k$ cho $h + k \mathrel{\theta} k \mathrel{\theta} 0$. Vậy $H$ là một tập con hữu hạn khác rỗng của $\mathbb{Z}/n$ đóng với $+$. Nó là một nhóm con, vì các bội của mỗi phần tử quay trở về $0$. Ngược lại, với một nhóm con $H$, quan hệ $a - b \in H$ là một quan hệ tương đương, như trong @exr:alc-group-class, có lớp tại $0$ là $H$. Ngoài ra $s$ tương thích với quan hệ này, vì $(a + 1) - (b + 1) = a - b$. Vậy $\theta \mapsto 0/\theta$ là một song ánh lên tập các nhóm con.

Theo @thm:cos-cyclic-subgroups, $\mathbb{Z}/n$ có một nhóm con với mỗi ước của $n$. Vậy $(\mathbb{Z}/n, s)$ có đúng hai tương đẳng khi và chỉ khi $n$ là số nguyên tố. Nhóm $\mathbb{Z}/p$ có cùng các tương đẳng đó. Thật vậy, $s$ là một phép tịnh tiến cơ bản của nhóm, và mỗi quan hệ $a - b \in H$ là một tương đẳng nhóm theo @exr:alc-group-class. Vậy nhóm này là đơn.
:::

::: solution exr:alc-z6
Các lớp của $\theta$ là $\{0, 2, 4\}, \{1, 3, 5\}$, và các lớp của $\varphi$ là $\{0, 3\}, \{1, 4\}, \{2, 5\}$. Chúng là các tương đẳng theo @exr:alc-group-class. Nếu $(a, b) \in \theta \cap \varphi$, thì $a - b \in \{0, 2, 4\} \cap \{0, 3\} = \{0\}$. Vậy $\theta \cap \varphi = \Delta$. Cho $a, b \in \mathbb{Z}/6$. Hai phần tử $b$ và $b + 3$ khác tính chẵn lẻ, nên một trong hai phần tử đó, gọi là $c$, cùng tính chẵn lẻ với $a$. Khi đó $a \mathrel{\theta} c \mathrel{\varphi} b$, nên $\theta \circ \varphi = \nabla$.

Ánh xạ $n \mapsto n \bmod 2$ là một đồng cấu từ $\mathbb{Z}/6$ lên $\mathbb{Z}/2$ có hạt nhân $\theta$. Ánh xạ $n \mapsto n \bmod 3$ là một đồng cấu lên $\mathbb{Z}/3$ có hạt nhân $\varphi$. Theo @thm:alc-isomorphism (1), $(\mathbb{Z}/6)/\theta \cong \mathbb{Z}/2$ và $(\mathbb{Z}/6)/\varphi \cong \mathbb{Z}/3$. Bây giờ @prop:alc-factor cho $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.
:::

::: solution exr:alc-m3
Cho $a, b, c$ là các nguyên tử của $M_3$. Phép giao của hai nguyên tử khác nhau là $0$, và phép hội của chúng là $1$. Cho $\theta \ne \Delta$. Theo @prop:alc-lattice-classes, $\theta$ chứa một cặp $x < y$. Một cặp như thế là $(0, 1)$, hoặc $(0, u)$ hoặc $(u, 1)$ với một nguyên tử $u$. Trong trường hợp thứ nhất, $\theta = \nabla$, theo tính lồi. Theo tính đối xứng của các nguyên tử, cho $u = a$.

Nếu $0 \mathrel{\theta} a$, thì phép hội với $b$ cho $b \mathrel{\theta} 1$. Sau đó phép giao với $c$ cho $0 \mathrel{\theta} c$, và phép hội với $a$ cho $a \mathrel{\theta} 1$. Vậy $0 \mathrel{\theta} a \mathrel{\theta} 1$, và $\theta = \nabla$. Nếu $a \mathrel{\theta} 1$, thì phép giao với $b$ cho $0 \mathrel{\theta} b$, và trường hợp thứ nhất với $b$ cho $\theta = \nabla$. Vậy $\operatorname{Con} M_3 = \{\Delta, \nabla\}$.

Theo @thm:alc-isomorphism (1), mỗi ảnh đồng cấu của $A$ đẳng cấu với $A/\theta$ với một $\theta \in \operatorname{Con} A$ nào đó. Vậy các ảnh của $M_3$ là $M_3$ và dàn có một phần tử. Theo @ex:alc-n5-congruences, các ảnh của $N_5$ là $N_5$, $N_5/\alpha \cong \mathbf{2} \times \mathbf{2}$, $N_5/\beta \cong N_5/\gamma \cong \mathbf{2}$ và dàn có một phần tử. Các ánh xạ của ví dụ đó là toàn ánh, nên các đẳng cấu này đến từ @thm:alc-isomorphism (1).
:::

::: solution exr:alc-2x2
Viết $0 = (0, 0)$, $p = (1, 0)$, $q = (0, 1)$ và $1 = (1, 1)$. Cho $\theta_1 = \ker \pi_1$, có các lớp $\{0, q\}, \{p, 1\}$, và $\theta_2 = \ker \pi_2$, có các lớp $\{0, p\}, \{q, 1\}$. Theo @prop:alc-lattice-classes (2), $\operatorname{Cg}(x, y) = \operatorname{Cg}(x \wedge y, x \vee y)$. Vậy chỉ cần tìm $\operatorname{Cg}(x, y)$ với $x < y$:

- $(0, p) \vee q = (q, 1)$ và $(q, 1) \wedge p = (0, p)$, nên $\operatorname{Cg}(0, p) = \operatorname{Cg}(q, 1) = \theta_2$;
- theo cùng cách đó, $\operatorname{Cg}(0, q) = \operatorname{Cg}(p, 1) = \theta_1$;
- $\operatorname{Cg}(0, 1) = \nabla$, theo tính lồi.

Mỗi tương đẳng là hội của các tương đẳng chính của các cặp của nó. Vậy nó là hội của một số tương đẳng trong $\theta_1$, $\theta_2$, $\nabla$. Vì $0 \mathrel{\theta_1} q \mathrel{\theta_2} 1$, ta được $\theta_1 \vee \theta_2 = \nabla$. Vậy $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) = \{\Delta, \theta_1, \theta_2, \nabla\}$, với $\theta_1 \cap \theta_2 = \Delta$ và $\theta_1, \theta_2$ không so sánh được. Đây là dàn $\mathbf{2} \times \mathbf{2}$, có các nguyên tử $\theta_1$ và $\theta_2$. Cuối cùng, $(x_1, x_2) \mathrel{\theta_1} (x_1, y_2) \mathrel{\theta_2} (y_1, y_2)$, nên $\theta_1 \circ \theta_2 = \nabla$, và các nguyên tử lập thành một cặp tương đẳng nhân tử.
:::

::: solution exr:alc-second-n5
Cả hai lớp của $\beta$ đều có điểm chung với $B$, nên $B^\beta = N_5$, và $\beta \cap (B^\beta)^2 = \beta$. Quan hệ $\beta \cap B^2$ có các lớp $\{0\}$ và $\{c, 1\}$. Vậy cả hai vế của @eq:alc-second đều có hai phần tử, và cả hai đều đẳng cấu với $\mathbf{2}$. Đẳng cấu đó biến $\{0\}$ thành $0/\beta = \{0, a, b\}$, và $\{c, 1\}$ thành $c/\beta = \{c, 1\}$.
:::

::: solution exr:alc-finite-si-abelian
Cho $G$ có nhiều hơn một phần tử. Theo @exr:alc-group-class, $\operatorname{Con} G$ đẳng cấu với dàn các nhóm con của $G$, vì mỗi nhóm con đều chuẩn tắc. Vậy theo @prop:alc-si-monolith, $G$ là bất khả quy trực tiếp con khi và chỉ khi các nhóm con khác $\{0\}$ của nó có một phần tử nhỏ nhất.

Cho $G = \langle g \rangle$ là nhóm cyclic cấp $p^n$ với $n \ge 1$. Theo @thm:cos-cyclic-subgroups, $G$ có đúng một nhóm con $P$ cấp $p$. Cho $H \ne \{0\}$ là một nhóm con. Nó là nhóm cyclic cấp $p^k$ với $k \ge 1$, nên lại theo @thm:cos-cyclic-subgroups, nó có một nhóm con cấp $p$. Nhóm con đó là $P$, nên $P \subseteq H$. Vậy $G$ là bất khả quy trực tiếp con.

Ngược lại, cho $G$ là bất khả quy trực tiếp con. Vì $G$ hữu hạn, @thm:fab-structure cho $G \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ với $t \ge 1$ và mỗi $d_i \ge 2$. Nếu $t \ge 2$, thì $G \cong B \times C$ với $|B|, |C| \ge 2$. Khi đó các hạt nhân của hai phép chiếu là các tương đẳng khác $\Delta$ có giao là $\Delta$, nên không có tương đẳng tối tiểu. Vậy $G$ là nhóm cyclic cấp $d = d_1$. Giả sử $d = mn$ với $m, n \ge 2$ nguyên tố cùng nhau. Giao của các nhóm con cấp $m$ và cấp $n$ là một nhóm con có cấp chia hết $m$ và $n$, theo định lý Lagrange. Vậy giao của chúng là $\{0\}$, và một lần nữa không có tương đẳng tối tiểu. Vậy $d$ là một lũy thừa của một số nguyên tố.
:::

::: solution exr:alc-prufer
Tập $C_n$ có $p^n$ phần tử $e^{2\pi i k/p^n}$ với $0 \le k < p^n$. Nó là một nhóm cyclic, và $C_0 \subseteq C_1 \subseteq C_2 \subseteq \cdots$, vì $z^{p^n} = 1$ cho $z^{p^{n+1}} = 1$. Vậy $\mathbb{Z}(p^\infty)$ là một nhóm, vì nó là hợp của một xích các nhóm con của $\mathbb{C} \setminus \{0\}$.

Mỗi $z \in \mathbb{Z}(p^\infty)$ nằm trong một $C_m$ nào đó, nên cấp của nó chia hết $p^m$ và bằng $p^k$ với một $k$ nào đó. Nếu $z$ có cấp $p^k$, thì $\langle z \rangle$ là một nhóm con của $C_k$ có $p^k$ phần tử, nên $\langle z \rangle = C_k$. Cho $H$ là một nhóm con. Nếu các cấp của các phần tử của $H$ không bị chặn, thì $H$ chứa vô hạn $C_k$, nên $H = \mathbb{Z}(p^\infty)$. Trong trường hợp còn lại, cho $p^n$ là cấp lớn nhất trong $H$. Khi đó $C_n \subseteq H$. Mỗi $z \in H$ có cấp $p^k$ với $k \le n$, nên $z \in C_k \subseteq C_n$. Vậy $H = C_n$.

Vậy các nhóm con lập thành xích $C_0 \subset C_1 \subset \cdots$ với $\mathbb{Z}(p^\infty)$ ở trên cùng. Theo @exr:alc-group-class, các tương đẳng lập thành một xích có cùng hình dạng. Tương đẳng nhỏ nhất khác $\Delta$ tương ứng với $C_1$. Theo @prop:alc-si-monolith, $\mathbb{Z}(p^\infty)$ là bất khả quy trực tiếp con, với tương đẳng tối tiểu $\{ (z, w) : z^{-1} w \in C_1 \}$. Nó không đơn, vì $C_1 \ne C_2$ cho một tương đẳng thứ ba.
:::

::: solution exr:alc-finite-sd
Nếu $A$ có một phần tử, thì nó là tích của họ rỗng. Cho $A$ có nhiều hơn một phần tử, và cho $M$ là tập các $\theta \in \operatorname{Con} A$ sao cho $A/\theta$ là bất khả quy trực tiếp con. Tập $M$ hữu hạn, vì $A$ hữu hạn.

Cho $a \ne b$. Các tương đẳng không chứa $(a, b)$ lập thành một tập hữu hạn chứa $\Delta_A$. Bắt đầu tại $\Delta_A$, và đi đến một thành viên lớn hơn chừng nào còn có một thành viên như thế. Quá trình này dừng, nên tập đó có một thành viên tối đại $\theta$. Theo @prop:alc-correspondence, các tương đẳng của $A/\theta$ tương ứng với các $\varphi \in \operatorname{Con} A$ thỏa mãn $\theta \subseteq \varphi$. Mỗi $\varphi \ne \theta$ trong số đó chứa $(a, b)$, vì $\theta$ tối đại, nên nó chứa $\theta \vee \operatorname{Cg}(a, b)$. Vậy $(\theta \vee \operatorname{Cg}(a, b))/\theta$ là tương đẳng nhỏ nhất khác $\Delta$ của $A/\theta$. Ngoài ra $a/\theta \ne b/\theta$, nên $A/\theta$ có nhiều hơn một phần tử. Theo @prop:alc-si-monolith, $\theta \in M$.

Vậy mỗi cặp $a \ne b$ nằm ngoài một thành viên nào đó của $M$, và $\bigcap M = \Delta_A$. Theo @lem:alc-subdirect-congruences (1), $a \mapsto (a/\theta)_{\theta \in M}$ là một phép nhúng trực tiếp con của $A$ vào $\prod_{\theta \in M} A/\theta$. Tập $M$ được định nghĩa, không được chọn, và việc đi đến một thành viên tối đại chỉ qua hữu hạn bước. Vậy chứng minh không dùng bổ đề Zorn và cũng không dùng tiên đề chọn.
:::

::: solution exr:alc-compute
Hàm `Lattices(n)` liệt kê các dàn có $n$ phần tử, mỗi lớp đẳng cấu một dàn. Hàm `Lattice` biến một dàn thành một đại số có hai phép toán hai ngôi. Phương thức `Con` liệt kê các tương đẳng. Phương thức này lấy hội của các tương đẳng chính, và phương thức `Cg` tính các tương đẳng chính đó theo ý tưởng của Mal'cev trong @prop:alc-principal. Đây là `Cg`.

```go file=examples/A14/algebra/algebra.go region=cg
// Cg returns the congruence generated by the pairs. It merges the classes of each pair, and for each merged pair
// (x, y) and each basic translation s it merges s(x) and s(y). An equivalence relation that each basic translation
// keeps is a congruence, since an operation can change its arguments one place at a time.
func (a *Algebra) Cg(pairs [][2]int) Partition {
    parent := make([]int, a.N)
    for i := range parent {
        parent[i] = i
    }
    var find func(int) int
    find = func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    var work [][2]int
    union := func(x, y int) {
        if rx, ry := find(x), find(y); rx != ry {
            parent[rx] = ry
            work = append(work, [2]int{x, y})
        }
    }
    for _, xy := range pairs {
        union(xy[0], xy[1])
    }
    ts := a.translations()
    for len(work) > 0 {
        xy := work[len(work)-1]
        work = work[:len(work)-1]
        for _, s := range ts {
            union(s[xy[0]], s[xy[1]])
        }
    }
    return normalize(a.N, find)
}

```

Phép thử `TestSmallLattices` cho các số tương đẳng sau, mỗi số cho một dàn.

| $n$ | số dàn | số tương đẳng |
| --- | --- | --- |
| $1$ | $1$ | $1$ |
| $2$ | $1$ | $2$ |
| $3$ | $1$ | $4$ |
| $4$ | $2$ | $4, 8$ |
| $5$ | $5$ | $2, 5, 8, 8, 16$ |
| $6$ | $15$ | xem bên dưới |

Với $n = 6$, $15$ số đó là $2, 3, 3, 3, 4, 4, 7, 7, 8, 10, 10, 16, 16, 16, 32$.

Số lớn nhất trong mỗi hàng là $2^{n-1}$, của xích. Số $4$ với $n = 4$ là của $\mathbf{2} \times \mathbf{2}$ (@exr:alc-2x2). Số $5$ với $n = 5$ là của $N_5$. Dàn có một phần tử không đơn, theo @def:alc-si. Các dàn đơn là ba dàn có hai tương đẳng: xích $\mathbf{2}$, $M_3$ (@exr:alc-m3), và dàn $M_4$ gồm $0$, $1$ và bốn nguyên tử.
:::

::: solution exr:alc-compact
Viết $S(\theta)$ cho tập các phần tử có lớp gồm nhiều hơn một phần tử. Theo @thm:alc-con-algebraic (3), $\theta$ là compact khi và chỉ khi $\theta = \operatorname{Cg}(X)$ với một $X$ hữu hạn.

Cho $S(\theta)$ hữu hạn. Khi đó $X = \theta \setminus \Delta_A$ nằm trong $S(\theta)^2$, nên nó hữu hạn. Ngoài ra $\operatorname{Cg}(X) \subseteq \theta$ và $\theta = X \cup \Delta_A \subseteq \operatorname{Cg}(X)$. Vậy $\theta$ là compact.

Cho $\theta = \operatorname{Cg}(X)$ với $X$ hữu hạn, và cho $T$ là tập hữu hạn các thành phần của các cặp trong $X$. Quan hệ $\Delta_A \cup T^2$ là một quan hệ tương đương chứa $X$. Vậy $\theta \subseteq \Delta_A \cup T^2$, và $S(\theta) \subseteq T$ là hữu hạn.

Ở đây $S(\nabla_{\mathbb{N}}) = \mathbb{N}$, nên $\nabla_{\mathbb{N}}$ không compact. Cho $\theta_n$ có lớp $\{0, \dots, n\}$, và các lớp còn lại của nó là các tập một phần tử. Mỗi $\theta_n$ là compact, và $\theta_0 \subseteq \theta_1 \subseteq \cdots$. Mỗi cặp $(x, y)$ nằm trong $\theta_{\max(x, y)}$, nên hợp của xích là $\nabla_{\mathbb{N}}$.
:::

::: solution exr:alc-con-distributive
Với $x \in L$, đặt $J_x = \{ j \in J : j \le x \}$. Theo @prop:mdi-finite-birkhoff, $x \mapsto J_x$ là đơn ánh, và $J_{x \wedge y} = J_x \cap J_y$ và $J_{x \vee y} = J_x \cup J_y$.

*Mỗi $\theta_Q$ là một tương đẳng.* Ánh xạ $x \mapsto J_x \cap Q$ là một đồng cấu dàn từ $L$ vào $\mathcal{P}(Q)$, theo hai quy tắc ở trên. Hạt nhân của nó là $\theta_Q$.

*Các phần tử bị phủ.* Cho $j \in J$, và cho $j_*$ là hội của các phần tử nhỏ hơn $j$ và khác $j$. Các phần tử này gồm cả phần tử nhỏ nhất, vì $j$ không phải là phần tử nhỏ nhất. Nếu $j_* = j$, thì $j$ là hội của hữu hạn phần tử nhỏ hơn, và tính bất khả quy đối với hội cho một mâu thuẫn bằng quy nạp theo số số hạng. Vậy $j_* < j$, và mỗi $x < j$ thỏa mãn $x \le j_*$. Do đó $J_j = J_{j_*} \cup \{j\}$, với $j \notin J_{j_*}$. Vậy $(j_*, j) \in \theta_Q$ khi và chỉ khi $j \notin Q$.

*Ánh xạ bảo toàn và phản ánh thứ tự.* Nếu $Q \supseteq Q'$, thì $\theta_Q \subseteq \theta_{Q'}$ là hiển nhiên. Cho $\theta_Q \subseteq \theta_{Q'}$ và $j \in Q'$. Khi đó $(j_*, j) \notin \theta_{Q'}$, nên $(j_*, j) \notin \theta_Q$, và $j \in Q$. Vậy $Q \supseteq Q'$.

*Ánh xạ là toàn ánh.* Cho $\theta \in \operatorname{Con} L$, và cho $Q$ là tập các $j \in J$ thỏa mãn $(j_*, j) \notin \theta$. Trước hết, cho $x \mathrel{\theta} y$, và cho $j \in Q$ với $j \le x$. Khi đó $j = j \wedge x \mathrel{\theta} j \wedge y$. Nếu $j \wedge y < j$, thì $j \wedge y \le j_* \le j$, và tính lồi (@prop:alc-lattice-classes) cho $j_* \mathrel{\theta} j$, và điều này sai. Vậy $j \le y$. Theo tính đối xứng, $J_x \cap Q = J_y \cap Q$, nên $\theta \subseteq \theta_Q$.

Tiếp theo, cho $x \mathrel{\theta_Q} y$. Theo @prop:alc-lattice-classes (2) cho $\theta_Q$ và cho $\theta$, ta có thể giả sử $x < y$. Lấy một xích tối đại $x = x_0 < x_1 < \dots < x_k = y$. Mỗi $J_{x_i} \cap Q$ nằm giữa $J_x \cap Q$ và $J_y \cap Q$, nên các tập này đều bằng nhau. Vậy chỉ cần chứng minh $u \mathrel{\theta} v$ khi $v$ phủ $u$ và $J_u \cap Q = J_v \cap Q$. Vì $J_u \subset J_v$, chọn $j$ tối tiểu trong $J_v \setminus J_u$. Khi đó $j \notin Q$, nên $j_* \mathrel{\theta} j$. Mỗi $j' \in J$ thỏa mãn $j' < j$ đều nằm trong $J_v$, nên nằm trong $J_u$ theo tính tối tiểu. Vậy $J_{j_*} \subseteq J_u$, và $j_* \le u$ theo @prop:mdi-finite-birkhoff. Phép hội với $u$ cho $u \mathrel{\theta} j \vee u$. Ở đây $u < j \vee u \le v$, nên $j \vee u = v$, vì $v$ phủ $u$. Vậy $\theta_Q \subseteq \theta$.

Vậy $Q \mapsto \theta_Q$ là một đẳng cấu thứ tự từ $(\mathcal{P}(J), \supseteq)$ lên $\operatorname{Con} L$, và là một đẳng cấu dàn theo @prop:ltc-order-iso. Phép lấy phần bù biến $(\mathcal{P}(J), \supseteq)$ thành $(\mathcal{P}(J), \subseteq)$. Vậy $\operatorname{Con} L$ là một dàn Boole có $2^{|J|}$ phần tử.
:::

::: solution exr:alc-malcev-x
Cho $\rho$ là tập các cặp $(c, d)$ được nối bởi một xích như thế. Mỗi bước nằm trong $\operatorname{Cg}(X)$ theo @lem:alc-polynomial, vì $(a_i, b_i) \in X$. Vậy $\rho \subseteq \operatorname{Cg}(X)$, theo tính bắc cầu.

Với bao hàm thức kia, $\rho$ chứa $X$, nhờ xích $a, b$ với $p_1(x) = x$. Nó chứa $\Delta_A$, nhờ các xích với $m = 0$. Nó có tính đối xứng, vì có thể đảo ngược một xích, và có tính bắc cầu, vì có thể nối hai xích nối tiếp nhau. Cho $s$ là một phép tịnh tiến cơ bản và $(c, d) \in \rho$. Khi đó $s(z_0), \dots, s(z_m)$ là một xích từ $s(c)$ đến $s(d)$, với cùng các cặp và các đa thức một ngôi $s \circ p_i$. Theo @lem:alc-one-place, $\rho$ là một tương đẳng. Nó chứa $X$, nên $\operatorname{Cg}(X) \subseteq \rho$.
:::

::: solution exr:alc-si-distributive
(1) Cho $f(x) = x \wedge a$ và $g(x) = x \vee a$. Các luật phân phối cho
$$ f(x \vee y) = f(x) \vee f(y), \qquad g(x \wedge y) = g(x) \wedge g(y) . $$
Ngoài ra $f(x \wedge y) = f(x) \wedge f(y)$ và $g(x \vee y) = g(x) \vee g(y)$, vì $a \wedge a = a$ và $a \vee a = a$. Vậy $f$ và $g$ là các đồng cấu, và các hạt nhân của chúng là các tương đẳng. Cho $x \wedge a = y \wedge a$ và $x \vee a = y \vee a$. Khi đó
$$ x = x \wedge (x \vee a) = x \wedge (y \vee a) = (x \wedge y) \vee (x \wedge a) . $$
Các bước này dùng luật hấp thụ, rồi $x \vee a = y \vee a$, rồi luật phân phối. Tiếp theo,
$$ (x \wedge y) \vee (x \wedge a) = (x \wedge y) \vee (y \wedge a) = y \wedge (x \vee a) = y \wedge (y \vee a) = y . $$
Các bước này dùng $x \wedge a = y \wedge a$, rồi luật phân phối, rồi $x \vee a = y \vee a$, rồi luật hấp thụ. Vậy $\ker f \cap \ker g = \Delta_L$.

(2) Cho $L$ là bất khả quy trực tiếp con, với tương đẳng tối tiểu $\mu$, và cho $a \in L$. Nếu không hạt nhân nào là $\Delta_L$, thì cả hai đều chứa $\mu$, và giao của chúng cũng vậy. Vậy $\ker f = \Delta_L$ hoặc $\ker g = \Delta_L$. Nếu $f$ là đơn ánh, thì $f(x \wedge a) = f(x)$ cho $x \wedge a = x$ với mọi $x$, nên $a$ là phần tử lớn nhất. Nếu $g$ là đơn ánh, thì theo cùng cách đó $a$ là phần tử nhỏ nhất. Vậy mỗi phần tử là phần tử lớn nhất hoặc phần tử nhỏ nhất. Khi đó $L$ có nhiều nhất hai phần tử, và nó có nhiều hơn một phần tử. Vậy $L \cong \mathbf{2}$.

(3) Một dàn có một phần tử là dàn con $\{\varnothing\}$ của $\mathcal{P}(\varnothing)$. Cho $L$ có nhiều hơn một phần tử. Theo @thm:alc-birkhoff-subdirect, $L$ là một tích trực tiếp con của các đại số thương bất khả quy trực tiếp con $L/\theta_i$, $i \in I$. Một dàn thương của một dàn phân phối là phân phối, vì các phép toán của nó được tính trên các phần tử đại diện. Theo (2), mỗi $L/\theta_i \cong \mathbf{2}$. Vậy $L$ nhúng được vào $\mathbf{2}^I$, và $\mathbf{2}^I \cong \mathcal{P}(I)$ qua $u \mapsto \{ i : u_i = 1 \}$. Đây lại là @thm:mdi-representation, lần này qua bổ đề Zorn.

Burris và Sankappanavar nêu (2) như một bài tập, và ghi công cho Birkhoff [@burrissankappanavar1981, Chapter IV, Section 8, Exercise 2, p. 164].
:::

::: solution exr:alc-malcev-term
(1) Cho $x \mathrel{\theta} y \mathrel{\varphi} z$, và đặt $w = p(x, y, z)$. Ánh xạ $u \mapsto p(x, y, u)$ là một đa thức một ngôi, nên @lem:alc-polynomial cho $w \mathrel{\varphi} p(x, y, y) = x$. Theo cùng cách đó, $w \mathrel{\theta} p(y, y, z) = z$. Vậy $x \mathrel{\varphi} w \mathrel{\theta} z$, và $\theta \circ \varphi \subseteq \varphi \circ \theta$. Đổi chỗ $\theta$ và $\varphi$ cho bao hàm thức kia.

Đặt $\tau = \theta \circ \varphi = \varphi \circ \theta$. Nó có tính phản xạ, và nó chứa $\theta$ và $\varphi$. Quan hệ ngược của nó là $\varphi \circ \theta = \tau$. Nó có tính bắc cầu, vì $\tau \circ \tau = \theta \circ (\varphi \circ \theta) \circ \varphi = \theta \circ \theta \circ \varphi \circ \varphi = \tau$. Cho $F$ là $n$ ngôi, với $x_i \mathrel{\theta} y_i \mathrel{\varphi} z_i$ với $i \le n$. Khi đó $F(x_1, \dots, x_n) \mathrel{\theta} F(y_1, \dots, y_n) \mathrel{\varphi} F(z_1, \dots, z_n)$. Vậy $\tau$ là một tương đẳng chứa $\theta$ và $\varphi$, và $\theta \vee \varphi \subseteq \tau$. Mỗi tương đẳng chứa $\theta$ và $\varphi$ đều chứa $\theta \circ \varphi$, nên $\tau = \theta \vee \varphi$.

(2) Với các nhóm, $x x^{-1} y = y$ và $x y^{-1} y = x$. Với các vành, $x - x + y = y$ và $x - y + y = x$.

(3) Trong $\mathbf{2}$, $\theta \circ \Delta = \theta = \Delta \circ \theta$ và $\nabla \circ \nabla = \nabla$, nên các tương đẳng giao hoán. Mỗi phép toán hạng thức dàn bảo toàn thứ tự theo từng đối số, bằng quy nạp theo hạng thức: các biến có tính chất này, và $\wedge$ và $\vee$ cũng vậy. Giả sử $p(x, x, y) = y$ và $p(x, y, y) = x$ trong $\mathbf{2}$. Khi đó $p(0, 0, 1) = 1$ và $p(0, 1, 1) = 0$. Nhưng $(0, 0, 1) \le (0, 1, 1)$, nên $p(0, 0, 1) \le p(0, 1, 1)$, và điều này sai. Một chương sau chứng minh rằng với các đa tạp, một hạng thức như thế tương đương với việc mọi thành viên có các tương đẳng giao hoán. Burris và Sankappanavar cho định lý này của Mal'cev [@burrissankappanavar1981, Chapter II, Theorem 12.2, pp. 78-79].
:::

::: solution exr:alc-lean
Mục tiêu thứ nhất là instance của Mathlib, nên `inferInstance` đóng nó. Với mục tiêu thứ hai, `Con.ker f` là hạt nhân, và `Con.ker_rel f` nói rằng nó liên hệ `x` với `y` khi và chỉ khi `f x = f y`. Làm bằng tay, quan hệ `f x = f y` là một quan hệ tương đương, nhờ `rfl`, `symm` và `trans`. Nó tương thích với phép nhân, vì `map_mul` viết lại `f (x * y)` thành `f x * f y`. Sách này đã kiểm tra lời giải với Lean 4.36.0 và Mathlib tại commit fc4f59e577f.

```lean
import Mathlib.GroupTheory.Congruence.Hom

example (M : Type*) [Monoid M] : CompleteLattice (Con M) := inferInstance

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y :=
  ⟨Con.ker f, fun _ _ => Con.ker_rel f⟩

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y :=
  ⟨{ r := fun x y => f x = f y
     iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h k => h.trans k⟩
     mul' := fun {_ _ _ _} h k => by simp only [map_mul, h, k] },
   fun _ _ => Iff.rfl⟩
```
:::
