---
title: "Các số Stiefel-Whitney"
source: content/G11-characteristic-classes/02-stiefel-whitney/08-swhc-numbers.md
source_hash: "741399b1"
translator: agent
reviewed_by: ""
---

G9 hỏi những đa tạp đóng nào là biên của một đa tạp compact, và nó dùng đặc trưng Euler để chứng minh rằng $\mathbb{R}P^{2k}$ không là biên. Các lớp Stiefel-Whitney của phân thớ tiếp xúc cho nhiều bất biến loại này hơn nữa. Trong mục này, mọi đa tạp đều trơn, và mọi đồng điều và đối đồng điều đều có hệ số trong $\mathbb{Z}/2$. Theo @prop:clsp-bases, một đa tạp đóng $M$ là một đáy tốt, nên $TM$ có các lớp $w_i(M) = w_i(TM)$. Nó có lớp cơ bản $[M] \in H_n(M)$ của @thm:pdual-fundamental-class, kể cả khi $M$ không liên thông.

## Các số

Cho $n \geq 0$. Ở đây, một *phân hoạch* của $n$ là một danh sách $r = (r_1, \dots, r_n)$ gồm các số nguyên $r_i \geq 0$ với $r_1 + 2 r_2 + \cdots + n r_n = n$. Với $n = 0$, chỉ có danh sách rỗng.

::: definition def:swhc-numbers (Số Stiefel-Whitney) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có lớp cơ bản"}
Cho $M$ là một đa tạp đóng có số chiều $n$, và cho $r$ là một phân hoạch của $n$. Khi đó **số Stiefel-Whitney** $w_r[M]$ là
$$ w_r[M] = \langle w_1(M)^{r_1} \cdots w_n(M)^{r_n}, [M] \rangle \in \mathbb{Z}/2 . $$
:::

Đa tạp rỗng ở mỗi số chiều có mọi số bằng $0$, vì $H_n(\emptyset) = 0$. Ở số chiều $0$, đa tạp $M$ là một tập hữu hạn, và nó chỉ có một số, là $\langle 1, [M] \rangle$, tức số điểm modulo $2$. Với một hợp rời $M \sqcup M'$, phân thớ tiếp xúc thu hẹp thành $TM$ và $TM'$, và theo tính duy nhất trong @lem:pdual-compact ta có $[M \sqcup M'] = [M] + [M']$. Vậy $w_r[M \sqcup M'] = w_r[M] + w_r[M']$.

Cho $M$ liên thông. Theo @thm:coh-uct trên trường $\mathbb{Z}/2$, ta có $H^n(M) \cong \operatorname{Hom}(H_n(M), \mathbb{Z}/2)$, và $H_n(M) = \mathbb{Z}/2$ được sinh bởi $[M]$. Vậy lớp khác $0$ của $H^n(M)$ có giá trị $1$ trên $[M]$. Một số bằng $1$ khi và chỉ khi đơn thức của nó khác $0$ trong $H^n(M)$.

::: example ex:swhc-rp-numbers (Các không gian xạ ảnh) {lean="none: Mathlib không có lớp cơ bản và không có các lớp Stiefel-Whitney"}
Theo @prop:swhc-projective, ta có $w(\mathbb{R}P^n) = (1 + a)^{n+1}$.

1. Cho $n$ chẵn. Khi đó $w_n(\mathbb{R}P^n) = (n + 1) a^n = a^n$, và $w_1 = (n + 1) a = a$. Vậy $w_n[\mathbb{R}P^n] = w_1^n[\mathbb{R}P^n] = 1$.
2. Cho $n$ lẻ, và viết $n + 1 = 2^s m$ với $m$ lẻ và $s \geq 1$. Phép bình phương có tính cộng tính trong vành giao hoán $H^*(\mathbb{R}P^n)$, vì $2 = 0$. Vậy $(1 + a)^{2^s} = 1 + a^{2^s}$. Do đó $w(\mathbb{R}P^n) = (1 + a^{2^s})^m$, và $w_i = 0$ trừ khi $2^s$ chia hết $i$. Vì $n$ lẻ, mỗi đơn thức bậc $n$ khi đó có một nhân tử $w_i$ với $2^s \nmid i$. Vậy mọi số của $\mathbb{R}P^n$ đều bằng $0$.
:::

