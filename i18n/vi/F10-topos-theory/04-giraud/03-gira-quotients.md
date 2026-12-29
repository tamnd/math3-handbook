---
title: "Các quan hệ tương đương và các thương"
source: content/F10-topos-theory/04-giraud/03-gira-quotients.md
source_hash: "300849a0"
translator: agent
reviewed_by: ""
---

Trong các tập hợp, mỗi toàn ánh $q \colon X \to Q$ là thương của $X$ theo quan hệ “cùng ảnh”, và mỗi quan hệ tương đương trên $X$ là quan hệ “cùng lớp” của ánh xạ thương của nó. Mục này phát biểu cả hai sự kiện bằng các ánh xạ thay cho các phần tử, và chứng minh chúng cho các bó.

## Cặp hạt nhân và quan hệ tương đương

::: definition def:gira-equivalence-relation (Các quan hệ tương đương và các thương của chúng) {lean="none: Mathlib có các toàn cấu hữu hiệu dưới tên CategoryTheory.EffectiveEpi, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn, và cho $X$ là một vật của $\mathcal{E}$.

1. **Cặp hạt nhân** của một ánh xạ $f \colon X \to Y$ là tích thớ $X \times_Y X$ của $f$ với chính nó, cùng hai phép chiếu $k_1, k_2 \colon X \times_Y X \to X$ của nó.
2. Một **quan hệ tương đương nội tại** trên $X$ là một cặp ánh xạ $r_1, r_2 \colon R \to X$ có hai tính chất. Ánh xạ $(r_1, r_2) \colon R \to X \times X$ là một đơn cấu. Với mỗi vật $T$, tập $\{ (r_1 u, r_2 u) : u \colon T \to R \}$ là một quan hệ tương đương trên tập $\mathcal{E}(T, X)$.
3. Một quan hệ tương đương nội tại là một **quan hệ tương đương hữu hiệu** (effective equivalence relation) nếu nó có một bộ đối cân bằng $q \colon X \to Q$ và $(R, r_1, r_2)$ là một cặp hạt nhân của $q$.
4. Một ánh xạ $q \colon X \to Q$ là một **toàn cấu hữu hiệu** nếu nó là một bộ đối cân bằng của cặp hạt nhân của nó.
:::

Vì $(r_1, r_2)$ là một đơn cấu, $u \mapsto (r_1 u, r_2 u)$ là đơn ánh. Vậy các ánh xạ $T \to R$ là một quan hệ trên các ánh xạ $T \to X$, và phần 2 đòi hỏi quan hệ này là một quan hệ tương đương với mỗi $T$. Một cặp hạt nhân là một quan hệ tương đương nội tại. Một ánh xạ $T \to X \times_Y X$ là một cặp ánh xạ $u, v \colon T \to X$ sao cho $f u = f v$, và “cùng hợp thành với $f$” là một quan hệ tương đương. Mỗi toàn cấu hữu hiệu là một toàn cấu, vì một bộ đối cân bằng là một toàn cấu.

Trong $\mathsf{Set}$, một quan hệ tương đương nội tại là một quan hệ tương đương $R \subseteq X \times X$; để thấy điều này, lấy $T = 1$. Ánh xạ thương $q \colon X \to X/R$ của nó có cặp hạt nhân là $R$, nên $R$ là hữu hiệu. Mỗi toàn ánh là thương theo cặp hạt nhân của nó, nên nó là một toàn cấu hữu hiệu. @fig:gira-kernel-pair cho thấy cặp hạt nhân của một toàn ánh giữa các tập hữu hạn.

::: figure fig:gira-kernel-pair {fig=f10-gira-kernel-pair width=0.85}
(a) Một toàn ánh $f$ từ sáu điểm lên ba điểm, với các thớ có cỡ $3$, $2$ và $1$. (b) Cặp hạt nhân dưới dạng một tập con của lưới $6 \times 6$ là $X \times X$: một khối vuông cho mỗi thớ, với $9 + 4 + 1 = 14$ điểm. Chương trình tính cặp hạt nhân và kiểm tra rằng nó là một quan hệ tương đương có các lớp là các thớ.
:::

Với các tiền bó, ta thử với $T = \mathsf{y}(c)$. Theo bổ đề Yoneda (@thm:yon-lemma), một tiền bó con $R \subseteq X \times X$ là một quan hệ tương đương nội tại khi và chỉ khi mỗi $R(c)$ là một quan hệ tương đương trên $X(c)$.

## Một quan hệ trong các không gian không hữu hiệu

::: example ex:gira-rationals (Các số hữu tỉ tác động trên đường thẳng)
Trong $\mathsf{Top}$, cho $\mathbb{Q}_d$ là tập các số hữu tỉ với tôpô rời rạc. Cho $R = \mathbb{R} \times \mathbb{Q}_d$ với $r_1(x, s) = x$ và $r_2(x, s) = x + s$. Ánh xạ $(r_1, r_2)$ là liên tục và đơn ánh, nên nó là một đơn cấu trong $\mathsf{Top}$. Một ánh xạ $T \to R$ là một cặp ánh xạ $g \colon T \to \mathbb{R}$ và $s \colon T \to \mathbb{Q}_d$, và $s$ liên tục khi và chỉ khi nó hằng địa phương. Vậy quan hệ trên $\mathsf{Top}(T, \mathbb{R})$ ghép $g$ với $h$ khi $h - g$ là hằng địa phương và nhận giá trị hữu tỉ. Đây là một quan hệ tương đương, nên $R$ là một quan hệ tương đương nội tại.

Bộ đối cân bằng của nó là tập $\mathbb{R}/\mathbb{Q}$ các lớp $x + \mathbb{Q}$, với tôpô thương. Mỗi lớp là trù mật, như @fig:gira-irrational cho thấy. Cho $U \subseteq \mathbb{R}$ là một tập mở khác rỗng và là một hợp của các lớp. Khi đó $U$ chứa một khoảng, và mỗi lớp gặp khoảng ấy. Vậy $U = \mathbb{R}$, và tôpô thương là tôpô thô.

Cặp hạt nhân của $q \colon \mathbb{R} \to \mathbb{R}/\mathbb{Q}$ là tập $K$ các cặp $(x, y)$ sao cho $y - x \in \mathbb{Q}$, với tôpô của một không gian con của $\mathbb{R} \times \mathbb{R}$. Ánh xạ $(r_1, r_2) \colon R \to K$ là một song ánh liên tục, nhưng không phải là một phép đồng phôi. Tập $\mathbb{R} \times \{0\}$ là mở trong $R$, và ảnh của nó là đường chéo của $K$. Mỗi lân cận của $(0, 0)$ trong $K$ chứa các điểm $(x, x + s)$ với $s \neq 0$, nên đường chéo không mở trong $K$. Vậy $R$ không hữu hiệu.
:::

::: figure fig:gira-irrational {fig=f10-gira-irrational width=0.95}
Đường thẳng từ $0$ đến $2$ với các điểm của hai lớp của $\mathbb{R}/\mathbb{Q}$. Lớp của $0$ được biểu diễn bởi các số hữu tỉ có mẫu số không quá $12$. Lớp của $\sqrt{2}$ được đánh dấu và được biểu diễn bởi các điểm $\sqrt{2} + s$ với cùng các số hữu tỉ $s$ ấy. Cả hai lớp đều gặp mỗi khoảng của đường thẳng. Chương trình kiểm tra rằng mỗi khoảng trong tám khoảng có độ dài $1/4$ của $[0, 2]$ chứa các điểm của cả hai lớp.
:::

## Các bó là khớp

::: theorem thm:gira-exactness (Các thương của các bó) {lean="none: Mathlib có các sự kiện liên quan về các toàn cấu hữu hiệu trong thư mục Sites/Coherent, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site.

1. Mỗi quan hệ tương đương nội tại trong $\mathsf{Sh}(\mathcal{C}, J)$ là hữu hiệu.
2. Mỗi toàn cấu giữa các bó là một toàn cấu hữu hiệu.
3. Kéo lùi của một toàn cấu giữa các bó theo một ánh xạ bất kỳ giữa các bó là một toàn cấu, nên nó là một toàn cấu hữu hiệu.
:::

::: proof
1. Cho $r_1, r_2 \colon R \to F$ là một quan hệ tương đương nội tại. Theo @thm:shfs-epi đơn cấu $(r_1, r_2)$ là đơn ánh tại mỗi giai đoạn, nên ta có thể lấy $R$ là một bó con của $F \times F$. Các ánh xạ $\mathbf{a} \mathsf{y}(c) \to F$ tương ứng với các phần tử của $F(c)$, theo bổ đề Yoneda và phép liên hợp của @thm:shfs-sheafification. Với $T = \mathbf{a} \mathsf{y}(c)$, phần 2 của @def:gira-equivalence-relation nói rằng $R(c)$ là một quan hệ tương đương trên $F(c)$.

   Cho $P(c) = F(c)/R(c)$, với phép hạn chế các lớp. Nó được định nghĩa tốt, vì $R$ là một tiền bó con. Ánh xạ $p \colon F \to P$ là một bộ đối cân bằng của $r_1$ và $r_2$ trong $\mathsf{PSh}(\mathcal{C})$, vì các đối giới hạn của tiền bó được lập tại mỗi giai đoạn. Theo phần 2 của @prop:shfs-limits-colimits, $q = \eta p \colon F \to \mathbf{a} P$ là một bộ đối cân bằng trong các bó.

   Bây giờ ta tìm cặp hạt nhân của $q$. Cho $x, x' \in F(c)$. Theo @lem:shfs-unit-local, $\eta p(x) = \eta p(x')$ kéo theo $p(x)$ và $p(x')$ trùng nhau trên một sàng phủ. Ngược lại, nếu chúng trùng nhau như vậy, thì $\eta p(x)$ và $\eta p(x')$ cũng thế, và khi đó hai phần tử này bằng nhau vì $\mathbf{a} P$ là tách. Vậy $q(x) = q(x')$ khi và chỉ khi sàng $\{ f \colon (x \cdot f, x' \cdot f) \in R \}$ phủ $c$. Bó con $R$ của $F \times F$ là đóng theo @lem:shfs-closed-sub, nên điều này đúng khi và chỉ khi $(x, x') \in R(c)$. Các tích thớ của bó được lập tại mỗi giai đoạn (@prop:shfs-limits-colimits), nên cặp hạt nhân của $q$ là $R$.

2. Cho $\varphi \colon F \to G$ là một toàn cấu. Cặp hạt nhân $K$ của nó là bó con gồm các cặp $(x, x')$ sao cho $\varphi(x) = \varphi(x')$. Theo chứng minh của phần 1, bộ đối cân bằng của nó là $\eta p \colon F \to \mathbf{a}(F/K)$. Tiền bó $F/K$ đẳng cấu với ảnh $\varphi(F) \subseteq G$ tại mỗi giai đoạn, và $\varphi$ là $p$ theo sau bởi phép bao hàm $i \colon \varphi(F) \to G$. Phép bao hàm này là đơn ánh, và nó là toàn ánh địa phương vì $\varphi$ là toàn ánh địa phương (@thm:shfs-epi). Theo @prop:shfs-local-iso, $\mathbf{a} i$ là một đẳng cấu. Vậy ánh xạ $\mathbf{a}(\varphi(F)) \to G$ cảm sinh bởi $i$ là một đẳng cấu, và $\varphi$ là bộ đối cân bằng $\eta p$ theo sau bởi ánh xạ ấy. Do đó $\varphi$ là một bộ đối cân bằng của $K$.

3. Cho $\varphi \colon F \to G$ là một toàn cấu, cho $u \colon H \to G$ là một ánh xạ, và cho $\pi \colon H \times_G F \to H$ là phép chiếu. Cho $z \in H(c)$. Sàng $S$ gồm các $f$ sao cho $u(z) \cdot f \in \varphi(F)$ phủ $c$, vì $\varphi$ là toàn ánh địa phương. Với $f \in S$, viết $u(z) \cdot f = \varphi(x)$. Khi đó $(z \cdot f, x)$ nằm trong tích thớ, mà tích thớ được lập tại mỗi giai đoạn, nên $z \cdot f$ nằm trong ảnh của $\pi$. Vậy $\pi$ là toàn ánh địa phương, nên nó là một toàn cấu theo @thm:shfs-epi, và là một toàn cấu hữu hiệu theo phần 2.
:::

## Các ảnh

Trong các tập hợp, mỗi ánh xạ là một toàn ánh lên ảnh của nó theo sau bởi một phép bao hàm. Điều tương tự đúng dưới các điều kiện của @thm:gira-exactness, mà không cần phần tử.

::: lemma lem:gira-image (Các ảnh) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn, trong đó mỗi quan hệ tương đương nội tại là hữu hiệu và kéo lùi của một toàn cấu là một toàn cấu.

1. Mỗi ánh xạ $f \colon X \to Y$ có dạng $f = m q$ với $q$ là một toàn cấu hữu hiệu và $m$ là một đơn cấu.
2. Cho $e \colon A \to B$ là một toàn cấu hữu hiệu và $m \colon C \to D$ là một đơn cấu, sao cho $m u = v e$ với các ánh xạ $u \colon A \to C$ và $v \colon B \to D$. Khi đó có đúng một $d \colon B \to C$ sao cho $d e = u$ và $m d = v$.
3. Đơn cấu $m$ của phần 1 là vật con nhỏ nhất của $Y$ mà $f$ phân tích qua. Nếu $\mathcal{E}$ thỏa mãn (G4) dưới đây, thì một ánh xạ vừa là đơn cấu vừa là toàn cấu là một đẳng cấu.
:::

::: proof
1. Cho $k_1, k_2$ là cặp hạt nhân của $f$. Nó là một quan hệ tương đương nội tại, nên nó có một bộ đối cân bằng $q \colon X \to I$, và nó là cặp hạt nhân của $q$. Vì $f k_1 = f k_2$, ta được $f = m q$ với một $m \colon I \to Y$. Cho $p_1, p_2 \colon I \times_Y I \to I$ là cặp hạt nhân của $m$. Ánh xạ $q \times q \colon X \times_Y X \to I \times_Y I$ là hợp thành của $q \times 1 \colon X \times_Y X \to I \times_Y X$ và $1 \times q \colon I \times_Y X \to I \times_Y I$. Theo @prop:lim-pasting, mỗi ánh xạ trong hai ánh xạ này là một kéo lùi của $q$, nên mỗi ánh xạ là một toàn cấu, và $q \times q$ cũng vậy. Bây giờ $p_1 (q \times q) = q k_1 = q k_2 = p_2 (q \times q)$. Vậy $p_1 = p_2$, và $m$ là một đơn cấu. Ánh xạ $q$ là một toàn cấu hữu hiệu, vì nó là một bộ đối cân bằng của cặp hạt nhân $k_1, k_2$ của nó.

2. Cho $k_1, k_2$ là cặp hạt nhân của $e$. Khi đó $m u k_1 = v e k_1 = v e k_2 = m u k_2$, nên $u k_1 = u k_2$, vì $m$ là một đơn cấu. Vì $e$ là một bộ đối cân bằng của $k_1$ và $k_2$, có đúng một $d$ sao cho $d e = u$. Khi đó $m d e = m u = v e$, nên $m d = v$, vì $e$ là một toàn cấu.

3. Cho $f = n g$ với một đơn cấu $n$. Áp dụng phần 2 cho $n g = m q$, với $e = q$. Nó cho $d$ sao cho $n d = m$, nên $[m] \le [n]$ trong $\operatorname{Sub}(Y)$ (@def:aft-subobject). Bây giờ cho $f$ vừa là đơn cấu vừa là toàn cấu, và cho (G4) đúng. Khi đó $f$ là một bộ đối cân bằng của cặp hạt nhân của nó. Cặp hạt nhân của một đơn cấu là cặp $1_X, 1_X$, và bộ đối cân bằng của cặp này là $1_X$. Vậy $f$ là một đẳng cấu.
:::

Ta gọi $m$ là *ảnh* của $f$. Trong các bó, nó là bao đóng của ảnh tại mỗi giai đoạn, như trong @prop:shfs-subsheaves.

## Hai cung trên một đường tròn

Cho $X = S^1$ trong $\mathbb{C}$. Với tập mở $U \subseteq X$, cho $F(U)$ là tập các ánh xạ liên tục $s \colon U \to S^1$ sao cho $s(z)^2 = z$. Đây là bó các lát cắt của phủ kép $w \mapsto w^2$ của đường tròn. Trên $\mathsf{Open}(X)$ mỗi tiền bó biểu diễn được $\mathsf{y}(U)$ là một bó, vì $V \le U$ là một tính chất của $V$ đúng trên một hợp khi nó đúng trên mỗi thành viên.

::: example ex:gira-double-cover (Một phủ kép như một thương)
Cho $U_1 = X \setminus \{-1\}$ và $U_2 = X \setminus \{1\}$. Trên $U_1$ viết $z = e^{it}$ với $t \in (-\pi, \pi)$, và trên $U_2$ với $t \in (0, 2 \pi)$. Mỗi $U_i$ có hai lát cắt $s_i^{\pm}(e^{it}) = \pm e^{it/2}$ của $F$. Phần giao $U_1 \cap U_2$ là hợp của nửa trên $V_+$ và nửa dưới $V_-$. Trên $V_+$ hai giá trị của $t$ trùng nhau, nên $s_1^+ = s_2^+$. Trên $V_-$ giá trị của $t$ trên $U_2$ lớn hơn giá trị trên $U_1$ đúng $2\pi$, và $e^{i \pi} = -1$. Vậy $s_2^+ = s_1^-$ trên $V_-$.

Bốn lát cắt cho một ánh xạ $\sigma \colon A = \mathsf{y}(U_1) \sqcup \mathsf{y}(U_1) \sqcup \mathsf{y}(U_2) \sqcup \mathsf{y}(U_2) \to F$. Mỗi lát cắt của $F$ trên một tập mở $V$ là $\pm e^{it/2}$ gần mỗi điểm của $V$ trong một trong hai bản đồ, nên $\sigma$ là toàn ánh địa phương. Nó là một toàn cấu theo @thm:shfs-epi, nên $F$ là bộ đối cân bằng của cặp hạt nhân của $\sigma$ theo @thm:gira-exactness. Theo @lem:gira-sum-pullback, cặp hạt nhân là một tổng trên mười sáu cặp hạng tử. Phần ứng với hai lát cắt $s$ và $s'$ là bó $\mathsf{y}(W)$, với $W$ là tập mở mà trên đó $s = s'$. Vậy $F$ là hai bản sao của mỗi cung, được dán với cùng bản sao trên $V_+$ và với hai bản sao đổi chỗ trên $V_-$ (@fig:gira-descent).

Phép dán này không có lát cắt toàn cục nào. Một lát cắt trên $X$ là $s_1^{\varepsilon}$ trên $U_1$ và $s_2^{\delta}$ trên $U_2$. Khi đó $\varepsilon = \delta$ do $V_+$, và $\varepsilon = -\delta$ do $V_-$. Nếu ta cũng dán cùng các bản sao trên $V_-$, thì thương là $1 \sqcup 1$, với hai lát cắt trên $X$.
:::

::: figure fig:gira-descent {fig=f10-gira-descent width=0.95}
(a) Đường tròn với hai cung $U_1$ và $U_2$, vẽ tách nhau, và phần giao $V_+ \cup V_-$ của chúng. (b) Hai bản sao của mỗi cung, nối với cùng bản sao trên $V_+$ và với hai bản sao đổi chỗ trên $V_-$. Chương trình tính bốn lát cắt $\pm e^{it/2}$ và kiểm tra tại các điểm mẫu rằng chúng trùng nhau như hình vẽ trên $V_+$ và trên $V_-$.
:::

Ví dụ này là một trường hợp của *phép hạ xuống*. Cho $q \colon A \to B$ là một toàn ánh giữa các tập hợp với cặp hạt nhân $K$. Một tập $Z$ trên $B$ cho tập $A \times_B Z$ trên $A$. Hai kéo lùi của nó về $K$ đều là $K \times_B Z$, nên chúng đi kèm một song ánh giữa chúng, và song ánh này tương thích trên các bộ ba của $A \times_B A \times_B A$. Ngược lại, một tập trên $A$ với một song ánh tương thích như vậy là kéo lùi của đúng một tập trên $B$, sai khác một đẳng cấu. Vậy một tập trên một thương là một tập trên phủ cùng với dữ liệu dán. Trong một topos Grothendieck điều tương tự đúng cho mỗi toàn cấu. Lý do là các quan hệ tương đương là hữu hiệu và các thương của chúng ổn định qua kéo lùi. Ở đây ta không chứng minh điều này. Tập G13 phát triển phép hạ xuống cho các môđun.

## Bốn điều kiện

Các sự kiện cho đến đây nói rằng một phạm trù các bó là nhỏ địa phương và thỏa mãn bốn điều kiện sau.

- (G1) $\mathcal{E}$ có các giới hạn hữu hạn.
- (G2) $\mathcal{E}$ có các đối tích nhỏ rời và ổn định (@def:gira-disjoint).
- (G3) Mỗi quan hệ tương đương nội tại trong $\mathcal{E}$ là hữu hiệu.
- (G4) Mỗi toàn cấu trong $\mathcal{E}$ là một toàn cấu hữu hiệu, và kéo lùi của một toàn cấu theo một ánh xạ bất kỳ là một toàn cấu.

Với $\mathsf{Sh}(\mathcal{C}, J)$ trong đó $\mathcal{C}$ nhỏ, (G1) đúng theo @prop:shfs-limits-colimits. Một ánh xạ giữa các bó là một họ các hàm được đánh chỉ số bởi tập các vật của $\mathcal{C}$. Vậy các ánh xạ $F \to G$ tạo thành một tập, và phạm trù là nhỏ địa phương. Các điều kiện (G2) đến (G4) là @prop:gira-sums và @thm:gira-exactness. Mỗi điều kiện là một tính chất của phạm trù, bất biến qua các tương đương phạm trù, nên mỗi topos Grothendieck là nhỏ địa phương và thỏa mãn cả bốn điều kiện. Khi có (G3) và (G4), thương của một quan hệ tương đương vẫn là một thương sau một phép kéo lùi. Ánh xạ thương của nó là một toàn cấu, nên kéo lùi của nó là một toàn cấu, và là một toàn cấu hữu hiệu.

::: check chk:gira-quotients
1. Tìm cặp hạt nhân của ánh xạ $\{1, 2, 3\} \to \{a, b\}$ với $1, 2 \mapsto a$ và $3 \mapsto b$, dưới dạng một tập các cặp.
2. Trong $\mathsf{Set}$, quan hệ $\{ (x, y) : x \le y \}$ trên $\{1, 2\}$ có phải là một quan hệ tương đương nội tại không?
3. Trong @ex:gira-rationals, thay $\mathbb{Q}_d$ bởi $\mathbb{Z}_d$. Quan hệ mới có hữu hiệu không? Dùng đường tròn $\mathbb{R}/\mathbb{Z}$.
4. Trong @ex:gira-double-cover, tập mở $W$ nào ứng với cặp $(s_1^+, s_2^-)$?
:::
