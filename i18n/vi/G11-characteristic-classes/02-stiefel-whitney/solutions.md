---
title: "Lời giải"
source: content/G11-characteristic-classes/02-stiefel-whitney/solutions.md
source_hash: "f564136e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:swhc-opening

1. Không dọc theo vòng nào. Lát cắt $x \mapsto (x, 1)$ mang vectơ đơn vị $1$ đi quanh mỗi vòng, và vectơ quay về là $1$.
2. Không. Vectơ đổi dấu một lần sau mỗi vòng quay, nên sau hai vòng nó trở về vị trí ban đầu. Trong $\mathbb{Z}/2$, đây là tổng $1 + 1 = 0$.
3. Quy tắc cho $w(M \oplus M) = (1 + u)^2 = 1 + 2u + u^2 = 1$, vì $2u = 0$ và $u^2 \in H^2(S^1) = 0$. Một phân thớ tầm thường có $w = 1$, nên câu trả lời khớp.
:::

::: answer chk:swhc-leray-hirsch

1. Lấy $c_1 = 1$ và $c_2 = \mathrm{pr}_2^* \sigma$, trong đó $\sigma$ sinh ra $H^1(S^1; \mathbb{Z})$. Trên mỗi thớ $\{ b \} \times S^1$, chúng thu hẹp thành $1$ và $\sigma$, một cơ sở của $H^*(S^1; \mathbb{Z})$. Định lý cho $H^1(E; \mathbb{Z}) \cong H^1(S^1; \mathbb{Z}) \oplus H^0(S^1; \mathbb{Z}) = \mathbb{Z}^2$, với cơ sở $\mathrm{pr}_1^* \sigma$ và $c_2$. Tương tự, $H^2(E; \mathbb{Z}) \cong \mathbb{Z}$.
2. Không gian $E$ liên thông đường. Thật vậy, mỗi điểm $(z, v)$ di chuyển được bên trong thớ của nó đến một vectơ đơn vị, và các vectơ đơn vị của dải tạo thành một đường tròn. Vậy $H^0(E; \mathbb{Z}/2)$ chỉ chứa các hằng $0$ và $1$, và chúng thu hẹp thành các hằng trên thớ. Định lý cần hai lớp thu hẹp thành một cơ sở của $H^0$ của thớ, là không gian có số chiều $2$. Ở đây không có các lớp như thế, nên giả thiết không thỏa mãn, và định lý không nói gì.
3. Ở bước 2. Ở đó đối đồng điều của một hợp rời là một tích, và chứng minh dùng việc tích các môđun giao hoán với tổng theo $j$. Nói chung, một tích không giao hoán với một tổng vô hạn.
:::

::: answer chk:swhc-classes

1. Mỗi thớ của $\varepsilon^k = X \times \mathbb{R}^k$ là $\mathbb{R}^k$, nên $P(\varepsilon^k) = X \times \mathbb{R}P^{k-1}$, và $\ell_E$ là phân thớ kéo lùi của phân thớ tự nhiên theo phép chiếu thứ hai. Vậy $x_E = \mathrm{pr}_2^* \alpha$, và $x_E^k = \mathrm{pr}_2^* \alpha^k = 0$. Vì $w_i(\varepsilon^k) = 0$ với $i \geq 1$, hệ thức là $x_E^k = 0$.
2. Theo công thức Whitney và @ex:swhc-mobius, $w = (1 + \alpha)^3 = 1 + 3 \alpha + 3 \alpha^2 + \alpha^3 = 1 + \alpha + \alpha^2$, vì $\alpha^3 = 0$ trong $H^*(\mathbb{R}P^2)$.
3. Tích tương đối của @eq:cup-relative cần các tập con $A$ và $B$ mở, và các giá trị của nó nằm trong $H^*(P, A \cup B)$. Chứng minh cần nhóm này bằng $0$, nên nó cần $A \cup B = P$. Các tập đóng $P(E)$ và $P(F)$ không phủ $P$: một đường thẳng qua $(e, f)$ với $e \neq 0$ và $f \neq 0$ không nằm trong tập nào. Các tập mở $U_1$ và $U_2$ phủ $P$, và chúng co biến dạng về $P(E)$ và $P(F)$.
:::

::: answer chk:swhc-splitting

1. Các đơn thức $x_1^{m_1} x_2^{m_2}$ với $m_1 \leq 1$ và $m_2 \leq 0$ là $1$ và $x_1$. Một cờ $(L_1, L_2)$ trong $\mathbb{R}^2$ có $L_2 = L_1^\perp$, nên $\operatorname{Fl}(\mathbb{R}^2) \cong \mathbb{R}P^1$, một đường tròn. Điều này khớp với cơ sở $1, \alpha$ của $H^*(S^1)$.
2. Ta có $t_1^2 + t_2^2 + t_3^2 = e_1^2 - 2 e_2$, vì $e_1^2 = \sum_i t_i^2 + 2 \sum_{i < j} t_i t_j$.
3. Đặt $\gamma = \gamma^1_n$. Cách thứ nhất: mêtric cho $\gamma \otimes \gamma \cong \gamma^* \otimes \gamma \cong \operatorname{Hom}(\gamma, \gamma)$, và $L \mapsto \mathrm{id}_L$ là một lát cắt không triệt tiêu. Vậy phân thớ này tầm thường, và $w = 1$. Cách thứ hai: @prop:swhc-tensor với $k = 1$ cho $w = (1 + a) + a = 1$.
:::

::: answer chk:swhc-projective

1. Các hệ số $\binom{5}{i}$ với $i = 0, \dots, 4$ là $1, 5, 10, 10, 5$, nên $w(T\mathbb{R}P^4) = (1 + a)^5 = 1 + a + a^4$. Vì $(1 + a)^8 = 1 + a^8 = 1$, ta được $\bar w(\mathbb{R}P^4) = (1 + a)^{-5} = (1 + a)^3 = 1 + a + a^2 + a^3$.
2. Mệnh đề chỉ cho một điều kiện cần: nếu có một phép nhân như thế, thì $n$ là một lũy thừa của $2$. Nó không nói gì về chiều ngược lại. Với $n = 4$, các quaternion cho một phép nhân, và đó là một phép dựng riêng.
3. Phân thớ pháp $\nu$ của $S^n$ trong $\mathbb{R}^{n+1}$ có hạng $1$, nên mệnh đề cho $\bar w_i(S^n) = 0$ với $i \geq 2$. Ta còn có nhiều hơn: $x \mapsto (x, x)$ là một lát cắt không triệt tiêu của $\nu$, nên $\nu$ tầm thường. Do đó $\bar w(S^n) = w(\nu) = 1$, và $w(TS^n) = 1$.
:::

::: answer chk:swhc-grassmannian

1. Các phân hoạch là $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$ và $2 + 2 + 1$. Các đơn thức là $w_1^5$, $w_1^3 w_2$, $w_1 w_2^2$, $w_1^2 w_3$ và $w_2 w_3$. Cả hai số đều bằng $5$, như @lem:swhc-partitions nói.
2. Ta có $g^*(w_1^2 + w_2) = (a_1 + a_2)^2 + a_1 a_2 = a_1^2 + a_1 a_2 + a_2^2$.
3. Theo @thm:swhc-grassmannian, nhóm $H^3(\operatorname{Gr}_2)$ có cơ sở $w_1^3$, $w_1 w_2$. Theo @prop:clsp-classes-yoneda, mỗi lớp đặc trưng bậc $3$ của các phân thớ hạng $2$ đến từ đúng một lớp của nhóm này. Vậy có bốn lớp: $0$, $w_1^3$, $w_1 w_2$ và $w_1^3 + w_1 w_2$.
:::

::: answer chk:swhc-low