## Biên

Định lý của Pontryagin nói rằng mọi số của một biên đều bằng $0$. Chứng minh của nó cần một sự kiện về đồng điều: biên $M$ bằng $0$ trong đồng điều của $W$. Ta dùng một vành cổ để ở lại trong các đa tạp không có biên.

Cho $W$ là một đa tạp compact có số chiều $n + 1$ với biên $M$. Khi đó $M$ compact, vì nó đóng trong $W$, và nó là một đa tạp không có biên. Theo @thm:tubn-collar, có một vành cổ $\kappa \colon M \times [0, 1) \to W$. Đặt $W^\circ = W \setminus M$, một đa tạp không có biên. Với $0 < s < 1$, gọi $e_s \colon M \to W^\circ$ là ánh xạ $x \mapsto \kappa(x, s)$.

::: lemma lem:swhc-boundary-zero (Một biên bằng không trong đồng điều) {lean="none: Mathlib không có lớp cơ bản của một đa tạp"}
Trong tình huống này, $e_{s*} [M] = 0$ trong $H_n(W^\circ)$ với mọi $s \in (0, 1)$.
:::

Kế hoạch của chứng minh như sau.

1. Lớp cơ bản của $W^\circ$ trên một tập compact lớn $A$ có một biên $z$ trong đồng điều của vành cổ, và $z$ bằng $0$ trong $W^\circ$.
2. Ta đọc được lớp $z$ trong tích $M \times (0, 1)$.
3. Ở đó @lem:swhc-suspension biến $z$ thành một lớp của $H_n(M)$.
4. Các định hướng địa phương chứng tỏ rằng lớp này là $[M]$.

::: proof
*Bước 1.* Các ánh xạ $e_s$ đồng luân với nhau trong $W^\circ$, nên ta lấy $s = \tfrac18$. Với một khoảng $T \subseteq [0, 1)$, viết $\kappa_T = \kappa(M \times T)$. Tập $\kappa_{[0, 1/4)}$ mở trong $W$, nên $A = W \setminus \kappa_{[0, 1/4)}$ compact, và nó nằm trong $W^\circ$. Gọi $\mu_A \in H_{n+1}(W^\circ, W^\circ \setminus A)$ là lớp của $\mathbb{Z}/2$-định hướng của $W^\circ$, có được theo @prop:pdual-z2-orientable và phần 3 của @lem:pdual-compact. Ở đây $W^\circ \setminus A = N_-$ với $N_- = \kappa_{(0, 1/4)}$, như trong @fig:swhc-collar. Đặt $z = \partial \mu_A \in H_n(N_-)$. Theo dãy của cặp $(W^\circ, N_-)$, ảnh của $z$ trong $H_n(W^\circ)$ bằng $0$.

Phép chiếu $p \colon N_- \to M$, $\kappa(x, t) \mapsto x$, thỏa mãn $p e_{1/8} = \mathrm{id}$. Các ánh xạ $\kappa(x, t) \mapsto \kappa(x, (1 - r) t + r / 8)$ tạo thành một đồng luân trong $N_-$ từ $\mathrm{id}$ đến $e_{1/8} p$. Vậy $e_{1/8*}$ là nghịch đảo của $p_*$, và ta chỉ cần chứng tỏ rằng $p_* z = [M]$.

