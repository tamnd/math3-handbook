---
title: "Lời giải"
source: content/G13-schemes/04-fibre-products/solutions.md
source_hash: "91d0970b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fpr-opening
1. Modulo $5$ các bình phương là $0, 1, 4$, và các nghiệm là $(\pm 1, 0)$ và $(0, \pm 1)$. Bốn cặp đó cũng là các nghiệm modulo $3$. Theo định lý phần dư Trung Hoa (@thm:rcrt-crt), một nghiệm modulo $15$ là một cặp gồm một nghiệm modulo $3$ và một nghiệm modulo $5$. Vậy có $4 \cdot 4 = 16$ nghiệm.
2. Ở đây $x$ lẻ và $y$ chẵn. Khi đó $x^2 = 1$ modulo $8$, nên $y^2 = 0$ và $y \in \{0, 4\}$. Đó là $4 \cdot 2 = 8$ nghiệm.
3. Ta có $17 \equiv 1$ và $19 \equiv 3$ modulo $4$. Vậy có $16$ và $20$ nghiệm.
4. Một cấu xạ $\operatorname{Spec}\mathbb{Z} \to C$ là một cặp số nguyên với $x^2 + y^2 = 1$. Có bốn cặp: $(\pm 1, 0)$ và $(0, \pm 1)$. Trên $\mathbb{Q}$ có vô hạn nghiệm, vì @eq:fpr-circle-lines cho mỗi $t \in \mathbb{Q}$ một nghiệm riêng.
:::

::: answer chk:fpr-base
1. Chúng là các đồng cấu $A$-đại số $A[t] \to A[t]$, và mỗi đồng cấu được cho bởi ảnh $F \in A[t]$ của $t$. Vậy mỗi đa thức $F$ cho đúng một cấu xạ.
2. Mỗi $c \in \mathbb{C}$ cho đúng một cấu xạ, xác định bởi $t \mapsto c$. Ảnh là hạt nhân của $\mathbb{R}[t] \to \mathbb{C}$. Với $c$ thực, đó là $(t - c)$. Với $c$ không thực, đó là iđêan của đa thức $(t - c)(t - \bar c)$, nên $c$ và $\bar c$ cho cùng một điểm.
3. Một cấu xạ $T \to X \times_X Y$ là một cặp $(a, b)$ với $a : T \to X$, $b : T \to Y$ và $a = g \circ b$. Vậy $b$ là một cấu xạ bất kỳ, và nó xác định $a$. Do đó $Y$ có tính chất phổ dụng.
4. Có. Hợp thành của đồ thị với phép chiếu thứ hai $q$ là $u$.
:::

::: answer chk:fpr-existence
1. Trong trường hợp afin, @thm:aff-adjunction được dùng cho một lược đồ $T$ không nhất thiết là afin. Trong Bước 1 các lược đồ con mở $T_i$ của $T$ không nhất thiết là afin, ngay cả khi $T$ là afin. Vậy ta cần tính chất phổ dụng của $P_i$ với mọi lược đồ.
2. Nó là rỗng. Một điểm $z$ của tích sẽ có ảnh trong $S_1 \cap S_2 = \varnothing$.
3. Nó dùng $mn$ tập mở afin.
4. Tích được phủ bởi $\operatorname{Spec} k[x, t]$ và $\operatorname{Spec} k[x, t^{-1}]$, hai mảnh này cắt nhau theo $\operatorname{Spec} k[x, t, t^{-1}]$. Một hàm toàn cục là một phần tử của $k[x, t] \cap k[x, t^{-1}] = k[x]$.
:::

::: answer chk:fpr-points
1. Đặt $\alpha = \sqrt[3]{2}$ và $K = \mathbb{Q}(\alpha)$. Vành là $K[x]/(x^3 - 2)$, và $x^3 - 2 = (x - \alpha)(x^2 + \alpha x + \alpha^2)$. Nhân tử thứ hai không có nghiệm trong $K \subseteq \mathbb{R}$, vì các nghiệm của nó không phải là số thực. Vậy có hai điểm. Các trường thặng dư của chúng có bậc $3$ và $6$ trên $\mathbb{Q}$.
2. Điểm tổng quát của $xy = 1$ nằm trên $(\eta, \eta)$. Vậy các điểm là điểm tổng quát của mặt phẳng và các điểm tổng quát của mọi đường cong bất khả quy không phải là đường thẳng đứng hoặc đường thẳng ngang.
3. Vành là $k[x]/(x^2(x - 1)) = k[x]/(x^2) \times k$. Có một điểm kép $x = 0$ và một điểm đơn $x = 1$, với mỗi trường $k$.
4. Cả hai trường thặng dư đều là $\mathbb{C}$, và $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} = \mathbb{C} \times \mathbb{C}$. Vậy có hai điểm, $(x^2 + 1, y - x)$ và $(x^2 + 1, y + x)$.
:::