1. Theo @prop:swhc-line-bundles, có $|H^1(T^2)| = 4$ phân thớ đường. Viết một vòng dưới dạng $(p, q) \in \mathbb{Z}^2 = \pi_1(T^2)$, với $p$ vòng quanh đường tròn thứ nhất và $q$ vòng quanh đường tròn thứ hai. Gọi $M$ là dải Möbius trên $S^1$. Phân thớ tầm thường không bị lật dọc theo vòng nào. Theo phần 2 của @lem:swhc-monodromy, $\mathrm{pr}_1^* M$ bị lật dọc theo các vòng có $p$ lẻ, và $\mathrm{pr}_2^* M$ bị lật dọc theo các vòng có $q$ lẻ. Theo phần 3, $\mathrm{pr}_1^* M \otimes \mathrm{pr}_2^* M$ bị lật dọc theo các vòng có $p + q$ lẻ.
2. Chai Klein không định hướng được, nên phân thớ $TK$ không định hướng được, và theo @prop:swhc-orientable ta có $w_1(K) \neq 0$. Công thức Whitney cho $w_1(TK \oplus TK) = 2 w_1(K) = 0$, nên $TK \oplus TK$ định hướng được.
3. Có. Ở đây $w_1(\gamma_{\mathbb{R}}) \in H^1(S^2) = 0$, nên $w(\gamma_{\mathbb{R}}) = 1 + w_2(\gamma_{\mathbb{R}})$. Tổng có $w = (1 + w_2(\gamma_{\mathbb{R}}))^2 = 1 + w_2(\gamma_{\mathbb{R}})^2 = 1$, vì $H^4(S^2) = 0$. Vậy lớp $w_2$ của nó bằng $0$, và hạng $5$ của nó ít nhất là $3$. Theo @lem:swhc-test-bundle, nó tầm thường.
:::

::: answer chk:swhc-numbers

