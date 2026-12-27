---
title: "Các ví dụ và các phép toán"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/06-dhol-examples.md
source_hash: "e0b49c53"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có một phép kiểm tra, và ta dùng nó để dựng nhiều miền chỉnh hình từ một số ít miền ban đầu.

::: definition def:dhol-polyhedron (Khối đa diện giải tích) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở và $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$. Một **khối đa diện giải tích** trong $\Omega$ là một tập mở $P$ là hợp của các thành phần liên thông của
$$ N = \{ z \in \Omega : \lvert f_j(z) \rvert < 1 \text{ với } j = 1, \ldots, m \} $$ {#eq:dhol-polyhedron}
và có bao đóng là một tập con compact của $\Omega$.
:::

Các đa đĩa là ví dụ đầu tiên, với $f_j = \frac{z_j - a_j}{r_j}$. Trong @fig:dhol-polyhedron, các hàm là $\frac{z}{1.4}$ và $\frac{z^2 - 1}{1.2}$ trên $\mathbb{C}$.

::: figure fig:dhol-polyhedron {fig=n15-dhol-polyhedron width=0.95 panels=2}
Bên trái: tập trong mặt phẳng cho bởi $\lvert z^2 - 1 \rvert < 1.2$ và $\lvert z \rvert < 1.4$ là một khối đa diện giải tích. Biên của tập này gồm các cung của hai đường cong, mỗi hàm ứng với một đường cong. Bên phải: với cận 0.9 thay cho 1.2, tập này có hai thành phần liên thông. Mỗi thành phần cũng là một khối đa diện giải tích.
:::

::: proposition prop:dhol-operations (Các phép toán) {lean="none: thư viện không có mệnh đề này"}
1. Mỗi tập mở lồi là một miền chỉnh hình.
2. Cho $\Omega_\alpha$ là các miền chỉnh hình trong $\mathbb{C}^n$. Khi đó phần trong của $\bigcap_\alpha \Omega_\alpha$ là một miền chỉnh hình. Nói riêng, giao của hữu hạn miền chỉnh hình là một miền chỉnh hình.
3. Một tập mở là miền chỉnh hình khi và chỉ khi mỗi thành phần liên thông của nó là miền chỉnh hình.
4. Cho $\Omega \subseteq \mathbb{C}^n$ và $D \subseteq \mathbb{C}^m$ là các miền chỉnh hình và cho $F \colon \Omega \to \mathbb{C}^m$ là ánh xạ chỉnh hình. Khi đó $F^{-1}(D)$ là một miền chỉnh hình.
5. Nếu $\Omega$ là một miền chỉnh hình và $F \colon \Omega \to \Omega'$ song chỉnh hình thì $\Omega'$ là một miền chỉnh hình.
6. Mỗi khối đa diện giải tích $P$ trong một tập mở $\Omega$ là một miền chỉnh hình. Bản thân tập $\Omega$ không nhất thiết là miền chỉnh hình.
:::

::: proof
Theo @thm:dhol-cartan-thullen, ta có thể dùng các bao. Cho $K$ là một tập con compact khác rỗng của tập đang xét.

*Phần 1.* Cho $\Omega$ lồi. Có $\varepsilon > 0$ sao cho $B(z, \varepsilon) \subseteq \Omega$ với mọi $z \in K$. Gọi $C_\varepsilon$ là tập mọi $z$ có $B(z, \varepsilon) \subseteq \Omega$. Tập này lồi, vì mỗi điểm của $B((1-t)z + tw, \varepsilon)$ có dạng $(1-t)z' + tw'$ với $z' \in B(z, \varepsilon)$ và $w' \in B(w, \varepsilon)$. Tập này đóng: nếu $z_k \to z$ và $\zeta \in B(z, \varepsilon)$ thì $\zeta \in B(z_k, \varepsilon)$ với $k$ đủ lớn. Vậy $C_\varepsilon$ chứa bao lồi đóng $A$ của $K$. Tập $A$ đóng, bị chặn và là tập con của $C_\varepsilon \subseteq \Omega$. Theo @prop:dhol-hull, $\hat K_\Omega \subseteq A$ là tập compact.

*Phần 2.* Gọi $\Omega$ là phần trong của giao, gọi $\delta_\Omega$ và $\delta_\alpha$ là các hàm $\delta_r$ của $\Omega$ và $\Omega_\alpha$ với $r = (1, \ldots, 1)$, và cho $z \in \Omega$. Một đa đĩa mở là tập con của $\Omega$ khi và chỉ khi nó là tập con của mọi $\Omega_\alpha$, nên $\delta_\Omega(z) = \inf_\alpha \delta_\alpha(z)$. Mỗi hàm trong $\mathcal{O}(\Omega_\alpha)$ có hạn chế trên $\Omega$ là một hàm chỉnh hình. Vậy $\hat K_\Omega$ là tập con của bao của $K$ trong $\Omega_\alpha$. Theo @cor:dhol-radius, $\delta_\alpha \ge \delta_\alpha(K) \ge \delta_\Omega(K)$ trên $\hat K_\Omega$ với mọi $\alpha$. Lấy infimum, ta được $\delta_\Omega(\hat K_\Omega) \ge \delta_\Omega(K)$. Như ta đã nói sau định lý, bất đẳng thức này với một $r$ là đủ.

*Phần 3.* Ở đây dùng định nghĩa thì trực tiếp hơn. Giả sử mọi thành phần của $\Omega$ là miền chỉnh hình, và giả sử có $V$ và $W$ như trong định nghĩa sao cho mọi hàm trên $\Omega$ đều thác triển được. Lấy $C$ từ @lem:dhol-boundary. Tập này là tập con của một thành phần $\Omega'$ của $\Omega$. Một hàm trên $\Omega'$ trở thành một hàm trên $\Omega$ nếu ta cho nó bằng 0 ở những chỗ còn lại. Vậy $V$ và $C$ chỉ ra rằng $\Omega'$ không là miền chỉnh hình, mâu thuẫn. Ngược lại, cho $\Omega'$ là một thành phần của $\Omega$ có $V$ và $W$ như trong @def:dhol-domain sao cho mọi hàm trên $\Omega'$ thác triển được. Nếu $V \subseteq \Omega$ thì tập liên thông $V$ sẽ là tập con của $\Omega'$, vì $V$ cắt $\Omega'$. Vậy $V \not\subseteq \Omega$, và mọi hàm trên $\Omega$ thác triển được. Khi đó $\Omega$ không là miền chỉnh hình.

*Phần 4.* Tập $\Omega' = F^{-1}(D)$ mở. Cho $K \subset \Omega'$ là tập compact, và gọi $L$ là bao của tập compact $F(K)$ trong $D$. Cho $z$ thuộc bao của $K$ trong $\Omega'$. Với $g \in \mathcal{O}(D)$, hàm $g \circ F$ chỉnh hình trên $\Omega'$, nên $\lvert g(F(z)) \rvert \le \max_{F(K)} \lvert g \rvert$. Như vậy $F(z) \in L$. Bằng cách lấy hạn chế của các hàm trên $\Omega$, ta cũng có $z \in \hat K_\Omega$. Vậy bao này là tập con của $\hat K_\Omega \cap F^{-1}(L)$. Ở đây $\hat K_\Omega$ và $L$ compact. Giao này đóng trong $\hat K_\Omega$ nên compact, và là tập con của $\Omega'$. Áp dụng phần 3 của @prop:dhol-hull.

*Phần 5.* Phép hợp thành với $F$ là một song ánh giữa $\mathcal{O}(\Omega')$ và $\mathcal{O}(\Omega)$. Vậy $F$ biến bao của $F^{-1}(K)$ thành bao của $K$. Ảnh liên tục của một tập compact thì compact.

*Phần 6.* Trên $K \subset P$ ta có $\lvert f_j \rvert \le q$ với mọi $j$, trong đó $q < 1$ là một số chung. Vậy bao của $K$ trong $P$ là tập con của tập $Q$ gồm mọi $z \in \overline P$ có $\lvert f_j(z) \rvert \le q$ với mọi $j$. Tập $Q$ compact, vì $\overline P \subset \Omega$ compact. Ta chứng minh rằng $Q \subseteq P$. Một điểm $z \in Q$ thuộc tập $N$ ở @eq:dhol-polyhedron. Thành phần của $N$ chứa $z$ là một lân cận của $z$, và $z \in \overline P$, nên thành phần này cắt $P$. Vì $P$ là một hợp các thành phần nên $P$ chứa toàn bộ thành phần này. Vậy $z \in P$.
:::

Phần 4 cho ta nhiều tập cùng một lúc. Nếu $\Omega$ là một miền chỉnh hình và $f, f_1, \ldots, f_m \in \mathcal{O}(\Omega)$ thì các tập
$$ \{ z \in \Omega : \lvert f_j(z) \rvert < 1 \text{ với mọi } j \} , \qquad \{ z \in \Omega : f(z) \ne 0 \} $$ {#eq:dhol-by-functions}
là các miền chỉnh hình, ứng với $D = \Delta^m$ và $D = \mathbb{C} \setminus \{0\}$. Phần bù của tập không điểm của một hàm luôn là miền chỉnh hình. Phần bù của một điểm trong $\mathbb{C}^2$ thì không.

Các khối đa diện giải tích không chỉ là những ví dụ đặc biệt. Mỗi miền chỉnh hình đều được chúng lấp đầy.

::: corollary cor:dhol-polyhedra (Khối đa diện quanh một bao) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở, cho $K \subset \Omega$ là tập compact với $\hat K_\Omega = K$, và cho $U \subseteq \Omega$ là tập mở với $K \subseteq U$. Khi đó có một khối đa diện giải tích $P$ trong $\Omega$ với $K \subseteq P \subseteq U$. Nói riêng, mỗi tập con compact của một miền chỉnh hình $\Omega$ là tập con của một khối đa diện giải tích trong $\Omega$.
:::

::: proof
Với $K = \emptyset$, lấy $P = \emptyset$ cùng với hàm $f_1 = 2$. Cho $K \ne \emptyset$. Ta thu nhỏ $U$ sao cho $\overline U$ là một tập con compact của $\Omega$. Với mỗi $p \in \partial U$ ta có $p \in \Omega \setminus \hat K_\Omega$. Vậy có $f \in \mathcal{O}(\Omega)$ với $\lvert f \rvert < 1$ trên $K$ và $\lvert f(p) \rvert > 1$. Bất đẳng thức cuối vẫn đúng ở gần $p$. Tập $\partial U$ compact, nên hữu hạn hàm $f_1, \ldots, f_m$ thuộc loại này là đủ: tại mỗi điểm của $\partial U$, một trong các hàm đó có giá trị tuyệt đối lớn hơn 1. Gọi $N$ là tập ở @eq:dhol-polyhedron ứng với các hàm này, và đặt $P = N \cap U$. Tập $N$ không cắt $\partial U$. Vậy mỗi thành phần của $N$ hoặc là tập con của $U$ hoặc không cắt $U$, và $P$ là một hợp các thành phần của $N$. Ta có $K \subseteq P$, và $\overline P \subseteq \overline U$ là một tập con compact của $\Omega$.

Khẳng định cuối là trường hợp $U = \Omega$ với $\hat K_\Omega$ thay cho $K$.
:::

## Hợp và lân cận

Phép hợp không giữ được tính chất này. Hình Hartogs @eq:dhol-figure là hợp của $\{ \lvert z \rvert < a , \lvert w \rvert < 1 \}$ và $\{ \lvert z \rvert < 1 , b < \lvert w \rvert < 1 \}$. Cả hai tập đều là tích của các tập mở trong mặt phẳng, nên là miền chỉnh hình. Hợp của hai tập này thì không. Với một dãy tăng các miền chỉnh hình, hợp của dãy vẫn là một miền chỉnh hình. Đây là một định lý của Behnke và Stein, được chứng minh ở Mục 6.4.

Một hình cầu đóng có những lân cận nhỏ là miền chỉnh hình, đó là các hình cầu lớn hơn. Ta có thể chờ đợi bao đóng của mỗi miền chỉnh hình bị chặn cũng có tính chất như vậy. Ví dụ sau cho thấy điều đó sai.

::: example ex:dhol-triangle (Tam giác Hartogs)
Khi nói đến **tam giác Hartogs**, ta hiểu đó là miền
$$ T = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert < \lvert w \rvert < 1 \} . $$ {#eq:dhol-triangle}
Trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$, miền này là một tam giác (@fig:dhol-triangle). Ánh xạ $(z, w) \mapsto (\frac zw, w)$ song chỉnh hình từ $T$ lên $\Delta \times (\Delta \setminus \{0\})$. Ánh xạ ngược của nó là $(u, w) \mapsto (uw, w)$. Vậy $T$ là một miền chỉnh hình theo @prop:dhol-first và phần 5 của @prop:dhol-operations. Hàm $\frac1w$ trên $T$ không thác triển được đến 0.

*Khẳng định.* Cho $f$ là một hàm chỉnh hình trên một tập mở $U \supseteq \overline T$. Khi đó có $F \in \mathcal{O}(\Delta^2)$ với $F = f$ trên $T$.

Điểm 0 thuộc $\overline T$, nên $U$ chứa một song đĩa $\{ \lvert z \rvert < \varepsilon, \lvert w \rvert < \varepsilon \}$ với $\varepsilon < 1$. Với $\varepsilon < c < 1$, đặt
$$ H_c = \{ (z, w) : \lvert z \rvert < c , \ \lvert w \rvert < 1 , \ \lvert z \rvert < \varepsilon \text{ hoặc } \lvert w \rvert > c \} . $$
Khi đó $H_c \subseteq U$. Thật vậy, một điểm của $H_c$ có $\lvert z \rvert < \lvert w \rvert$ thì thuộc $T$. Các điểm còn lại của $H_c$ có $\lvert w \rvert \le \lvert z \rvert < c$. Do đó $\lvert z \rvert < \varepsilon$ và $\lvert w \rvert < \varepsilon$, và các điểm này thuộc song đĩa nhỏ. Theo @thm:hart-figure có một hàm $F_c$, chỉnh hình với $\lvert z \rvert < c$ và $\lvert w \rvert < 1$, sao cho $F_c = f$ trên $H_c$. Tập $T_c = \{ (z, w) \in T : \lvert z \rvert < c \}$ liên thông: từ mỗi điểm $(z, w)$ của tập này có một đoạn thẳng dẫn đến $(0, w)$, và các điểm $(0, w)$ với $0 < \lvert w \rvert < 1$ lập thành một tập liên thông. Vậy $F_c = f$ trên $T_c$ theo @thm:hsev-identity. Với $c < c'$, các hàm $F_c$ và $F_{c'}$ trùng nhau trên $T_c$, do đó trùng nhau ở nơi cả hai hàm cùng xác định. Ghép các hàm này lại, ta được $F$ trên $\Delta^2$.

Suy ra mỗi miền chỉnh hình $U \supseteq \overline T$ chứa $\Delta^2$: nếu trái lại thì $V = \Delta^2$ và $W = T$ mâu thuẫn với @def:dhol-domain. Vậy không có miền chỉnh hình nào ở giữa $\overline T$ và một lân cận nhỏ của $\overline T$.
:::

::: figure fig:dhol-triangle {fig=n15-dhol-triangle width=0.95 panels=2}
Bên trái: tam giác Hartogs trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Bên phải: một lân cận của bao đóng của tam giác chứa một song đĩa nhỏ có tâm 0, và do đó chứa hình Hartogs $H_c$ được tô đậm hơn, ở đây với $\varepsilon = 0.25$ và $c = 0.6$. Hàm thác triển được lên song đĩa $\lvert z \rvert < c$, $\lvert w \rvert < 1$.
:::

::: check chk:dhol-examples
1. Dùng @eq:dhol-by-functions, chỉ ra rằng $\{ (z, w) : \lvert z \rvert < 1, \lvert zw - 1 \rvert < 1 \}$ là một miền chỉnh hình.
2. Tập $\{ (z, w) : zw \ne 1 \}$ có là miền chỉnh hình không? Còn tập $\{ (z, w) : (z, w) \ne (1, 1) \}$ thì sao?
3. Trong phần 6 của @prop:dhol-operations ta cần $\overline P \subset \Omega$. Cho $\Omega = \Delta^2 \setminus \{0\}$, $f_1 = z$ và $f_2 = w$. Tập $N$ là gì, và $N$ có là một khối đa diện giải tích trong $\Omega$ không?
:::