::: answer chk:fpr-base-change
1. Các vành là $\mathbb{F}_5[x]/(x^2)$, $(\mathbb{Z}/25)[x]/(x^2 - 5)$ và $\mathbb{Q}(\sqrt{5})$. Chỉ vành thứ ba là rút gọn. Trong vành thứ hai, $x^4 = 25 = 0$ và $x \ne 0$.
2. Chúng bằng nhau. Cả hai đều biểu diễn các cấu xạ $T \to X$ trên $S$ với một $S'$-lược đồ $T$, và mỗi cấu xạ như vậy có ảnh nằm trong $X_U$.
3. Một ví dụ là lược đồ $x^2 - 5xy = 25$ trong $\mathbb{A}^2$ trên $\mathbb{Z}_{(5)}$. Trên $\mathbb{Q}$ đặt $u = x$ và $v = x - 5y$. Khi đó phương trình là $uv = 25$, và thớ tổng quát là $\operatorname{Spec}\mathbb{Q}[u, u^{-1}]$. Modulo $5$ phương trình là $x^2 = 0$, nên thớ đặc biệt không rút gọn.
:::

::: answer chk:fpr-immersions
1. Chúng là $\operatorname{Spec}\mathbb{Z}/2^a3^b$ với $a, b \ge 1$.
2. Nó là phép nhúng mở của $D(x)$. Nó không phải là một phép nhúng đóng, vì ảnh của nó không đóng. Đồng cấu $k[x] \to k[x, x^{-1}]$ cũng không toàn ánh.
3. Ảnh vừa mở vừa đóng trong $X$. Ngược lại, mỗi tập con vừa mở vừa đóng cho một $i$ như vậy. Với $X = \operatorname{Spec} A$, các tập này ứng với các phần tử lũy đẳng của $A$.
4. Vành là $k[x, y]/(y - x^3, y) = k[x]/(x^3)$. Đó là một điểm, và vành có số chiều $3$ trên $k$. Đường thẳng $y = 0$ là tiếp tuyến tại một điểm uốn.
:::

::: answer chk:fpr-reduced
1. Ta có $72 = 2^3 \cdot 3^2$. Căn lũy linh của $\mathbb{Z}/72$ là $(6)$, nên $X_{\mathrm{red}} = \operatorname{Spec}\mathbb{Z}/6$. Các lược đồ con đóng là $\operatorname{Spec}\mathbb{Z}/d$ với $12$ ước $d$ của $72$. Với $d = 1$ đó là lược đồ rỗng.
2. Nó là $\operatorname{Spec}$ của ảnh của $A \to A_f$. Nếu $A$ là một miền nguyên và $f \ne 0$, ánh xạ này là đơn ánh, và ảnh là $\operatorname{Spec} A$. Nếu $f$ là lũy linh thì $A_f = 0$ và ảnh là rỗng.
3. Không phải lúc nào cũng vậy. Lược đồ $(X_{\mathrm{red}})_K$ là một lược đồ con đóng có cùng các điểm với $X_K$, nên nó chứa $(X_K)_{\mathrm{red}}$. Chúng bằng nhau khi và chỉ khi $(X_{\mathrm{red}})_K$ là rút gọn. Với $k = \mathbb{F}_p(t)$ và $X = \operatorname{Spec} K$, trong đó $K = k(t^{1/p})$, điều này sai.
:::

::: answer chk:fpr-geometric
1. Với $c \ne 0$ đa thức là $(x - \sqrt{c}\,y)(x + \sqrt{c}\,y)$ trên $\overline{\mathbb{Q}}$, với hai nhân tử khác nhau. Vậy $X_{\overline{\mathbb{Q}}}$ là rút gọn, và nó là hợp của hai đường thẳng khác nhau. Với $c = 0$ nó là $x^2 = 0$, bất khả quy và không rút gọn. Vậy nó chỉ bất khả quy hình học với $c = 0$, và nó rút gọn hình học khi và chỉ khi $c \ne 0$.
2. Có ba điểm hình học, một điểm với mỗi nghiệm phức của $x^3 - 2$. Lược đồ có một điểm.
3. Có. Một trường mở rộng $L$ của $K$ cũng là một trường mở rộng của $k$, và $(X_K)_L = X_L$.
4. Điều này được dùng trong @lem:vdim-separating, để tìm $t_1, \dots, t_r$ sao cho $F$ là tách được trên $k(t_1, \dots, t_r)$. Với $F = \mathbb{F}_p(t^{1/p})$ trên $k = \mathbb{F}_p(t)$ ta có $r = 0$, và $F$ không tách được trên $k$.
:::

::: answer chk:fpr-computing
1. Modulo $3$ ta có $g = (x^2 + 1)^2$. Với $d = 1$ ta được $\gcd(g, x^3 - x) = 1$. Với $d = 2$ đa thức $x^2 + 1$ chia hết $x^9 - x$, nên $h = x^2 + 1$. Với $e = 1$: $g = x^2 + 1$ và $h' = x^2 + 1$, nên $n_{2, 1} = 0$. Với $e = 2$: $g = 1$ và $h' = 1$, nên $n_{2, 2} = 1$. Thớ là một điểm với trường thặng dư $\mathbb{F}_9$ và bội $2$.
2. Modulo $2$ đa thức là $-1$, và thớ là rỗng. Modulo $3$ nó là $2x - 1 = 2(x - 2)$, và thớ là một điểm với trường thặng dư $\mathbb{F}_3$. Vành là $\mathbb{Z}[1/2]$.
3. Các điểm có trường thặng dư $\mathbb{F}_5$ và $\mathbb{F}_{25}$. Trường $\mathbb{F}_{125}$ không chứa $\mathbb{F}_{25}$. Vậy có một điểm với giá trị trong $\mathbb{F}_{125}$. Với giá trị trong $\mathbb{F}_{25}$ có $1 + 2 = 3$ điểm, vì $\mathbb{F}_{25}$ có hai tự đẳng cấu.
4. Ta có $N(1000) = N(8)N(125) = 16 \cdot 25 \cdot 4 = 1600$.
:::