1. Đường pháp của $S^n$ trong $\mathbb{R}^{n+1}$ có lát cắt $x \mapsto (x, x)$, nên $TS^n \oplus \varepsilon^1$ tầm thường và $w(S^n) = 1$. Mỗi đơn thức bậc $n \geq 1$ chứa một $w_i$ nào đó với $i \geq 1$, nên mọi số đều bằng $0$. Điều này khớp với @prop:swhc-boundary, vì $S^n = \partial D^{n+1}$.
2. Theo @prop:swhc-projective, $w(\mathbb{R}P^5) = (1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4$, vì $a^6 = 0$. Vậy $w_1 = w_3 = w_5 = 0$. Một đơn thức chỉ chứa $w_2$ và $w_4$ có bậc chẵn. Vậy mỗi đơn thức bậc $5$ chứa $w_1$, $w_3$ hoặc $w_5$, và nó bằng $0$.
3. Không. Các số cộng lại qua các hợp rời. Với các danh sách của @prop:swhc-n4, tổng là $(1, 0, 0, 0, 1) + (0, 0, 0, 1, 1) = (1, 0, 0, 1, 0)$. Danh sách này khác $0$, nên theo @prop:swhc-boundary hợp này không là một biên.
:::

::: answer chk:swhc-computing

1. Nếu $\mathbb{R}P^n$ không dìm được vào $\mathbb{R}^N$, thì nó cũng không dìm được vào một $\mathbb{R}^{N'}$ nhỏ hơn. Vậy bảng loại trừ $\mathbb{R}^{n+1}$ khi và chỉ khi cột cuối của nó là $\mathbb{R}^N$ với $N \geq n + 1$. Điều này đúng với $n = 4, 5, 8, 9, 10, 11, 12, 13, 16$. Với $n = 1, 2, 3, 6, 7, 14, 15$, điều này không đúng.
2. Từ $v_1 = w_1$, $v_2 = w_1^2 + w_2$, $v_3 = w_1^3$ và $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$ ta được
$$ v_5 = w_1 v_4 + w_2 v_3 = w_1^5 + w_1 w_2^2 , \qquad v_6 = w_1 v_5 + w_2 v_4 = w_1^6 + w_1^4 w_2 + w_2^3 . $$

3. Gọi $I$ là iđêan sinh bởi $v_{N-1}$ và $v_N$. Nếu $v_{j-1}$ và $v_{j-2}$ nằm trong $I$, thì $v_j = w_1 v_{j-1} + w_2 v_{j-2}$ cũng vậy. Bằng quy nạp theo $j \geq N + 1$, mỗi $v_j$ với $j \geq N - 1$ nằm trong $I$. Vậy tất cả các hệ thức $v_j = 0$ với $j \geq N - 1$ sinh ra cùng một iđêan $I$.
:::

## Bài tập

::: solution exr:swhc-rp-complement
Phân thớ $\gamma \oplus \gamma^\perp$ là phân thớ tầm thường $\varepsilon^{n+1}$, nên theo @thm:swhc-axioms ta có $w(\gamma) \, w(\gamma^\perp) = 1$. Ở đây $w(\gamma) = 1 + a$, và $a^{n+1} = 0$. Vì $(1 + a)(1 + a + \cdots + a^n) = 1 + a^{n+1} = 1$,
$$ w(\gamma^\perp) = (1 + a)^{-1} = 1 + a + a^2 + \cdots + a^n . $$
Phân thớ $\gamma^\perp$ có hạng $n$, và $w_n(\gamma^\perp) = a^n \neq 0$. Theo @cor:swhc-sections với $m = 1$, một lát cắt không triệt tiêu sẽ cho $w_n(\gamma^\perp) = 0$. Vậy mỗi lát cắt của $\gamma^\perp$ có một không điểm.
:::

::: solution exr:swhc-sphere
(a) Gọi $\nu \subseteq S^n \times \mathbb{R}^{n+1}$ là phân thớ đường có thớ $\mathbb{R} x$ tại $x$. Lát cắt $x \mapsto (x, x)$ không triệt tiêu, nên theo @thm:vbd-frame-trivial ta có $\nu \cong \varepsilon^1$. Thớ của $TS^n$ tại $x$ là $x^\perp$, nên $TS^n$ là phân thớ bù của $\nu$, và theo @prop:clsp-metric ta có $TS^n \oplus \nu \cong \varepsilon^{n+1}$. Do đó $TS^n \oplus \varepsilon^1$ tầm thường, và $w(TS^n) = w(\varepsilon^{n+1}) = 1$.

(b) Theo @eq:swhc-product-classes, $w(S^m \times S^n) = \mathrm{pr}_1^* w(S^m) \smile \mathrm{pr}_2^* w(S^n) = 1$.

(c) Trường $z \mapsto i z$ không triệt tiêu trên $S^1$, nên $TS^1 \cong \varepsilon^1$. Như ở ngay trước @eq:swhc-product-classes,
$$ T(S^1 \times S^2) \cong \mathrm{pr}_1^* TS^1 \oplus \mathrm{pr}_2^* TS^2 \cong \mathrm{pr}_2^* (\varepsilon^1 \oplus TS^2) \cong \mathrm{pr}_2^* \varepsilon^3 = \varepsilon^3 , $$
theo @prop:clsp-functors và (a). Theo phần 3 của @prop:clsp-smooth, có một đẳng cấu trơn, nên ba trường trơn tạo thành một cơ sở tại mỗi điểm. Do đó $S^1 \times S^2$ khả song. Theo @thm:vbd-ts2-nontrivial, mặt cầu $S^2$ không khả song. Các lớp không thấy được sự khác nhau này, vì cả hai đa tạp đều có $w = 1$.
:::

::: solution exr:swhc-line-sum
(a) Đặt $u = w_1(L)$ và $u' = w_1(L')$. Theo công thức Whitney, $(1 + u)(1 + u') = w(\varepsilon^2) = 1$, và phần bậc $1$ cho $u + u' = 0$. Với hệ số trong $\mathbb{Z}/2$, điều này nghĩa là $u = u'$. Vậy theo @prop:swhc-line-bundles ta có $L \cong L'$.

(b) Cho $L = \gamma^1_2$ trên $\mathbb{R}P^2$. Theo @ex:swhc-mobius, $w(L \oplus L) = 1 + \alpha^2 \neq 1$, nên $L \oplus L$ không tầm thường. Vậy mệnh đề đảo của (a) sai.
:::

::: solution exr:swhc-klein
(a) Chai Klein là biên của chai Klein đặc của @ex:cobd-klein. Vậy theo @prop:swhc-boundary, các số $w_1^2[K]$ và $w_2[K]$ của nó bằng $0$.

(b) Theo @ex:swhc-small-rp, $w(\mathbb{R}P^2) = 1 + a + a^2$. Vậy $w_1^2 = a^2$ và $w_2 = a^2$, và cả hai số đều bằng $1$, như trong @ex:swhc-rp-numbers. Theo @prop:swhc-boundary, các đa tạp cobordant có cùng các số. Vậy $\mathbb{R}P^2$ và $K$ không cobordant.

(c) Các số cộng lại qua các hợp rời, nên cả hai số của $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$ đều bằng $1 + 1 = 0$. Đa tạp compact $\mathbb{R}P^2 \times [0, 1]$ có biên $\mathbb{R}P^2 \times \{ 0, 1 \}$, và biên này là $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$.
:::

::: solution exr:swhc-exterior
Gọi $X$ là đáy, lấy một mêtric trên $E$, và gọi $q \colon \operatorname{Fl}(E) \to X$ là phân thớ cờ. Với các không gian vectơ $V_1, \dots, V_k$ có số chiều $1$, có một đẳng cấu tự nhiên
$$ \Lambda^j (V_1 \oplus \cdots \oplus V_k) \cong \bigoplus_{|S| = j} \ \bigotimes_{i \in S} V_i , $$
trong đó $S$ chạy qua các tập con có $j$ phần tử của $\{ 1, \dots, k \}$. Theo @prop:clsp-functors, nó cho một đẳng cấu phân thớ. Cùng với @eq:swhc-split, phân thớ $q^* \Lambda^j E \cong \Lambda^j q^* E$ là tổng của các phân thớ đường $\ell_S = \bigotimes_{i \in S} \ell_i$. Theo @prop:swhc-tensor-lines, $w_1(\ell_S) = \sum_{i \in S} x_i$. Mỗi chỉ số $i$ nằm trong $\binom{k-1}{j-1}$ tập $S$. Vậy công thức Whitney cho
$$ q^* w_1(\Lambda^j E) = \sum_{|S| = j} \ \sum_{i \in S} x_i = \binom{k-1}{j-1} (x_1 + \cdots + x_k) . $$
Theo @eq:swhc-split-classes, vế phải là ảnh qua $q^*$ của $\binom{k-1}{j-1} w_1(E)$, và theo @thm:swhc-splitting ánh xạ $q^*$ là đơn ánh. Điều này chứng minh công thức. Với $k = 3$ và $j = 2$, hệ số là $\binom{2}{1} = 2 = 0$. Vậy $w_1(\Lambda^2 E) = 0$, và theo @prop:swhc-orientable phân thớ $\Lambda^2 E$ định hướng được.
:::

::: solution exr:swhc-rp10
Viết $11 = 8 + 2 + 1$. Phép bình phương có tính cộng tính modulo $2$, nên
$$ w(T\mathbb{R}P^{10}) = (1 + a)^{11} = (1 + a^8)(1 + a^2)(1 + a) = (1 + a^8)(1 + a + a^2 + a^3) . $$
Với $a^{11} = 0$, lớp này là $1 + a + a^2 + a^3 + a^8 + a^9 + a^{10}$. Tiếp theo, $(1 + a)^{16} = 1 + a^{16} = 1$, nên
$$ \bar w(\mathbb{R}P^{10}) = (1 + a)^{-11} = (1 + a)^5 = (1 + a^4)(1 + a) = 1 + a + a^4 + a^5 . $$
Bậc cao nhất là $5$. Theo @prop:swhc-dual-classes, một phép dìm vào $\mathbb{R}^{10 + k}$ cần $k \geq 5$. Vậy các lớp loại trừ $\mathbb{R}^{14}$ và mỗi $\mathbb{R}^N$ nhỏ hơn, và $N = 14$ là số $N$ lớn nhất như thế. Hàng $n = 10$ của bảng trong Mục 2.9 có cùng các bậc $0, 1, 2, 3, 8, 9, 10$ và $0, 1, 4, 5$, và cùng cận $\mathbb{R}^{14}$.
:::

::: solution exr:swhc-tensor-rank2
(a) Theo @prop:swhc-tensor với $k = 2$, và với $(1 + u)^2 = 1 + u^2$,
$$ w(E \otimes L) = (1 + u)^2 + w_1(E) \, (1 + u) + w_2(E) = 1 + w_1(E) + \big( w_2(E) + w_1(E) \, u + u^2 \big) . $$
Các phần bậc $1$ và bậc $2$ là hai công thức.

(b) Ở đây $E \otimes L \cong L \oplus L$, nên theo @ex:swhc-mobius ta có $w(E \otimes L) = (1 + a)^2 = 1 + a^2$. Vì $w(\varepsilon^2) = 1$, công thức cho $w_1 = 0$ và $w_2 = 0 + 0 + a^2$. Hai câu trả lời khớp nhau.

(c) Viết $w_i = w_i(E)$, và đặt $E' = E \otimes L$. Khi đó $w_1(E') = w_1$ và $w_2(E') = w_2 + w_1 u + u^2$. Bây giờ (a) áp dụng cho $E'$ cho $w_1(E' \otimes L) = w_1$ và
$$ w_2(E' \otimes L) = (w_2 + w_1 u + u^2) + w_1 u + u^2 = w_2 . $$
Điều này phải đúng, vì $L \otimes L$ tầm thường. Thật vậy, một mêtric cho $L \cong L^*$, và $L^* \otimes L \cong \operatorname{Hom}(L, L)$ có lát cắt không triệt tiêu $\mathrm{id}$. Vậy $E \otimes L \otimes L \cong E \otimes \varepsilon^1 \cong E$.
:::

::: solution exr:swhc-rp-orientable
Một đa tạp $M$ định hướng được khi và chỉ khi phân thớ $TM$ định hướng được. Theo @prop:clsp-bases, mỗi đa tạp là một đáy tốt, nên @prop:swhc-orientable áp dụng được cho $TM$.

(a) Theo @prop:swhc-projective, $w_1(\mathbb{R}P^n) = (n + 1) a$. Vì $a \neq 0$, lớp này bằng $0$ khi và chỉ khi $n$ lẻ.

(b) Gọi $a$ và $b$ là các kéo lùi của các phần tử sinh từ hai nhân tử. Theo @eq:swhc-product-classes, $w(\mathbb{R}P^m \times \mathbb{R}P^n) = (1 + a)^{m+1} (1 + b)^{n+1}$, nên $w_1 = (m + 1) a + (n + 1) b$. Theo @cor:swhc-kunneth, các lớp $a$ và $b$ độc lập trong $H^1$. Vậy $w_1 = 0$ khi và chỉ khi $m + 1$ và $n + 1$ đều chẵn.

(c) Theo @prop:swhc-projective, $w_2(\mathbb{R}P^n) = \binom{n+1}{2} a^2$, và $a^2 \neq 0$ với $n \geq 2$. Vậy $w_1 = w_2 = 0$ khi và chỉ khi $n$ lẻ và $\binom{n+1}{2} = n (n + 1) / 2$ chẵn. Viết $n = 4m + r$ với $r \in \{ 1, 3 \}$. Với $r = 1$, số $n (n + 1) / 2 = (4m + 1)(2m + 1)$ lẻ. Với $r = 3$, số $(4m + 3)(2m + 2)$ chẵn. Vậy điều kiện là $n \equiv 3$ modulo $4$.
:::

::: solution exr:swhc-product-bounds
Gọi $m$ và $n$ là số chiều của $M$ và $N$.

(a) Không gian $W \times N$ compact. Một bản đồ của $W$ đi vào $\mathbb{R}^{m+1}$ hoặc vào nửa không gian có số chiều $m + 1$, và một bản đồ của $N$ đi vào $\mathbb{R}^n$. Sau một hoán vị các tọa độ, tích của một nửa không gian và $\mathbb{R}^n$ là một nửa không gian có số chiều $m + n + 1$. Vậy các bản đồ tích tạo thành một tập bản đồ trơn của một đa tạp có biên. Một điểm $(x, y)$ nằm trên biên khi và chỉ khi $x$ nằm trên biên của $W$, tức là khi $x \in M$. Vậy $\partial (W \times N) = M \times N$.

(b) Cho $M$ và $M'$ cobordant, tức là $M \sqcup M' = \partial W$ với một đa tạp compact $W$. Theo (a), $(M \times N) \sqcup (M' \times N) = (M \sqcup M') \times N$ là biên của $W \times N$. Vậy $M \times N$ và $M' \times N$ cobordant. Ánh xạ $(x, y) \mapsto (y, x)$ là một vi phôi $M \times N \to N \times M$, và các đa tạp vi phôi với nhau thì cobordant. Vậy điều tương tự đúng với nhân tử thứ hai. Do đó $[M][N] = [M \times N]$ chỉ phụ thuộc vào hai lớp. Đây là phép nhân của phần 3 của @thm:cobd-group.

(c) Theo @ex:cobd-rp3, $\mathbb{R}P^3$ là biên của $D(TS^2)$. Theo (a), $\mathbb{R}P^3 \times \mathbb{R}P^2$ là biên của $D(TS^2) \times \mathbb{R}P^2$. Về các số, ta có $w(\mathbb{R}P^3) = (1 + a)^4 = 1$ và $w(\mathbb{R}P^2) = 1 + b + b^2$. Ta cũng ký hiệu kéo lùi từ nhân tử thứ hai là $b$, nên $b^3 = 0$. Theo @eq:swhc-product-classes, $w = 1 + b + b^2$. Vậy $w_1 = b$, $w_2 = b^2$ và $w_3 = w_4 = w_5 = 0$. Các đơn thức bậc $5$ theo $w_1$ và $w_2$ là $w_1^5$, $w_1^3 w_2$ và $w_1 w_2^2$, và mỗi đơn thức bằng $b^5 = 0$. Các đơn thức còn lại chứa $w_3$, $w_4$ hoặc $w_5$. Vậy mọi số đều bằng $0$, như @prop:swhc-boundary đòi hỏi.
:::

::: solution exr:swhc-three-lines
(a) Theo công thức Whitney, $w(E) = (1 + a_1)(1 + a_2)(1 + a_3)$. Vậy $w_1 = a_1 + a_2 + a_3$, $w_2 = a_1 a_2 + a_1 a_3 + a_2 a_3$ và $w_3 = a_1 a_2 a_3$.

(b) Theo @lem:swhc-rp-products, $H^1$ có cơ sở $a_1, a_2, a_3$, và các đơn thức bậc $2$ tạo thành một cơ sở của $H^2$. Cho $u = \sum_{i \in S} a_i$ và $v = \sum_{j \in T} a_j$ với các tập con $S$ và $T$ của $\{ 1, 2, 3 \}$, và giả sử $u v = w_2$. Trong $u v$, hệ số của $a_i^2$ bằng $1$ khi và chỉ khi $i \in S \cap T$. Lớp $w_2$ không chứa bình phương nào, nên $S \cap T$ rỗng. Khi đó hệ số của $a_i a_j$, với $i \neq j$, bằng $1$ khi và chỉ khi một trong hai chỉ số $i, j$ nằm trong $S$ và chỉ số kia nằm trong $T$. Trong $w_2$, hệ số này bằng $1$ với cả ba cặp. Vậy mỗi chỉ số nằm trong $S$ hoặc trong $T$. Khi đó hai trong ba chỉ số nằm trong cùng một tập, và cặp của chúng có hệ số $0$. Đây là một mâu thuẫn.

(c) Giả sử $E \cong L \oplus L' \oplus \varepsilon^1$. Theo công thức Whitney, $w(E) = (1 + w_1(L))(1 + w_1(L'))$, nên $w_2(E) = w_1(L) \, w_1(L')$. Đây là một tích của hai lớp bậc $1$, và (b) loại trừ điều đó.
:::

::: solution exr:swhc-lean
Một cách chứng minh dùng quy nạp theo $r$.

```lean
import Mathlib.Algebra.CharP.Lemmas

theorem one_add_pow_two_pow {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  induction r with
  | zero => simp
  | succ r ih =>
    have h2 : (2 : R) = 0 := CharP.cast_eq_zero R 2
    rw [pow_succ, pow_mul, ih, add_sq, one_pow, mul_one, ← pow_mul, h2, zero_mul, add_zero]
```

Với $r = 0$, cả hai vế đều là $1 + a$, và `simp` đóng mục tiêu. Trong bước quy nạp, `pow_succ` viết $2^{r+1}$ thành $2^r \cdot 2$, và `pow_mul` biến vế trái thành bình phương của $(1 + a)^{2^r}$. Giả thiết `ih` thay lũy thừa này bằng $1 + a^{2^r}$. Sau đó `add_sq` khai triển bình phương thành $1^2 + 2 \cdot 1 \cdot a^{2^r} + (a^{2^r})^2$. Phép viết lại `← pow_mul` biến số hạng cuối thành $a^{2^r \cdot 2}$, như ở vế phải. Sự kiện `h2` đến từ đặc số, và cùng `zero_mul` và `add_zero` nó xóa số hạng ở giữa.

Mathlib cũng có quy tắc này cho mỗi số nguyên tố $p$ thay cho $2$, dưới tên `add_pow_char_pow`. Dùng quy tắc đó, chứng minh chỉ có một dòng:

```lean
theorem one_add_pow_two_pow' {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  rw [add_pow_char_pow, one_pow]
```

Lean 4 cùng Mathlib chấp nhận cả hai chứng minh.
:::

::: solution exr:swhc-gr-tangent
(a) Theo @exr:clsp-tangent-gr, $T\operatorname{Gr}_2(\mathbb{R}^N) \cong \operatorname{Hom}(\gamma, \gamma^\perp)$. Như trong phần 2 của @prop:swhc-projective,
$$ T\operatorname{Gr}_2(\mathbb{R}^N) \oplus \operatorname{Hom}(\gamma, \gamma) \cong \operatorname{Hom}(\gamma, \gamma^\perp \oplus \gamma) \cong \operatorname{Hom}(\gamma, \varepsilon^N) \cong N \gamma^* , $$
và mêtric cho $\gamma^* \cong \gamma$.

(b) Đa tạp Grassmann là một phức CW hữu hạn, nên nó là một đáy tốt, và @thm:swhc-splitting áp dụng được cho $\gamma$, với phân thớ cờ $q$. Mêtric cho $\operatorname{Hom}(\gamma, \gamma) \cong \gamma^* \otimes \gamma \cong \gamma \otimes \gamma$. Vậy $q^* \operatorname{Hom}(\gamma, \gamma)$ là tổng của bốn phân thớ $\ell_i \otimes \ell_j$ với $i, j \in \{ 1, 2 \}$. Theo @prop:swhc-tensor-lines và công thức Whitney,
$$ q^* w(\operatorname{Hom}(\gamma, \gamma)) = (1 + 2 x_1)(1 + x_1 + x_2)^2 (1 + 2 x_2) = 1 + (x_1 + x_2)^2 . $$
Lớp này là $q^*(1 + w_1^2)$, và $q^*$ là đơn ánh, nên $w(\operatorname{Hom}(\gamma, \gamma)) = 1 + w_1^2$. Đặt $T = T\operatorname{Gr}_2(\mathbb{R}^N)$. Bây giờ (a) và công thức Whitney cho $w(T) \, (1 + w_1^2) = (1 + w_1 + w_2)^N$. Lớp $1 + w_1^2$ khả nghịch, như trong Mục 2.5, và điều này cho công thức.

Phần bậc $1$ của $(1 + w_1 + w_2)^N$ là $N w_1$, và phần bậc $2$ là $\binom{N}{2} w_1^2 + N w_2$. Nghịch đảo của $1 + w_1^2$ là $1 + w_1^2 + w_1^4 + \cdots$. Vậy
$$ w_1(T) = N w_1 , \qquad w_2(T) = \Big( \binom{N}{2} + 1 \Big) w_1^2 + N w_2 . $$
Với $N = 3$, ta được $w_1(T) = w_1$ và $w_2(T) = w_2$. Điều này khớp với $\operatorname{Gr}_2(\mathbb{R}^3) \cong \mathbb{R}P^2$, trong đó ánh xạ $P \mapsto P^\perp$ biến $\gamma$ thành phân thớ bù của phân thớ đường tự nhiên.

(c) Cho $N = 4$. Theo @eq:swhc-dual-recursion, $v_3 = w_1^3$ và $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$, và cả hai đều bằng $0$. Vậy $w_1^3 = 0$ và $w_2^2 = w_1^2 w_2$. Phép bình phương có tính cộng tính, nên $(1 + w_1 + w_2)^4 = 1 + w_1^4 + w_2^4$. Ở đây $w_1^4 = w_1 \, w_1^3 = 0$, và $w_2^4 = (w_1^2 w_2)^2 = w_1^4 w_2^2 = 0$. Do đó $w(T) = (1 + w_1^2)^{-1} = 1 + w_1^2 + w_1^4 = 1 + w_1^2$. Nói riêng, $w_1(T) = 0$, nên $\operatorname{Gr}_2(\mathbb{R}^4)$ định hướng được.

Chương trình dưới đây tính toán trong vành của @eq:swhc-gr2-map với $N = 4$. Nó lưu một đa thức dưới dạng tập các đơn thức $w_1^i w_2^j$ của đa thức đó. Nó rút gọn bằng các quy tắc $w_1^3 = 0$ và $w_2^2 = w_1^2 w_2 + w_1^4$, và các quy tắc này đúng trong vành vì $v_3 = v_4 = 0$.

```python
def mul(p, q):
    r = set()
    for (a, b) in p:
        for (c, d) in q:
            r ^= {(a + c, b + d)}
    return r

def normal(p):
    out, todo = set(), list(p)
    while todo:
        i, j = todo.pop()
        if i >= 3:
            continue
        if j >= 2:
            todo += [(i + 2, j - 1), (i + 4, j - 2)]
        else:
            out ^= {(i, j)}
    return out

w = {(0, 0), (1, 0), (0, 1)}
p = {(0, 0)}
for _ in range(4):
    p = normal(mul(p, w))
inverse = {(0, 0), (2, 0), (4, 0)}
print(sorted(p), sorted(normal(mul(p, inverse))))
```

Mỗi quy tắc làm giảm $j$ hoặc xóa đơn thức, nên vòng lặp dừng. Các số hạng có bậc lớn hơn $4$ của nghịch đảo bằng $0$, vì $H^i(\operatorname{Gr}_2(\mathbb{R}^4)) = 0$ với $i > 4$. Chương trình in ra `[(0, 0)] [(0, 0), (2, 0)]`. Vậy $(1 + w_1 + w_2)^4 = 1$ và $w(T) = 1 + w_1^2$.
:::

::: solution exr:swhc-immersion
(a) Vì $2^s > n$, ta có $(1 + a)^{2^s} = 1 + a^{2^s} = 1$ trong $H^*(\mathbb{R}P^n)$. Vậy $\bar w(\mathbb{R}P^n) = (1 + a)^{-(n+1)} = (1 + a)^m$ với $m = 2^s - n - 1 \geq 0$. Theo cách chọn $s$, ta có $2^{s-1} \leq n$, nên $m \leq 2^{s-1} - 1 < n$. Số hạng cao nhất của $(1 + a)^m$ là $a^m$, với hệ số $1$, và $a^m \neq 0$ vì $m \leq n$. Vậy bậc cao nhất của $\bar w$ là $d = m$. Cột cuối của bảng là $\mathbb{R}^{n + d - 1} = \mathbb{R}^{2^s - 2}$.

(b) Giả sử $\mathbb{R}P^n$ dìm được vào $\mathbb{R}^{n+1}$. Theo @prop:swhc-dual-classes với $k = 1$, ta có $\bar w_i(\mathbb{R}P^n) = 0$ với $i > 1$. Vậy theo (a) ta có $m \leq 1$, và $2^s = n + 1 + m$ bằng $n + 1$ hoặc $n + 2$.
:::

::: solution exr:swhc-sphere-bundle
(a) Hàm $f(v) = |v|^2$ trơn trên đa tạp $E$, vì mêtric trơn. Cho $v \neq 0$ trong $E_b$. Trên đường cong $t \mapsto (1 + t) v$ trong thớ, ta có $f = (1 + t)^2 |v|^2$, với đạo hàm $2 |v|^2 \neq 0$ tại $t = 0$. Vậy $df_v \neq 0$, và $1$ là một giá trị chính quy của $f$. Đa tạp $E$ có số chiều $n + k \geq 1$. Theo @prop:msrd-sublevel, $D(E) = \{ f \leq 1 \}$ là một đa tạp trơn có biên $f^{-1}(1) = S(E)$.

Để chứng minh tính compact, gọi $E_U \cong U \times \mathbb{R}^k$ là một phép tầm thường hóa đẳng cự, có được theo phần 2 của @prop:clsp-metric. Với một tập compact $K \subseteq U$, nó biến phần của $D(E)$ nằm trên $K$ thành $K \times D^k$, và tập này compact. Hữu hạn tập $K$ như thế phủ $M$, nên $D(E)$ compact. Do đó $S(E)$ là một biên, và theo @prop:swhc-boundary mọi số của nó đều bằng $0$.

(b) Gọi $p_E \colon E \to M$ là phép chiếu. Vi phân của nó biến $TE$ lên $p_E^* TM$, vì trong một phép tầm thường hóa trơn, $p_E$ là phép chiếu $U \times \mathbb{R}^k \to U$. Tại $v \in E_b$, hạt nhân của vi phân là không gian tiếp xúc của thớ $E_b$, tức là chính $E_b$. Trong một phép tầm thường hóa trơn $E_U \cong U \times \mathbb{R}^k$, hạt nhân này là $0 \times \mathbb{R}^k$. Vậy hạt nhân là một phân thớ con $V \cong p_E^* E$. Một mêtric trên $TE$ (@prop:clsp-metric) cho $TE \cong V \oplus V^\perp$. Vi phân biến $V^\perp$ vào $p_E^* TM$ bằng một đẳng cấu trên mỗi thớ, nên theo @lem:vbd-fibrewise-iso ta có $V^\perp \cong p_E^* TM$. Do đó $TE \cong p_E^*(E \oplus TM)$.

Bây giờ thu hẹp về $S(E)$. Trường xuyên tâm $r(v) = \frac{d}{dt} \big|_{t = 0} (1 + t) v$ thỏa $df(r(v)) = 2 \neq 0$ trên $S(E)$. Không gian tiếp xúc của $S(E)$ tại $v$ là hạt nhân của $df_v$. Vậy $r$ sinh ra một phân thớ đường tầm thường chỉ cắt $TS(E)$ tại $0$. Đếm số chiều, ta thấy thu hẹp của $TE$ về $S(E)$ là $TS(E) \oplus \varepsilon^1$. Với $p = p_E$ trên $S(E)$, điều này cho $TS(E) \oplus \varepsilon^1 \cong p^*(TM \oplus E)$. Theo @thm:swhc-axioms, $w(S(E)) = p^*(w(M) \, w(E))$.

(c) Ở đây $w(S^2) = 1$ theo @exr:swhc-sphere, và $E = TS^2$ cũng có $w(E) = w(S^2) = 1$. Vậy (b) cho $w(S(E)) = 1$. Vi phôi $S(E) \cong \mathbb{R}P^3$ của @ex:cobd-rp3 biến các phân thớ tiếp xúc thành nhau bằng vi phân của nó, nên $w(\mathbb{R}P^3) = 1$. Theo @prop:swhc-projective, $w(\mathbb{R}P^3) = (1 + a)^4 = 1 + a^4 = 1$, và hai kết quả khớp nhau. Theo (a), mọi số của $\mathbb{R}P^3$ đều bằng $0$, như @ex:swhc-rp-numbers cũng cho thấy.
:::

::: solution exr:swhc-flags-rank2
(a) Cho $(L_1, L_2) \in \operatorname{Fl}(E)$ nằm trên $b$. Khi đó $L_2 = L_1^\perp$ trong mặt phẳng $E_b$. Vậy ánh xạ $(L_1, L_2) \mapsto L_1$ là một song ánh lên $P(E)$, với ánh xạ ngược $L \mapsto (L, L^\perp)$. Ánh xạ $L \mapsto L^\perp$ của $P(E)$ liên tục, vì trong một phép tầm thường hóa đẳng cự nó là $(x, [y_1 : y_2]) \mapsto (x, [-y_2 : y_1])$. Vậy ánh xạ ngược liên tục vào $P(E) \times P(E)$, và ánh xạ là một phép đồng phôi trên $X$. Qua nó, $\ell_1$ trở thành $\ell_E$. Thớ của $\ell_2$ tại $L$ là $L^\perp$, nên $\ell_2$ trở thành phân thớ bù $\ell_E^\perp$ của $\ell_E$ trong $\pi^* E$.

(b) Theo @eq:swhc-split và công thức Whitney,
$$ (1 + x_1)(1 + x_2) = w(\ell_1 \oplus \ell_2) = w(\pi^* E) = \pi^* w(E) . $$
Các phần bậc $1$ và bậc $2$ cho $x_1 + x_2 = \pi^* w_1(E)$ và $x_1 x_2 = \pi^* w_2(E)$. Lập luận này chỉ dùng @thm:swhc-axioms trên không gian Hausdorff paracompact $P(E)$.

(c) Theo (a), $x_1 = w_1(\ell_E) = x_E$, và (b) cho $x_2 = x_E + \pi^* w_1(E)$. Vậy
$$ \pi^* w_2(E) = x_1 x_2 = x_E^2 + \pi^* w_1(E) \, x_E , $$
tức là $x_E^2 + \pi^* w_1(E) \, x_E + \pi^* w_2(E) = 0$. Đây là hệ thức của @prop:swhc-relation với $k = 2$.

(d) Theo chứng minh của @lem:swhc-test-bundle, $P(E) = \mathbb{R}P^3$ và $x_E = \alpha$, phần tử sinh của $H^1(\mathbb{R}P^3)$. Vậy $x_1 = \alpha$. Vì $w_1(E) \in H^1(S^2) = 0$, (b) cho $x_2 = x_1 = \alpha$. Khi đó $\pi^* w_2(E) = x_1 x_2 = \alpha^2 \neq 0$. Vậy theo @prop:swhc-line-bundles, các phân thớ đường $\ell_E$ và $\ell_E^\perp$ đẳng cấu. Ánh xạ $v \mapsto i v$ là một đẳng cấu như thế, vì $\mathbb{C} v$ là mặt phẳng của $\mathbb{R} v$ và $\mathbb{R} i v$.
:::

::: solution exr:swhc-projective-ring
(a) Theo @thm:cup-commutative, vành $H^*(P(E))$ giao hoán, vì các hệ số nằm trong $\mathbb{Z}/2$. Vậy có một đồng cấu vành $\phi \colon H^*(X)[t] \to H^*(P(E))$ với $\phi(b) = \pi^* b$ và $\phi(t) = x_E$. Đặt $r(t) = t^k + w_1(E) \, t^{k-1} + \cdots + w_k(E)$. Khi đó theo @prop:swhc-relation ta có $\phi(r) = 0$, nên $\phi$ cho một ánh xạ $\bar\phi$ trên thương theo $(r)$. Đa thức $r$ có hệ số cao nhất bằng $1$. Vậy phép chia cho $r$ viết mỗi đa thức thành $g r + h$, với một $h$ được xác định duy nhất, có bậc theo $t$ nhỏ hơn $k$. Do đó thương là một $H^*(X)$-môđun tự do với cơ sở $1, t, \dots, t^{k-1}$. Theo @thm:swhc-leray-hirsch, $H^*(P(E))$ là một $H^*(X)$-môđun tự do với cơ sở $1, x_E, \dots, x_E^{k-1}$. Ánh xạ $\bar\phi$ là $H^*(X)$-tuyến tính, và nó biến cơ sở thứ nhất thành cơ sở thứ hai. Vậy nó là một đẳng cấu.

(b) Không gian $\mathbb{R}P^n$ là một đáy tốt, và $w(E) = w(\gamma) \, w(\varepsilon^1) = 1 + a$. Vậy $r(t) = t^2 + a t$, và (a) cho vành $\mathbb{Z}/2[a] / (a^{n+1}) \, [x] / (x^2 + a x)$, tức là vành đã nêu.

(c) Cho $n = 1$. Theo (a), vành có cơ sở $1, a, x, a x$ trên $\mathbb{Z}/2$. Hệ thức cho $x^2 = a x$, một phần tử của cơ sở, nên $x^2 \neq 0$.

Trên xuyến, gọi $s$ và $t$ là các kéo lùi của phần tử sinh của $H^1(S^1)$ qua hai phép chiếu. Theo @cor:swhc-kunneth, $H^1(S^1 \times S^1)$ có cơ sở $s, t$. Ngoài ra $s^2 = t^2 = 0$, vì $H^2(S^1) = 0$. Theo @thm:cup-commutative ta có $t s = s t$, nên $(\lambda s + \mu t)^2 = \lambda^2 s^2 + \mu^2 t^2 + 2 \lambda \mu \, s t = 0$. Vậy mỗi lớp bậc $1$ trên xuyến có bình phương bằng $0$. Theo phần 1 của @thm:coh-cohomology-axioms và tính tự nhiên của tích cup, một tương đương đồng luân cảm sinh một đẳng cấu giữa các vành đối đồng điều. Vậy $P(E)$ không tương đương đồng luân với xuyến, dù hai bên có các nhóm như nhau ở mỗi bậc. Thật ra $P(E)$ là chai Klein.
:::

::: solution exr:swhc-dold
Viết $P = P(1, 2)$, và gọi $q \colon Y \to P$ là ánh xạ thương. Ta dùng mô hình của $\mathbb{C}P^2 = \operatorname{Gr}_1(\mathbb{C}^3)$ là đa tạp $\mathcal{P}$ của các phép chiếu, như trong phần 1 của @prop:clsp-smooth. Ở đó phép liên hợp là $Q \mapsto \bar Q$, thu hẹp của một ánh xạ tuyến tính thực trên không gian $H$ của các ma trận tự liên hợp. Vậy $\tau$ trơn, và $\tau^2 = \mathrm{id}$.

(a) Ánh xạ $\tau$ không có điểm bất động, vì $-t \neq t$. Cho $y \in Y$, và lấy các tập mở rời nhau $O \ni y$ và $O' \ni \tau y$. Khi đó $U = O \cap \tau^{-1}(O')$ là một lân cận mở của $y$ với $U \cap \tau U = \emptyset$. Ánh xạ $q$ mở, vì $q^{-1}(q(O)) = O \cup \tau O$. Vậy $q$ biến mỗi tập $U$ như thế một cách đồng phôi lên một tập mở. Các ánh xạ ngược của các ánh xạ này, nối tiếp bởi các bản đồ của $Y$ trên $U$, tạo thành một tập bản đồ của $P$. Các ánh xạ chuyển của nó trơn, vì chúng đến từ $\mathrm{id}$ và $\tau$. Hai quỹ đạo khác nhau gồm bốn điểm khác nhau. Các lân cận rời nhau của các điểm này cho, như trên, các tập mở rời nhau $O \cup \tau O$ quanh hai quỹ đạo. Vậy $P$ là không gian Hausdorff. Nó compact, và nó có một cơ sở đếm được, vì $q$ mở. Do đó $P$ là một đa tạp trơn đóng có số chiều $1 + 4 = 5$, và $q$ là một vi phôi địa phương.

Ánh xạ $\pi[t, z] = [t]$ vào $S^1 / \pm 1$ được xác định tốt. Gọi $A \subseteq S^1$ là một nửa đường tròn mở, nên $A \cap (-A) = \emptyset$. Mỗi điểm của $P$ nằm trên ảnh của $A$ có đúng một đại diện $(t, z)$ với $t \in A$. Vậy $q$ biến $A \times \mathbb{C}P^2$ một cách đồng phôi lên phần của $P$ nằm trên ảnh của $A$, và đây là một phép tầm thường hóa. Hai nửa đường tròn phủ $S^1 / \pm 1$. Ánh xạ $t \mapsto t^2$ là một phép đồng phôi $S^1 / \pm 1 \to S^1$.

(b) Ta dùng một lập luận hạ xuống, như trong lời giải của @exr:clsp-rp2-bundles. Cho $\tilde F \to Y$ là một phân thớ, và cho $\tilde\tau \colon \tilde F \to \tilde F$ là một ánh xạ trên $\tau$, tuyến tính trên các thớ, với $\tilde\tau^2 = \mathrm{id}$. Gọi $F$ là thương của $\tilde F$ theo $\tilde\tau$, trên $P$. Lấy $U$ như trong (a), đủ nhỏ để $\tilde F$ tầm thường trên $U$. Mỗi điểm của $F$ nằm trên $q(U)$ có đúng một đại diện nằm trên $U$. Vậy một phép tầm thường hóa của $\tilde F$ trên $U$ cho một phép tầm thường hóa của $F$ trên $q(U)$. Do đó $F$ là một phân thớ, và ánh xạ $\tilde F \to F$ là một đẳng cấu trên mỗi thớ. Thương của một tổng là tổng của các thương. Một đẳng cấu giao hoán với hai phép đối hợp cho một đẳng cấu giữa các thương.

Ánh xạ $(y, r) \mapsto (\tau y, -r)$ là một phép đối hợp như thế của $Y \times \mathbb{R}$, nên $\xi$ là một phân thớ đường. Với $\eta$, một vectơ $v$ của đường thẳng $z$ cho vectơ $\bar v$ của đường thẳng $\bar z$. Vậy $(t, z, v) \mapsto (-t, \bar z, \bar v)$ là một phép đối hợp như thế của $S^1 \times H$, tuyến tính thực trên các thớ. Vậy $\eta$ là một phân thớ hạng $2$.

(c) Trước hết, $c$ đến từ đáy. Gọi $\mu$ là thương của $S^1 \times \mathbb{R}$ theo $(t, r) \sim (-t, -r)$, một phân thớ đường trên $S^1 / \pm 1 = \mathbb{R}P^1$. Xem $t \in S^1$ là một vectơ đơn vị của $\mathbb{R}^2$. Ánh xạ $[t, r] \mapsto (\mathbb{R} t, r t)$ được xác định tốt, vì $(-r)(-t) = r t$. Nó là một đẳng cấu từ $\mu$ lên phân thớ tự nhiên $\gamma^1_1$. Ánh xạ $((t, z), r) \mapsto (t, r)$ giao hoán với các phép đối hợp. Vậy nó cho một ánh xạ $\xi \to \mu$ trên $\pi$, là một đẳng cấu trên mỗi thớ, và $\xi \cong \pi^* \mu$. Theo @ex:swhc-mobius, $c = \pi^* \beta$, trong đó $\beta$ là phần tử sinh của $H^1(\mathbb{R}P^1)$.

Tiếp theo là thớ. Với $t \in S^1$, gọi $j_t \colon \mathbb{C}P^2 \to P$, $z \mapsto [t, z]$, là phép nhúng của một thớ. Khi đó $j_t^* \eta \cong H$, nên $j_t^* d = w_2(H)$, trong đó $H$ là một phân thớ thực hạng $2$. Trên không gian con $\mathbb{C}P^1$, phân thớ $H$ thu hẹp thành $\gamma_{\mathbb{R}}$. Theo @lem:swhc-test-bundle, phân thớ $\gamma_{\mathbb{R}} \oplus \varepsilon^1$ không tầm thường, nên lớp $w_2 = w_2(\gamma_{\mathbb{R}})$ của nó khác $0$. Phép rút gọn modulo $2$ của @thm:cup-projective, cùng với @thm:coh-uct, cho $H^*(\mathbb{C}P^2) = \mathbb{Z}/2[u] / (u^3)$, với $u$ có bậc $2$. Ngoài ra $u$ thu hẹp thành phần tử sinh của $H^2(\mathbb{C}P^1)$. Vậy $w_2(H) = u$, và $j_t^* d^i = u^i$ với $i = 0, 1, 2$. Các lớp này tạo thành một cơ sở của $H^*(\mathbb{C}P^2)$.

Bây giờ @thm:swhc-leray-hirsch áp dụng được cho $\pi$ trên phức CW $\mathbb{R}P^1$, với các lớp $1, d, d^2$. Vậy $H^*(P)$ tự do trên $H^*(\mathbb{R}P^1) = \mathbb{Z}/2[\beta] / (\beta^2)$, với cơ sở $1, d, d^2$. Vì $c = \pi^* \beta$, các lớp $1, c, d, c d, d^2, c d^2$ tạo thành một cơ sở của $H^*(P)$, ở các bậc từ $0$ đến $5$. Ngoài ra $c^2 = \pi^* \beta^2 = 0$. Lớp $d^3$ có bậc $6$, và không phần tử nào của cơ sở có bậc $6$, nên $d^3 = 0$. Do đó có một đồng cấu vành $\mathbb{Z}/2[c, d] / (c^2, d^3) \to H^*(P)$. Nó là toàn ánh, vì cơ sở gồm các đơn thức theo $c$ và $d$. Vế trái được sinh bởi sáu đơn thức $c^i d^j$ với $i \leq 1$ và $j \leq 2$. Vậy ánh xạ là một đẳng cấu.

(d) Theo (c), $H^1(P)$ có cơ sở $c$, nên $w_1(\eta) = \lambda c$ với một $\lambda \in \mathbb{Z}/2$ nào đó. Điểm $e = [1 : 0 : 0]$ bất động dưới phép liên hợp, nên $s[t] = [t, e]$ là một lát cắt của $\pi$. Trên ảnh của nó, thớ của $H$ là $\mathbb{C} e_1 = \mathbb{C}$, và phép đối hợp là $(t, v) \mapsto (-t, \bar v)$. Trên $\mathbb{C} = \mathbb{R} \oplus i \mathbb{R}$, phép liên hợp bằng $1$ trên hạng tử thứ nhất và bằng $-1$ trên hạng tử thứ hai. Vậy $s^* \eta \cong \varepsilon^1 \oplus \mu$, và $s^* w_1(\eta) = \beta$. Ngoài ra $s^* c = s^* \pi^* \beta = \beta$. Do đó $\lambda = 1$, và $w(\eta) = 1 + c + d$.

Bây giờ đến phân thớ tiếp xúc. Ánh xạ $q$ là một vi phôi địa phương với $q \tau = q$, nên $dq \circ d\tau = dq$. Vậy $dq$ cho một ánh xạ từ thương của $TY$ theo $d\tau$ vào $TP$, và ánh xạ này là một đẳng cấu trên mỗi thớ. Ngoài ra $TY = \mathrm{pr}_1^* TS^1 \oplus \mathrm{pr}_2^* T\mathbb{C}P^2$, và $d\tau$ tôn trọng tổng này.

Trường $t \mapsto i t$ trên $S^1$ không triệt tiêu. Ánh xạ $t \mapsto -t$ biến giá trị của trường tại $t$ thành $-i t = i (-t)$, tức là giá trị của trường tại $-t$. Vậy hạng tử thứ nhất cho một phân thớ đường tầm thường $\varepsilon^1$ trên $P$.

Với hạng tử thứ hai, ta dùng lời giải của @exr:clsp-tangent-gr; lập luận của lời giải đó vẫn đúng với $\mathbb{F} = \mathbb{C}$ mà không cần thay đổi. Lời giải đó cho $T_Q \mathcal{P} \cong \operatorname{Hom}_{\mathbb{C}}(L, L^\perp)$ qua $X \mapsto X|_L$, trong đó $L$ là ảnh của $Q$. Gọi $\kappa$ là phép liên hợp của $\mathbb{C}^3$, nên $\bar Q = \kappa Q \kappa$. Vi phân của $Q \mapsto \kappa Q \kappa$ là $X \mapsto \kappa X \kappa$. Vậy trên $\operatorname{Hom}_{\mathbb{C}}(L, L^\perp)$ nó là $\varphi \mapsto \kappa \varphi \kappa$. Như trong phần 2 của @prop:swhc-projective, điều này cho một đẳng cấu
$$ T\mathbb{C}P^2 \oplus \operatorname{Hom}_{\mathbb{C}}(H, H) \cong \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C}^3) = \bigoplus_{m=1}^3 \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C} e_m) . $$
Đẳng cấu này giao hoán với các ánh xạ $\varphi \mapsto \kappa \varphi \kappa$ trên mọi hạng tử, vì $\kappa$ biến $L^\perp$ thành $\bar L^\perp$ và $\kappa e_m = e_m$.