*Bước 2.* Đặt $P = \kappa_{(0, 1)}$, một tập con mở của $W^\circ$, và $C = \kappa_{[1/4, 3/4]}$, một tập con compact của $A$. Tập $W^\circ \setminus P = W \setminus \kappa_{[0, 1)}$ đóng và nằm trong tập mở $W^\circ \setminus C$. Vậy theo @thm:exc-excision, phép nhúng cho một đẳng cấu $H_{n+1}(P, P \setminus C) \to H_{n+1}(W^\circ, W^\circ \setminus C)$. Theo tính duy nhất, lớp $\mu^P_C$ của định hướng của $P$ đi tới $\mu_C$, và $\mu_A$ cũng đi tới $\mu_C$. Tập $W^\circ \setminus C$ là hợp của hai tập mở rời nhau $N_-$ và $Q = W^\circ \setminus \kappa_{(0, 3/4]}$. Vậy $H_n(W^\circ \setminus C) = H_n(N_-) \oplus H_n(Q)$, và $P \setminus C = N_- \sqcup N_+$ với $N_+ = \kappa_{(3/4, 1)} \subseteq Q$. Các ánh xạ biên giao hoán với các phép nhúng cặp. Vậy phần trong $N_-$ của $\partial \mu_C$ là $z$, và nó cũng là phần $\partial_-$ trong $N_-$ của $\partial \mu^P_C$. Do đó $z = \partial_-$.