## Bài tập

::: solution exr:fpr-quadratic-fibres
Trên $2$ đa thức là $x^2 + 1 = (x + 1)^2$, và trên $3$ nó là $x^2$. Cả hai thớ đều là một điểm với bội $2$ và trường thặng dư $\mathbb{F}_p$. Trên $5$ phần tử $3$ không phải là một bình phương, nên thớ là một điểm với trường thặng dư $\mathbb{F}_{25}$. Trên $11$ ta có $5^2 = 25 = 3$, và thớ là hai điểm $x = \pm 5$. Trên $13$ ta có $4^2 = 16 = 3$, và thớ là hai điểm $x = \pm 4$. Các điểm trên $5$, $11$ và $13$ là đơn, và các điểm trên $11$ và $13$ có trường thặng dư $\mathbb{F}_p$.
:::

::: solution exr:fpr-characteristics
Ảnh của $\operatorname{Spec}\mathbb{Q}$ trong $\operatorname{Spec}\mathbb{Z}$ là điểm tổng quát, và ảnh của $\operatorname{Spec}\mathbb{F}_p$ là $(p)$. Một điểm của tích sẽ phải có ảnh là cả hai điểm này. Trong $\mathbb{Q} \otimes_{\mathbb{Z}} \mathbb{F}_p$ ta có $a \otimes b = (a/p) \otimes pb = 0$. Vậy vành là $0$, và phổ của nó là rỗng.
:::

::: solution exr:fpr-basic-intersection
Tích là phổ của $A_f \otimes_A A_g$. Theo các tính chất phổ dụng, một đồng cấu từ vành này đến $B$ là một đồng cấu $A \to B$ gửi $f$ và $g$ đến các phần tử khả nghịch. Điều này cũng có nghĩa là gửi $fg$ đến một phần tử khả nghịch. Vậy $A_f \otimes_A A_g = A_{fg}$, và tích là $D(fg) = D(f) \cap D(g)$, như trong @ex:fpr-open-intersection.
:::

::: solution exr:fpr-gaussian-field
Ta có $\mathbb{C} \otimes_{\mathbb{Q}} \mathbb{Q}[x]/(x^2 + 1) = \mathbb{C}[x]/((x - i)(x + i)) = \mathbb{C} \times \mathbb{C}$. Có hai điểm, và cả hai đều có trường thặng dư $\mathbb{C}$.
:::

::: solution exr:fpr-sum-ideals
1. Theo @lem:fpr-affine tích là phổ của $A/I \otimes_A A/J$. Một đồng cấu từ vành này đến $B$ là một đồng cấu $A \to B$ bằng $0$ trên $I$ và trên $J$, tức là trên $I + J$. Vậy vành là $A/(I + J)$.
2. Lược đồ $Z \sqcup Z'$ là phổ của $A/I \times A/J$, và hạt nhân của $A \to A/I \times A/J$ là $I \cap J$. Theo @prop:fpr-image ảnh là $\operatorname{Spec} A/(I \cap J)$.
3. Hợp của $L_1$ và $L_2$ có iđêan $(x) \cap (y) = (xy)$. Giao của nó với $D$ có vành $k[x, y]/(xy, x - y) = k[x]/(x^2)$. Các giao $D \cap L_1$ và $D \cap L_2$ đều có iđêan $(x, y)$. Vậy hợp của chúng là gốc tọa độ với vành $k$. Hai lược đồ con có cùng một điểm nhưng khác nhau: iđêan $(I_1 \cap I_2) + J$ nhỏ hơn $(I_1 + J) \cap (I_2 + J)$.
:::

::: solution exr:fpr-graph
Ta dùng các điểm với giá trị trong một lược đồ $T$, và @eq:fpr-functor.

1. Một điểm của phép đổi cơ sở với giá trị trong $T$ là một cặp gồm $(x, y) \in (X \times_S Y)(T)$ và $y' \in Y(T)$ với $(u \circ x, y) = (y', y')$. Vậy $y = y' = u \circ x$, và điểm này được xác định bởi $x \in X(T)$, một phần tử tùy ý. Vậy $X$ là phép đổi cơ sở. Phép chiếu của nó đến $X \times_S Y$ là $x \mapsto (x, u \circ x)$, tức là đồ thị.
2. Một điểm của $E$ với giá trị trong $T$ là một cặp gồm $h \in X(T)$ và $y \in Y(T)$ với $(u \circ h, v \circ h) = (y, y)$. Vậy các cấu xạ $T \to E$ là các $h$ với $u \circ h = v \circ h$.
3. Cho $S = \operatorname{Spec} R$ và $Y = \operatorname{Spec} B$. Đường chéo ứng với $B \otimes_R B \to B$, $b \otimes b' \mapsto bb'$, một toàn ánh. Vậy $\Delta_Y$ là một phép nhúng đóng, và phép đổi cơ sở $E \to X$ của nó cũng vậy (@prop:fpr-immersions). Với đường thẳng $Y$ có hai gốc trên $k$, lấy $X = \mathbb{A}^1_k$ và cho $u$ và $v$ là hai phép bao hàm. Một điểm $x \ne 0$ có lân cận mở $D(t)$, trên đó $u = v$. Tại $x = 0$ các ảnh khác nhau. Vậy $E$ là lược đồ con mở $\mathbb{A}^1_k \setminus \{0\}$, và nó không đóng.
:::