Ta tìm thương của các hạng tử. Trên $\operatorname{Hom}_{\mathbb{C}}(L, L)$, ánh xạ biến $\mathrm{id}$ thành $\mathrm{id}$ và $i \, \mathrm{id}$ thành $\kappa \, i \, \kappa = -i \, \mathrm{id}$. Vậy thương của $\mathrm{pr}_2^* \operatorname{Hom}_{\mathbb{C}}(H, H)$ là $\varepsilon^1 \oplus \xi$. Trên $\operatorname{Hom}_{\mathbb{C}}(L, \mathbb{C})$, viết $\varphi = \langle \cdot, v \rangle$ với $v \in L$, trong đó $\langle u, v \rangle = \sum_m u_m \bar v_m$. Khi đó
$$ (\kappa \varphi \kappa)(u) = \overline{\langle \bar u, v \rangle} = \langle u, \bar v \rangle . $$
Vậy $v \mapsto \langle \cdot, v \rangle$ là một đẳng cấu tuyến tính thực $H \to \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C})$, và nó biến $v \mapsto \bar v$ thành $\varphi \mapsto \kappa \varphi \kappa$. Do đó thương của mỗi $\mathrm{pr}_2^* \operatorname{Hom}_{\mathbb{C}}(H, \mathbb{C} e_m)$ là $\eta$. Gọi $V$ là thương của $\mathrm{pr}_2^* T\mathbb{C}P^2$. Khi đó $TP \cong \varepsilon^1 \oplus V$ và $V \oplus \varepsilon^1 \oplus \xi \cong 3 \eta$. Vậy $TP \oplus \varepsilon^1 \oplus \xi \cong \varepsilon^1 \oplus 3 \eta$.