*Bước 3.* Chứng minh của @lem:swhc-suspension cho nhiều hơn phát biểu của nó. Với một cặp $(Y, Y')$, gọi $D$ là ánh xạ biên của bộ ba $(I \times Y, \partial I \times Y \cup I \times Y', I \times Y')$, theo sau bởi phần tại $t = 0$ và phép chiếu lên $Y$. Khi đó
$$ D \colon H_{n+1}((I, \partial I) \times (Y, Y')) \to H_n(Y, Y') $$
là một đẳng cấu, và $D$ giao hoán với các ánh xạ cảm sinh bởi một ánh xạ cặp $(Y, Y') \to (Y_1, Y_1')$. Đặt $g(t) = \tfrac18 + \tfrac34 t$, và gọi $G \colon I \times M \to P$ là ánh xạ $G(t, x) = \kappa(x, g(t))$. Khi đó $G$ biến $\partial I \times M$ vào $P \setminus C$. Với $f(t) = \min(1, \max(0, 2t - \tfrac12))$, nhờ các đồng luân thẳng theo $t$, ánh xạ $\kappa(x, t) \mapsto (f(t), x)$ là một nghịch đảo của $G$ sai khác đồng luân cặp. Vậy $G_*$ là một đẳng cấu trên $H_{n+1}$, và $\mu^P_C = G_* \zeta$ với một $\zeta \in H_{n+1}((I, \partial I) \times M)$ nào đó. Đầu $t = 0$ đi vào $N_-$, và $p \, G(0, x) = x$. Vậy $D \zeta = p_* \partial_- = p_* z$.

*Bước 4.* Cho $x \in M$, và gọi $\zeta_x$ là ảnh của $\zeta$ trong $H_{n+1}((I, \partial I) \times (M, M \setminus x))$. Điểm $q = G(\tfrac12, x)$ nằm trong $C$. Ánh xạ $G$ biến cặp $(I, \partial I) \times (M, M \setminus x)$ vào $(P, P \setminus q)$, và nó biến $\zeta_x$ thành ảnh của $\mu^P_C$ trong $H_{n+1}(P, P \setminus q)$. Ảnh này là định hướng địa phương tại $q$, và nó khác $0$. Vậy $\zeta_x \neq 0$, và $D \zeta_x \neq 0$ trong $H_n(M, M \setminus x) = \mathbb{Z}/2$. Theo tính tự nhiên, $D \zeta_x$ là ảnh của $p_* z$. Vậy $p_* z$ và $[M]$ có cùng ảnh tại mỗi $x \in M$, và phần 2 của @lem:pdual-compact với $A = M$ cho $p_* z = [M]$.
:::

::: figure fig:swhc-collar {fig=g11-swhc-collar width=0.9}
Một đa tạp $W$ với biên $M$ và một vành cổ. Tập compact $A$ là toàn bộ $W$ ở ngoài dải mỏng $N_-$ sát biên. Lớp cơ bản của $W^\circ$ trên $A$ có biên nằm trong $N_-$, và biên này là một bản sao của $[M]$. Dải $C$ và điểm $q$ là dải và điểm của các Bước 2 và 4.
:::

::: proposition prop:swhc-boundary (Mọi số của một biên bằng không) {lean="none: Mathlib không có lớp cơ bản và không có các lớp Stiefel-Whitney"}
Nếu một đa tạp đóng $M$ là biên của một đa tạp compact, thì mọi số Stiefel-Whitney của nó đều bằng $0$. Vậy các đa tạp cobordant có cùng các số, và mỗi $w_r$ cho một đồng cấu $\mathfrak{N}_n \to \mathbb{Z}/2$.
:::

::: proof
Cho $M = \partial W$, và dùng các ký hiệu của @lem:swhc-boundary-zero với $s = \tfrac12$. Vi phân của $\kappa$ tại $(x, s)$ là một đẳng cấu $T_x M \oplus \mathbb{R} \to T_{e_s(x)} W^\circ$. Vậy $(v, c) \mapsto d\kappa_{(x, s)}(v, c)$ là một đồng cấu phân thớ trơn $TM \oplus \varepsilon^1 \to e_s^* TW^\circ$, và nó là một đẳng cấu trên mỗi thớ. Theo @lem:vbd-fibrewise-iso, nó là một đẳng cấu. Theo @prop:clsp-bases, đa tạp $W^\circ$ là một đáy tốt. Theo @thm:swhc-axioms, ta có $w(M) = w(TM \oplus \varepsilon^1) = e_s^* w(TW^\circ)$. Vậy với một phân hoạch $r$ của $n$, đơn thức của $w(M)$ là $e_s^* y$, trong đó $y$ là cùng đơn thức đó theo các lớp $w_i(TW^\circ)$. Khi đó
$$ w_r[M] = \langle e_s^* y, [M] \rangle = \langle y, e_{s*} [M] \rangle = 0 $$
theo @lem:swhc-boundary-zero. Nếu $M$ và $M'$ cobordant, thì $M \sqcup M'$ là một biên, nên $w_r[M] + w_r[M'] = 0$. Theo công thức cho hợp rời, $w_r$ là một đồng cấu trên nhóm $\mathfrak{N}_n$ của @thm:cobd-group.
:::

Theo @ex:swhc-rp-numbers, với $n$ chẵn thì $\mathbb{R}P^n$ không là biên, như G9 đã chứng minh bằng đặc trưng Euler. Với $n$ lẻ, mọi số của $\mathbb{R}P^n$ đều bằng $0$. Mệnh đề đảo của @prop:swhc-boundary là định lý của Thom, phần 1 của @thm:cobd-numbers, mà G9 phát biểu không kèm chứng minh [@thom1954]. Theo định lý đó, $\mathbb{R}P^n$ là một biên với mọi $n$ lẻ. Với $n = 3$, G9 dựng một đa tạp như thế trong @ex:cobd-rp3.

## Số chiều bốn

Với các đa tạp đóng $M$ và $N$, theo @lem:vbd-fibrewise-iso, vi phân của hai phép chiếu cho một đẳng cấu $T(M \times N) \cong \mathrm{pr}_M^* TM \oplus \mathrm{pr}_N^* TN$. Vậy theo công thức tổng Whitney
$$ w(M \times N) = \mathrm{pr}_M^* w(M) \smile \mathrm{pr}_N^* w(N) . $$ {#eq:swhc-product-classes}

Các phân hoạch của $4$ cho năm số $w_1^4$, $w_1^2 w_2$, $w_1 w_3$, $w_2^2$ và $w_4$.

::: proposition prop:swhc-n4 (Hai đa tạp số chiều bốn) {lean="none: Mathlib không có lớp cơ bản và không có các lớp Stiefel-Whitney"}
Các số $(w_1^4, w_1^2 w_2, w_1 w_3, w_2^2, w_4)$ là $(1, 0, 0, 0, 1)$ với $\mathbb{R}P^4$ và $(0, 0, 0, 1, 1)$ với $\mathbb{R}P^2 \times \mathbb{R}P^2$. Vậy $[\mathbb{R}P^4]$, $[\mathbb{R}P^2 \times \mathbb{R}P^2]$ và tổng của chúng là ba phần tử khác nhau và khác $0$ của $\mathfrak{N}_4$, và $\mathfrak{N}_4$ có ít nhất bốn phần tử.
:::

::: proof
Các hệ số $\binom{5}{i}$ với $i = 0, \dots, 4$ là $1, 5, 10, 10, 5$. Vậy $w(\mathbb{R}P^4) = 1 + a + a^4$, với $w_2 = w_3 = 0$. Các đơn thức $w_1^4$ và $w_4$ bằng $a^4 \neq 0$, và ba đơn thức còn lại chứa $w_2$ hoặc $w_3$.

Đặt $M = \mathbb{R}P^2 \times \mathbb{R}P^2$, và gọi $a$ và $b$ là các kéo lùi của các phần tử sinh từ hai nhân tử. Theo @cor:swhc-kunneth và @thm:cup-projective, các lớp $a^i b^j$ với $0 \leq i, j \leq 2$ tạo thành một cơ sở của $H^*(M)$, và $H^*(M) = (\mathbb{Z}/2)[a, b] / (a^3, b^3)$. Không gian $M$ liên thông, nên $a^2 b^2$ có giá trị $1$ trên $[M]$. Theo @eq:swhc-product-classes,
$$ w(M) = (1 + a + a^2)(1 + b + b^2) , $$
nên $w_1 = a + b$, $w_2 = a^2 + ab + b^2$, $w_3 = a^2 b + a b^2$ và $w_4 = a^2 b^2$. Modulo $2$ và với $a^3 = b^3 = 0$, ta có:

- $w_1^4 = a^4 + b^4 = 0$;
- $w_1^2 w_2 = (a^2 + b^2)(a^2 + ab + b^2) = a^2 b^2 + a^2 b^2 = 0$;
- $w_1 w_3 = (a + b)(a^2 b + a b^2) = a^2 b^2 + a^2 b^2 = 0$;
- $w_2^2 = a^4 + a^2 b^2 + b^4 = a^2 b^2$, và $w_4 = a^2 b^2$.

Hai danh sách khác nhau, và không danh sách nào bằng $0$. Tổng $(1, 0, 0, 1, 0)$ của chúng thuộc về tổng của hai lớp. Theo @prop:swhc-boundary, ba lớp này khác nhau và khác $0$.
:::

Điều này trả lời @exr:cobd-rp4 của G9 với các chứng minh đầy đủ. Định lý của Thom còn nói nhiều hơn: hai đa tạp cobordant khi và chỉ khi mọi số của chúng bằng nhau. Ở đây ta không tính cấp của $\mathfrak{N}_4$. Ta chỉ chứng minh cận dưới bốn.

::: check chk:swhc-numbers

1. Các số Stiefel-Whitney của $S^n$ với $n \geq 1$ là gì? Điều này có khớp với một đa tạp mà $S^n$ là biên của nó không?
2. Hãy chứng tỏ rằng mọi số của $\mathbb{R}P^5$ đều bằng $0$.
3. Đa tạp $\mathbb{R}P^4 \sqcup (\mathbb{R}P^2 \times \mathbb{R}P^2)$ có là một biên không?
:::