::: solution exr:fpr-pasting
1. Hợp thành $\operatorname{Spec}\kappa(s') \to S' \to S$ bằng $\operatorname{Spec}\kappa(s') \to \operatorname{Spec}\kappa(s) \to S$ (@prop:schm-points). Theo phép dán, phép đổi cơ sở của $X$ dọc theo đường thứ nhất là $(X_{S'})_{s'}$, và dọc theo đường thứ hai là $X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(s')$.
2. Áp dụng phần 1 cho $S' = Y$. Với $s$ là ảnh của $y$, thớ là $X_s \times_{\kappa(s)} \operatorname{Spec}\kappa(y)$.
3. Cấu xạ $u \times \mathrm{id}_Y : X \times_S Y \to X' \times_S Y$ là phép đổi cơ sở của $u$ dọc theo phép chiếu $X' \times_S Y \to X'$, theo phép dán. Tương tự, $\mathrm{id}_{X'} \times v$ là một phép đổi cơ sở của $v$. Bây giờ $u \times v = (\mathrm{id}_{X'} \times v) \circ (u \times \mathrm{id}_Y)$.
:::

::: solution exr:fpr-chart-of-blowup
Đặt $\kappa = \kappa(P)$. Thớ là phổ của $\kappa[x, y]/(x - a, xy - b) = \kappa[y]/(ay - b)$.

Nếu $a \ne 0$, nó là một điểm với trường thặng dư $\kappa$, với $y = b/a$. Nếu $a = 0$ và $b \ne 0$, vành là $0$ và thớ là rỗng. Nếu $a = b = 0$ thì $P$ là gốc tọa độ, và thớ là đường thẳng $\mathbb{A}^1_k$.

Vậy ảnh là $D(x) \cup \{o\}$ với gốc tọa độ $o$. Nó không đóng, vì nó chứa điểm tổng quát của mặt phẳng và không phải là cả mặt phẳng. Nó không mở: phần bù của nó là đường thẳng $x = 0$ bỏ đi gốc tọa độ. Bao đóng của điểm tổng quát của đường thẳng này chứa $o$, nên phần bù không đóng.
:::

::: solution exr:fpr-surjective
1. Cho $X \to S$ là toàn ánh, và cho $s' \in S'$ có ảnh $s$. Có $x \in X$ nằm trên $s$. Theo @prop:fpr-points có một điểm của $X \times_S S'$ nằm trên cặp $(x, s')$.
2. Cho $s \in S$. Lấy $s' \in S'$ nằm trên $s$ và một điểm $z$ của $X_{S'}$ nằm trên $s'$. Ảnh của $z$ trong $X$ nằm trên $s$.
3. Lấy $\operatorname{Spec}\mathbb{C} \to \operatorname{Spec}\mathbb{R}$, một ánh xạ giữa hai không gian một điểm. Phép đổi cơ sở của nó sang $\operatorname{Spec}\mathbb{C}$ là $\operatorname{Spec}(\mathbb{C} \times \mathbb{C}) \to \operatorname{Spec}\mathbb{C}$. Thớ duy nhất có hai điểm.
:::

::: solution exr:fpr-universally-injective
1. Đây là phần 3 của @exr:fpr-surjective.
2. *Từ (a) đến (b).* Cho $\alpha, \beta : \operatorname{Spec} K \to X$ có cùng hợp thành với $f$. Chúng cho hai lát cắt của $X_K = X \times_S \operatorname{Spec} K \to \operatorname{Spec} K$. Cấu xạ này là đơn ánh, nên cả hai lát cắt có cùng ảnh $z$, và $\kappa(z)$ là một trường với $K \to \kappa(z) \to K$ là ánh xạ đồng nhất. Vậy $\kappa(z) = K$, và mỗi lát cắt là cấu xạ chính tắc $\operatorname{Spec}\kappa(z) \to X_K$. Do đó $\alpha = \beta$.

   *Từ (b) đến (c).* Cho $f(x) = f(x') = s$. Gọi $K$ là một trường thặng dư của $\kappa(x) \otimes_{\kappa(s)} \kappa(x')$, vành này khác $0$. Ta được hai điểm của $X(K)$ với các ảnh $x$ và $x'$ và cùng ảnh trong $S(K)$. Vậy $x = x'$, và $f$ là đơn ánh.

   Đặt $k = \kappa(s)$, và giả sử $a \in \kappa(x)$ không có lũy thừa $a^{q^n}$ nào trong $k$. Ta khẳng định rằng $k(a)$ có hai $k$-đồng cấu đến cùng một trường, khác nhau tại $a$. Nếu $a$ là siêu việt trên $k$, lấy $a \mapsto T$ và $a \mapsto T + 1$ đến $k(T)$. Bây giờ cho $a$ là đại số với đa thức tối tiểu $m(T) = m_1(T^{q^n})$, trong đó $n$ lớn nhất có thể nếu $q > 1$, và $m_1 = m$ nếu $q = 1$. Khi đó $m_1$ là bất khả quy với $m_1' \ne 0$, nên nó là tách được. Bậc của nó khác $1$, vì $a^{q^n} \notin k$. Vậy $m_1$ có hai nghiệm khác nhau trong $\overline{k}$, và $m$ cũng có hai nghiệm khác nhau. Khẳng định được chứng minh. Vậy $w = a \otimes 1 - 1 \otimes a$ có ảnh khác không qua một đồng cấu từ $k(a) \otimes_k k(a)$ đến một trường, và $w$ không lũy linh. Vành $k(a) \otimes_k k(a)$ là một vành con của $\kappa(x) \otimes_k \kappa(x)$. Vậy $w$ không lũy linh trong đó, và có một iđêan nguyên tố của $\kappa(x) \otimes_k \kappa(x)$ không chứa $w$. Trường thặng dư $K$ của nó cho hai phần tử khác nhau của $X(K)$ có cùng ảnh trong $S(K)$.

   *Từ (c) đến (a).* Cho $S' \to S$ là một cấu xạ, và cho $s' \in S'$ có ảnh $s$. Nếu không có điểm nào của $X$ nằm trên $s$ thì thớ trên $s'$ là rỗng. Trong trường hợp còn lại có đúng một điểm $x$ như vậy. Theo @prop:fpr-points các điểm trên $s'$ là các iđêan nguyên tố của $B = \kappa(x) \otimes_{\kappa(s)} \kappa(s')$. Cho $u = \sum_i a_i \otimes b_i \in B$. Nếu $q > 1$ thì với $n$ lớn ta có $u^{q^n} = \sum_i a_i^{q^n} \otimes b_i^{q^n} \in \kappa(s')$. Nếu $q = 1$ thì $\kappa(x) = \kappa(s)$ và $B = \kappa(s')$. Vậy mỗi phần tử của $B$ là khả nghịch hoặc lũy linh, và $B$ có đúng một iđêan nguyên tố.
:::

::: solution exr:fpr-dvr-ideal
1. Các tập mở của $X$ là $\varnothing$, $\{\eta\}$ và $X$. Một phủ mở của $X$ chứa chính $X$, và một phủ mở của $\{\eta\}$ chứa $\{\eta\}$. Vậy mỗi tiền bó có giá trị $0$ trên $\varnothing$ là một bó. Thu hẹp $\mathcal{I}(X) = 0 \to K$ là thu hẹp của $\mathcal{O}_X$, và $\mathcal{I}(U)$ là một iđêan của $\mathcal{O}_X(U)$ với mỗi $U$.
2. Thớ của bó tại $x$ là giá trị trên $X$, lân cận nhỏ nhất của $x$. Vậy $(\mathcal{O}_X/\mathcal{I})_x = R/0 = R$ và $(\mathcal{O}_X/\mathcal{I})_\eta = K/K = 0$. Do đó $Z = \{x\}$, và thu hẹp của bó là vành $R$ trên một điểm. Nếu đây là một lược đồ thì nó sẽ là afin, vì một lân cận afin của $x$ là toàn bộ $Z$. Vậy nó sẽ là $\operatorname{Spec} R$. Nhưng $\operatorname{Spec} R$ có hai điểm.
3. Theo @thm:fpr-closed-affine ta có $Z = \operatorname{Spec} R/I$ với một iđêan $I$. Hạt nhân có các lát cắt $I$ trên $X$ và $I_K = I \cdot K$ trên $\{\eta\}$. Vậy nó là một trong các bó với $\mathcal{I}(X) = I$ và $\mathcal{I}(\{\eta\}) = I \cdot K$. Với $I = 0$ đây là bó không. Với $I = (\pi^n)$, $n \ge 0$, giá trị trên $\{\eta\}$ là $K$.
:::

::: solution exr:fpr-separable
*Tách được kéo theo rút gọn.* Theo @thm:sepn-primitive-element ta có $K = k[x]/(f)$ với một đa thức bất khả quy tách được $f$. Vậy $K \otimes_k \overline{k} = \overline{k}[x]/(f)$, và $f$ là một tích các nhân tử bậc nhất khác nhau. Theo @thm:tnsm-fields vành là $\overline{k}^{[K : k]}$.

*Rút gọn kéo theo tách được.* Cho $a \in K$ có đa thức tối tiểu $f$ không tách được. Khi đó $f$ có một nghiệm bội $\alpha \in \overline{k}$, nên $\overline{k}[x]/(f)$ có phần tử lũy linh khác không $f/(x - \alpha)$. Vành này là $k(a) \otimes_k \overline{k}$. Nó là một vành con của $K \otimes_k \overline{k}$, vì $\overline{k}$ là phẳng trên $k$. Vậy $K \otimes_k \overline{k}$ không rút gọn.

*Các điểm.* Vành $B = K \otimes_k \overline{k}$ có số chiều hữu hạn trên $\overline{k}$. Vậy mỗi iđêan nguyên tố là tối đại, và trường thặng dư của nó là một mở rộng hữu hạn của $\overline{k}$, do đó là $\overline{k}$. Các iđêan nguyên tố tương ứng với các $\overline{k}$-đồng cấu $B \to \overline{k}$, bằng cách lấy hạt nhân. Đó là các $k$-đồng cấu $K \to \overline{k}$. Số các đồng cấu này là $[K : k]_s$ theo @def:sepn-separable-degree.

*Ví dụ.* Với $u = t^{1/p} \in \overline{k}$ vành là $\overline{k}[x]/(x^p - t) = \overline{k}[x]/((x - u)^p)$. Nó có một điểm, với bội $p$.
:::

::: solution exr:fpr-rational-connected
*Bước 1. Phép chiếu là mở.* Cho $K$ là một trường mở rộng của $k$. Câu hỏi có tính địa phương trên $X$, nên ta cho $X = \operatorname{Spec} A$. Ta chứng tỏ rằng ảnh của $D(u)$ là mở với mỗi $u \in A \otimes_k K$. Phần tử $u$ nằm trong $A \otimes_k K_0$ với một trường mở rộng hữu hạn sinh $K_0$ của $k$. Tập $D(u)$ trong $X_K$ là nghịch ảnh của $D(u)$ trong $X_{K_0}$, và $X_K \to X_{K_0}$ là toàn ánh theo @prop:fpr-points. Vậy cả hai có cùng ảnh trong $X$, và ta có thể giả sử $K = K_0$. Khi đó $K$ là hữu hạn trên một trường $E = k(t_1, \dots, t_r)$ nào đó, và $X_K \to X$ là hợp thành $X_K \to X_E \to X$. Chỉ cần chứng tỏ cả hai ánh xạ là mở.

*Trường $E$.* Cho $u \in A \otimes_k E$. Sau khi nhân với một phần tử khả nghịch lấy từ $k[t_1, \dots, t_r]$ ta có $u \in A[t_1, \dots, t_r]$. Các điểm của $D(u)$ trên $\mathfrak{p} \in X$ là các iđêan nguyên tố của $\kappa(\mathfrak{p}) \otimes_k E$ không chứa ảnh $\bar u$ của $u$. Vành này là một miền nguyên, một vành các phân thức của $\kappa(\mathfrak{p})[t_1, \dots, t_r]$. Vậy có một iđêan nguyên tố như vậy khi và chỉ khi $\bar u \ne 0$, tức là khi có một hệ số của $u$ không nằm trong $\mathfrak{p}$. Vậy ảnh của $D(u)$ là hợp của các tập $D(c)$ với các hệ số $c$ của $u$.

*Mở rộng hữu hạn.* Đặt $B = A \otimes_k E$ và cho $u \in B \otimes_E K$. Vành này là một $B$-môđun tự do có hạng $n = [K : E]$. Gọi $T^n + c_1T^{n - 1} + \dots + c_n$, với $c_i \in B$, là đa thức đặc trưng của phép nhân với $u$. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$. Khi đó $D(u)$ không có điểm nào trên $\mathfrak{q}$ khi và chỉ khi ảnh $\bar u$ trong $\kappa(\mathfrak{q}) \otimes_E K$ là lũy linh. Điều này đúng khi và chỉ khi mọi $c_i$ bằng $0$ trong $\kappa(\mathfrak{q})$. Ở một chiều, đa thức đặc trưng của một ma trận lũy linh trên một trường là $T^n$. Ở chiều kia, ta dùng định lý Cayley và Hamilton. Vậy ảnh của $D(u)$ là $\bigcup_i D(c_i)$.

*Bước 2. Với $K$ đại số, phép chiếu là đóng.* Lại cho $X = \operatorname{Spec} A$. Vành $A \otimes_k K$ là nguyên trên $A$, vì nó được sinh bởi các phần tử $1 \otimes b$, $b \in K$. Với một iđêan $J$ của nó có nghịch ảnh $I$ trong $A$, vành $(A \otimes_k K)/J$ là nguyên trên $A/I$. Theo @thm:intx-lying-over ảnh của $V(J)$ là $V(I)$.

*Bước 3. Lược đồ $X_{\overline{k}}$ là liên thông.* Nó khác rỗng. Giả sử $X_{\overline{k}} = U \cup V$ với các tập mở rời nhau khác rỗng. Cả hai cũng đều đóng. Vậy các ảnh của chúng trong $X$ là mở, đóng và khác rỗng. Vì $X$ là liên thông, cả hai ảnh đều là $X$. Vậy $U$ và $V$ đều có một điểm trên $x_0$. Nhưng theo @prop:fpr-points các điểm trên $x_0$ là các điểm của $\operatorname{Spec}(k \otimes_k \overline{k})$, tức là chỉ có một điểm. Đây là một mâu thuẫn.

*Bước 4. Mọi trường khác.* Cho $K$ là một trường mở rộng của $k$. Như trong chứng minh của @prop:fpr-geometric-test có một trường $L$ chứa $\overline{k}$ và $K$, và $X_L \to X_K$ là toàn ánh. Ảnh của một không gian liên thông là liên thông. Vậy chỉ cần chứng tỏ $X_L = (X_{\overline{k}})_L$ là liên thông. Đặt $Y = X_{\overline{k}}$, và cho $Y_L = U \cup V$ với các tập mở rời nhau. Các điểm của $Y_L$ trên $y \in Y$ là các điểm của $\operatorname{Spec}(\kappa(y) \otimes_{\overline{k}} L)$. Theo @lem:fpr-domain vành này là một miền nguyên, nên tập các điểm này là bất khả quy. Do đó nó nằm trong $U$ hoặc trong $V$. Vậy các ảnh của $U$ và $V$ trong $Y$ là rời nhau. Chúng là mở theo Bước 1, bước này đúng trên mỗi trường, và chúng phủ $Y$. Vì $Y$ là liên thông, một trong hai ảnh là rỗng. Vậy $U$ hoặc $V$ là rỗng. Bước này không dùng $x_0$. Nó cho thấy rằng một lược đồ $X$ có $X_{\overline{k}}$ liên thông là liên thông hình học.
:::

::: solution exr:fpr-circle-line
1. Cho $\mathbb{P}^1_{\mathbb{Q}}$ có các mảnh $\operatorname{Spec}\mathbb{Q}[t]$ và $\operatorname{Spec}\mathbb{Q}[w]$ với $w = t^{-1}$. Điểm $P = (t^2 + 1)$ của mảnh thứ nhất có trường thặng dư $\mathbb{Q}(i)$. Trong mảnh thứ hai nó là $(w^2 + 1)$. Vậy nó là một điểm đóng của $\mathbb{P}^1_{\mathbb{Q}}$, và $U = \mathbb{P}^1_{\mathbb{Q}} \setminus \{P\}$ có các mảnh $D(1 + t^2)$ và $D(1 + w^2)$. Các cặp hàm
   $$ \Big( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \Big) , \qquad \Big( \frac{w^2 - 1}{w^2 + 1}, \frac{2w}{w^2 + 1} \Big) $$
   thỏa mãn phương trình của $C$ và trùng nhau khi $w = t^{-1}$. Vậy chúng cho một cấu xạ $\psi : U \to C$.

   Các tập mở $C_{1 + x}$ và $C_{1 - x}$ phủ $C$, vì $(1 + x) + (1 - x) = 2$ là khả nghịch. Trên mảnh thứ nhất $1 + x = 2/(1 + t^2)$ là khả nghịch. Trên mảnh thứ hai $1 + x = 2w^2/(1 + w^2)$ khả nghịch khi và chỉ khi $w \ne 0$. Vậy $\psi^{-1}(C_{1 + x}) = D(1 + t^2)$. Thu hẹp $D(1 + t^2) \to C_{1 + x}$ có ánh xạ ngược $t = y/(1 + x)$. Thật vậy, trên $C_{1 + x}$ ta có $1 + t^2 = ((1 + x)^2 + y^2)/(1 + x)^2 = 2/(1 + x)$, một phần tử khả nghịch. Khi đó $1 - t^2 = 2x/(1 + x)$, và hai công thức cho lại $x$ và $y$. Theo chiều kia, $y/(1 + x) = t$. Nhờ phép đối xứng $x \mapsto -x$, $t \mapsto w$, thu hẹp $D(1 + w^2) \to C_{1 - x}$ là một đẳng cấu với ánh xạ ngược $w = y/(1 - x)$. Vậy $\psi$ là một đẳng cấu.
2. Gọi $A$ là vành của $C$ và đặt $F = \mathbb{Q}(i)$. Với $u = x + iy$ và $x - iy = u^{-1}$ ta có $A \otimes_{\mathbb{Q}} F = F[u, u^{-1}]$. Vậy $C_F$ là lược đồ con mở $\mathbb{A}^1_F \setminus \{0\}$ của đường thẳng.

   Các phần tử khả nghịch của $F[u, u^{-1}]$ là các $cu^n$ với $c \in F^\times$ và $n \in \mathbb{Z}$. Phép liên hợp của $F$ tác động trên $A \otimes_{\mathbb{Q}} F$. Nó cố định các phần tử của $A$, và nó gửi $u$ đến $u^{-1}$. Vậy một phần tử khả nghịch $cu^n$ của $A$ thỏa mãn $cu^n = \bar c u^{-n}$, nên $n = 0$ và $c \in \mathbb{Q}$. Do đó $A^\times = \mathbb{Q}^\times$. Một lược đồ con mở khác rỗng của $\mathbb{A}^1_{\mathbb{Q}}$ không phải là cả đường thẳng là $D(F_1)$ với một đa thức $F_1$ có bậc dương, và nó có phần tử khả nghịch $F_1 \notin \mathbb{Q}$. Vậy $C$ không đẳng cấu với nó. Nếu $C$ đẳng cấu với $\mathbb{A}^1_{\mathbb{Q}}$ như các lược đồ thì $A \cong \mathbb{Q}[t]$, và đây là một đẳng cấu của các $\mathbb{Q}$-đại số. Vậy $F[u, u^{-1}] \cong F[t]$. Điều này sai, vì các phần tử khả nghịch của $F[t]$ là các phần tử của $F^\times$.
:::

::: solution exr:fpr-thickenings
Một lược đồ con đóng của $\mathbb{A}^1_k$ được cho bởi một iđêan $I$ của $k[x]$. Cấu xạ $g$ phân tích qua nó khi và chỉ khi $I$ có ảnh bằng $0$ trong mỗi $k[x]/(x^n)$. Vậy $I \subseteq \bigcap_n (x^n) = 0$, và lược đồ con đóng là $\mathbb{A}^1_k$. Mọi điểm của $T$ được gửi đến điểm $0$, một điểm đóng. Vậy bao đóng của $g(T)$ là $\{0\}$.

Lược đồ $T$ là hợp của vô hạn tập mở khác rỗng rời nhau, nên $g$ không tựa compact. Các hạt nhân không trùng nhau trên các tập nhỏ hơn. Với $U = \mathbb{A}^1_k$ ta có $I_U = 0$. Với $U_x = D(x)$ nghịch ảnh là rỗng, và $I_{U_x} = k[x, x^{-1}]$. Bước không còn đúng là “$f'^ma' = 0$ với một $m$ nào đó”: với $f = x$ và $a = 1$, không có lũy thừa nào của $x$ bằng $0$ trên $T$.
:::

::: solution exr:fpr-field-dimension
*Các trường siêu việt thuần túy.* Gọi $M$ và $N$ là các cơ sở siêu việt của $K$ và $L$ trên $k$, với $m$ và $n$ phần tử. Đặt $K' = k(M)$ và $L' = k(N)$. Khi đó $K \otimes_k L$ được sinh bởi các phần tử đại số trên $K'$ và $L'$, nên nó là nguyên trên $K' \otimes_k L'$. Đồng cấu $K' \otimes_k L' \to K \otimes_k L$ là đơn ánh, vì ta có thể đi từ $K'$ đến $K$ và từ $L'$ đến $L$ trên trường $k$. Theo @cor:intx-dimension cả hai vành có cùng số chiều. Vậy ta cho $K = k(M)$ và $L = k(N)$. Khi đó $K \otimes_k L$ là vành các phân thức của vành đa thức $k[M, N]$ với các mẫu số $g h$, $0 \ne g \in k[M]$, $0 \ne h \in k[N]$.

*Cận trên.* Vành này là một vành các phân thức của $L[M]$. Nếu $m$ hữu hạn thì $\dim L[M] = m$ (@thm:kpit-polynomial), và một vành các phân thức có số chiều nhiều nhất bằng số này. Vậy $\dim(K \otimes_k L) \le m$. Tương tự, số chiều nhiều nhất là $n$.

*Cận dưới.* Cho $r$ là một số hữu hạn với $r \le m$ và $r \le n$. Lấy các phần tử khác nhau $s_1, \dots, s_r \in M$ và $t_1, \dots, t_r \in N$. Với $0 \le i \le r$ đặt $\mathfrak{p}_i = (s_1 - t_1, \dots, s_i - t_i) \subseteq k[M, N]$. Vành thương theo $\mathfrak{p}_i$ là vành đa thức với các biến $M$ và $N \setminus \{t_1, \dots, t_i\}$. Vậy $\mathfrak{p}_i$ là nguyên tố. Các phần tử của $M$ được gửi đến các biến khác nhau, và các phần tử của $N$ cũng vậy. Do đó các ánh xạ từ $k[M]$ và $k[N]$ đến vành thương, một miền nguyên, đều là đơn ánh, và $\mathfrak{p}_i$ không chứa tích $gh$ nào của các phần tử khác không. Vậy $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r$ cho một xích các iđêan nguyên tố trong $K \otimes_k L$. Các bao hàm là thực sự, vì $s_{i + 1} - t_{i + 1} \notin \mathfrak{p}_i$. Vậy số chiều ít nhất là $r$.

Hai cận cho $\min(m, n)$. Với $K = k(x)$ và $L = k(y)$ số chiều là $1$. Xích $(0) \subset (x - y)$ gồm các điểm tổng quát của mặt phẳng và của đường chéo, cả hai đều nằm trên $(\eta, \eta)$. Mặt phẳng có số chiều $2$, nhưng các điểm đóng của nó không nằm trên cặp này.
:::

::: solution exr:fpr-frequencies
Có $167$ số nguyên tố như vậy. Phép thử `TestFrequencies` tìm được $25$ số nguyên tố với ba điểm, $87$ số với một điểm bậc $1$ và một điểm bậc $2$, và $55$ số với một điểm bậc $3$. Các tần số là khoảng $0.150$, $0.521$ và $0.329$. Trong $S_3$ có $1$ phần tử đơn vị, $3$ chuyển vị và $2$ chu trình độ dài $3$. Các tỷ lệ là $1/6$, $1/2$ và $1/3$. Một định lý của Chebotarev nói rằng các tần số tiến đến các tỷ lệ này. Các số nguyên tố đầu tiên với ba điểm là $59$, $101$, $167$ và $173$.
:::

::: solution exr:fpr-lean
Hàm tử `Spec` biến hình vuông đối tích thớ của các vành thành một hình vuông tích thớ của các lược đồ.

```lean
import Mathlib.AlgebraicGeometry.Pullbacks

open CategoryTheory AlgebraicGeometry TensorProduct

universe u

example (R A B : Type u) [CommRing R] [CommRing A] [CommRing B]
    [Algebra R A] [Algebra R B] :
    IsPullback
      (Spec.map (CommRingCat.ofHom
        (Algebra.TensorProduct.includeLeftRingHom : A →+* A ⊗[R] B)))
      (Spec.map (CommRingCat.ofHom
        (Algebra.TensorProduct.includeRight : B →ₐ[R] A ⊗[R] B).toRingHom))
      (Spec.map (CommRingCat.ofHom (algebraMap R A)))
      (Spec.map (CommRingCat.ofHom (algebraMap R B))) :=
  isPullback_SpecMap_of_isPushout _ _ _ _ (CommRingCat.isPushout_tensorProduct R A B)
```
:::