(e) Công thức Whitney và (d) cho $w(P) \, (1 + c) = (1 + c + d)^3$. Vì $(1 + c)^2 = 1 + c^2 = 1$, lớp $1 + c$ là nghịch đảo của chính nó, và $w(P) = (1 + c)(1 + c + d)^3$. Phép bình phương có tính cộng tính, nên $(1 + c + d)^2 = 1 + c^2 + d^2 = 1 + d^2$. Với $d^3 = 0$,
$$ (1 + c + d)^3 = (1 + d^2)(1 + c + d) = 1 + c + d + d^2 + c d^2 . $$
Tích với $c$ là $c + c d + c d^2$, vì $c^2 = 0$. Vậy $w(P) = 1 + d + c d + d^2$. Nói riêng, $w_2 = d$ và $w_3 = c d$, nên $w_2 w_3 = c d^2$, phần tử của cơ sở ở bậc $5$. Đa tạp $P$ liên thông, vì $H^0(P)$ có cơ sở $1$. Vậy $\langle c d^2, [P] \rangle = 1$, như trong Mục 2.8, và $w_2 w_3 [P] = 1$. Theo @prop:swhc-boundary, $P$ không là biên, nên $[P] \neq 0$ trong $\mathfrak{N}_5$. Vì $w_1(P) = 0$, đa tạp $P$ cũng định hướng được.
:::

::: solution exr:swhc-gr24
Viết $G = \operatorname{Gr}_2(\mathbb{R}^4)$, và gọi $Q$ là vế trái của @eq:swhc-gr2-map với $N = 4$.

*Kích thước của $Q$.* Ở đây $v_3 = w_1^3$ và $v_4 = w_1^4 + w_1^2 w_2 + w_2^2$. Vậy trong $Q$ ta có $w_1^3 = 0$ và $w_2^2 = w_1^2 w_2 + w_1^4 = w_1^2 w_2$. Quy tắc thứ hai làm giảm lũy thừa của $w_2$. Vậy trong $Q$, mỗi đơn thức bằng $0$ hoặc bằng một trong các lớp $1$, $w_1$, $w_1^2$, $w_2$, $w_1 w_2$ và $w_1^2 w_2$. Do đó số chiều của $Q$ ở các bậc $0, \dots, 4$ lần lượt không quá $1, 1, 2, 1, 1$, và $Q$ bằng $0$ ở các bậc trên $4$.

*Kích thước của $H^*(G)$.* Theo @thm:clsp-schubert, sáu ký hiệu Schubert của $G$ cho các ô có số chiều $0, 1, 2, 2, 3, 4$. Theo @prop:coh-cellular, số chiều của $H^*(G)$ lần lượt không quá $1, 1, 2, 1, 1$, và bằng $0$ ở các bậc trên $4$.

*Tính độc lập ở bậc $2$.* Gọi $g_1 \colon \mathbb{R}P^1 \times \mathbb{R}P^1 \to G$ là ánh xạ biến $(L, L')$ thành $L \oplus L'$, với $L \subseteq \mathbb{R}^2 \times 0$ và $L' \subseteq 0 \times \mathbb{R}^2$. Gọi $g_2 \colon \mathbb{R}P^2 \to G$ là ánh xạ biến $L \subseteq \mathbb{R}^3 \times 0$ thành $L \oplus \mathbb{R} e_4$. Phần 1 của @prop:clsp-tautological đồng nhất $G$ với không gian các phép chiếu. Ở đó hai ánh xạ là $(x x^T, y y^T) \mapsto \operatorname{diag}(x x^T, y y^T)$ và $x x^T \mapsto \operatorname{diag}(x x^T, 1)$, với các vectơ đơn vị $x$ và $y$. Vậy chúng liên tục. Các kéo lùi của $\gamma$ qua chúng là $\mathrm{pr}_1^* \gamma^1_1 \oplus \mathrm{pr}_2^* \gamma^1_1$ và $\gamma^1_2 \oplus \varepsilon^1$. Theo công thức Whitney, $g_1^* w = (1 + a)(1 + b)$ và $g_2^* w = 1 + \alpha$. Do đó:

- $g_1^* w_1^2 = (a + b)^2 = a^2 + b^2 = 0$, và theo @cor:swhc-kunneth ta có $g_1^* w_2 = a b \neq 0$;
- $g_2^* w_1^2 = \alpha^2 \neq 0$, và $g_2^* w_2 = 0$.

Nếu $\lambda w_1^2 + \mu w_2 = 0$, thì $g_1^*$ cho $\mu = 0$, và $g_2^*$ cho $\lambda = 0$. Vậy $w_1^2$ và $w_2$ tạo thành một cơ sở của $H^2(G)$. Ngoài ra $w_1 \neq 0$, vì $g_2^* w_1 = \alpha$.

*Đối ngẫu.* Theo phần 1 của @prop:clsp-smooth, không gian $G$ là một đa tạp trơn compact $4$ chiều không có biên. Nó liên thông, vì nó có một ô $0$ chiều. Theo @prop:pdual-z2-orientable, nó có một $\mathbb{Z}/2$-định hướng, nên @thm:pdual-pairing áp dụng được với $R = \mathbb{Z}/2$. Các hệ thức $w_1^3 = 0$ và $w_2^2 = w_1^2 w_2$ cũng đúng trong $H^*(G)$. Vậy ma trận của phép ghép cặp trên $H^2(G)$, trong cơ sở $w_1^2, w_2$, là
$$ \begin{pmatrix} 0 & s \\ s & s \end{pmatrix} , \qquad s = \langle w_1^2 w_2, [G] \rangle . $$
Phép ghép cặp không suy biến, nên $s \neq 0$. Do đó $w_1^2 w_2 \neq 0$, và nó sinh ra $H^4(G)$. Khi đó $w_1 \cdot w_1 w_2 \neq 0$, nên $w_1 w_2 \neq 0$, và nó sinh ra $H^3(G)$.

*Kết luận.* Ảnh của $Q \to H^*(G)$ chứa $1$, $w_1$, $w_1^2$, $w_2$, $w_1 w_2$ và $w_1^2 w_2$, nên ánh xạ là toàn ánh ở mỗi bậc. Theo hai cận vừa nêu, $H^*(G)$ có số chiều $1, 1, 2, 1, 1$. Không gian $Q$ có số chiều không quá các số này, và nó ánh xạ lên $H^*(G)$. Vậy ánh xạ là một đẳng cấu ở mỗi bậc.
:::
