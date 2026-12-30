---
title: "Lời giải"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/solutions.md
source_hash: "e2d8cd27"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stch-opening
1. Giả sử $g$ liên tục trên $[0, 1]$ và $g = f$ trên $(0, 1)$. Các điểm $s_n = 1/(2 \pi n + \pi/2)$ và $t_n = 1/(2 \pi n + 3 \pi/2)$ dần về $0$, với $f(s_n) = 1$ và $f(t_n) = -1$. Tính liên tục tại $0$ cho $g(0) = 1$ và $g(0) = -1$, điều này sai.
2. Lấy $f(t) = t$. Hàm này mở rộng lên $[0, 1]$ theo cùng công thức. Cả hai đầu $t \to 0$ và $t \to 1$ đều tiến tới điểm $(1, 0)$ của đường tròn, nên một mở rộng $g$ lên $S^1$ sẽ có $g(1, 0) = \lim_{t \to 0} t = 0$ và $g(1, 0) = \lim_{t \to 1} t = 1$.
3. Mỗi lân cận của $\infty$ chứa mọi $n$ trừ hữu hạn số. Vậy một mở rộng liên tục $\bar{a}$ có $a_n \to \bar{a}(\infty)$. Dãy $(-1)^n$ không hội tụ.
:::

::: answer chk:stch-compactifications
1. Cho $g \colon [0, 1] \to S^1$ là một phép đồng phôi với $g \circ e_1 = e_2$. Nó ánh xạ $e_1((0, 1))$ lên $e_2((0, 1))$, nên nó ánh xạ song ánh phần dư $\{ 0, 1 \}$ lên phần dư của $S^1$, một tập chỉ có một điểm. Điều này sai.
2. $Z(\sin \pi x) = \mathbb{Z}$, và $Z(\max(-x, 0)) = [0, \infty)$.
3. Giả sử $\{ \omega_1 \} = Z(f)$. Khi đó $\{ \omega_1 \} = \bigcap_n U_n$ với các tập mở $U_n = \{ \lvert f \rvert < \frac1n \}$. Mỗi $U_n$ chứa một khoảng $(\alpha_n, \omega_1]$ với $\alpha_n < \omega_1$. Cận trên đúng $\alpha$ của các số $\alpha_n$ là đếm được, nên $\alpha + 1 < \omega_1$. Nhưng $\alpha + 1$ nằm trong mỗi khoảng $(\alpha_n, \omega_1]$, nên nằm trong $\bigcap_n U_n$. Điều này sai.
:::

::: answer chk:stch-z-ultrafilters
1. $X = Z(0)$ thuộc $p_x$, còn $\varnothing$ thì không. Nếu $x \in Z_1$ và $x \in Z_2$ thì $x \in Z_1 \cap Z_2$; nếu $x \in Z \subseteq Z'$ thì $x \in Z'$. Nếu $x \in Z_1 \cup Z_2$ thì $x \in Z_1$ hoặc $x \in Z_2$, nên $p_x$ là nguyên tố.
2. $\bar{f}(p) = 1$. Đặt $S_k = \{ 1/(2 \pi n + \pi/2) : n \ge k \}$. Khi đó $f = 1$ trên $S_k$, nên với mỗi $\varepsilon > 0$, tập không điểm $f^{-1}([1 - \varepsilon, 1 + \varepsilon])$ chứa $S_k \in p$, và do đó nó thuộc $p$. Theo tính duy nhất trong @thm:stch-z-construction, phần 3, ta có $\bar{f}(p) = 1$.
3. Mỗi tập là một tập không điểm, nên $X \setminus Z$ cũng vậy. Một z-siêu lọc $p$ chứa $X = Z \cup (X \setminus Z)$, nên nó chứa $Z$ hoặc $X \setminus Z$ (@lem:stch-z-ultra, phần 3), và không chứa cả hai, vì hai tập này rời nhau. Vậy phần bù của $\hat{Z}$ là tập đóng $(X \setminus Z)^{\wedge}$, và $\hat{Z}$ mở.
:::

::: answer chk:stch-c-star
1. Trong $\beta \mathbb{R}$, chúng không giao nhau: hai tập $A = \mathbb{N}$ và $B = \{ n + \frac{1}{n+2} : n \in \mathbb{N} \}$ đóng và rời nhau trong không gian chuẩn tắc $\mathbb{R}$, nên chúng tách hoàn toàn (@thm:ury-urysohn), và @thm:stch-c-star, phần 3, cho $\overline{A} \cap \overline{B} = \varnothing$. Trong $[-\infty, \infty]$, cả hai bao đóng đều chứa $+\infty$, vì cả hai dãy đều dần tới $+\infty$.
2. Trong một không gian rời rạc, mỗi tập đều đóng, nên bao đóng của một tập mở là chính tập đó, và nó mở. Trong $\mathbb{R}$, bao đóng của tập mở $(0, 1)$ là $[0, 1]$, và tập này không mở.
3. Không. Các số hạng của dãy đôi một khác nhau, nên dãy không là hằng kể từ một chỉ số nào đó, và @prop:stch-no-sequences nói rằng dãy không hội tụ.
:::

::: answer chk:stch-beta-n-size
1. Cho $k_1, \dots, k_n$ và $l_1, \dots, l_m$ đôi một khác nhau. Với mỗi $N$ lớn hơn tất cả các số đó, số $2^{k_1} + \dots + 2^{k_n} + 2^N$ có các chữ số nhị phân thứ $k_i$ bằng $1$ và các chữ số nhị phân thứ $l_j$ bằng $0$. Các số này đôi một khác nhau, nên tổ hợp Boole là vô hạn.
2. Với $F = \{ 0, 1 \}$: cặp $(F, \{ \{ 0 \}, \{ 1 \} \})$ thuộc $X_A \cap X_B$, vì $A \cap F = \{ 0 \}$ và $B \cap F = \{ 1 \}$. Cặp $(F, \{ \{ 0 \} \})$ thuộc $X_A \setminus X_B$.
3. Các điểm của $\mathbb{N}^*$ là các siêu lọc tự do. Một siêu lọc chứa các tập đối hữu hạn thì không chứa tập hữu hạn nào, vì phần bù của một tập hữu hạn là đối hữu hạn, nên nó là tự do. Nếu không có các tập đối hữu hạn, bộ lọc có thể nằm trong một siêu lọc chính, và đó là một điểm của $\mathbb{N}$.
:::

::: answer chk:stch-half-line
1. Cho $E$ và $O$ là tập các số chẵn và tập các số lẻ. Các tập $\hat{E}$ và $\hat{O}$ mở, rời nhau và phủ $\beta \mathbb{N}$, nên $\hat{E} \cap \mathbb{N}^*$ và $\hat{O} \cap \mathbb{N}^*$ mở trong $\mathbb{N}^*$, rời nhau và phủ $\mathbb{N}^*$. Mỗi tập đều khác rỗng: $E$ cùng các tập đối hữu hạn có tính chất giao hữu hạn, nên chúng nằm trong một siêu lọc tự do, và với $O$ cũng vậy.
2. Tập $[0, n)$ mở trong $H$, và $H$ mở trong $\beta H$, vì $H$ compact địa phương. Một tập mở của một không gian con mở thì mở trong toàn không gian.
3. Ánh xạ $t \mapsto t / (1 - t)$ là một phép đồng phôi $h$ từ $[0, 1)$ lên $H$. Khi đó $(\beta H, \iota \circ h)$ có tính chất mở rộng đối với $[0, 1)$: một ánh xạ $f$ trên $[0, 1)$ mở rộng thành mở rộng của $f \circ h^{-1}$. Theo @thm:tych-stone-cech, phần dư của $\beta [0, 1)$ đồng phôi với $H^*$, và theo @prop:stch-half-line, $H^*$ là một continuum Hausdorff.
:::

::: answer chk:stch-wallman
1. Một siêu lọc đóng $p$ là một họ các tập đóng có tính chất giao hữu hạn, nên theo @thm:tcpt-fip có $x \in \bigcap p$. Khi đó $p \subseteq \iota(x)$, và $\iota(x)$ là một bộ lọc đóng, nên theo tính cực đại, $p = \iota(x)$.
2. Nếu $g \colon [0, \omega_1] \to W$ liên tục với $g = \mathrm{id}$ trên $W$ thì $g([0, \omega_1]) = W$ compact. Nhưng $W$ không compact (@prop:tcpt-omega-one). Không có mâu thuẫn nào: tính chất mở rộng của @def:tych-stone-cech chỉ dành cho các ánh xạ vào không gian Hausdorff compact, và $W$ không compact.
3. Theo @thm:stch-omega-one, phần 1, $f$ hằng trên $[\alpha, \omega_1)$ với một $\alpha$ nào đó. Tập $[0, \alpha]$ đóng trong không gian compact $[0, \omega_1]$, nên nó compact, và $f$ bị chặn trên tập đó.
:::

::: answer chk:stch-set-theory
1. Các tập $\hat{A} \cap \mathbb{N}^*$ với $A \subseteq \mathbb{N}$ tạo thành một cơ sở của $\mathbb{N}^*$, vì các tập $\hat{A}$ tạo thành một cơ sở của $\beta \mathbb{N}$. Có $\mathfrak{c}$ tập $A$.
2. Đặt $\sigma(n) = n + 1$ và cho $h$ là phép đồng phôi cảm sinh. Nếu $E \in p$ thì $\sigma(E)$ là một tập các số lẻ, nên $O \in h(p)$. Nếu $O \in p$ thì $\sigma(O)$ là một tập các số chẵn, nên $E \in h(p)$. Mỗi $p \in \mathbb{N}^*$ chứa đúng một trong hai tập $E$ và $O$, và $h(p)$ chứa tập còn lại, nên $h(p) \ne p$. Vì $h$ là một song ánh của $\mathbb{N}^*$ ánh xạ mỗi tập trong hai tập này vào tập kia nên nó ánh xạ $\hat{E} \cap \mathbb{N}^*$ lên $\hat{O} \cap \mathbb{N}^*$.
:::

::: answer chk:stch-next
1. Các tập $X \setminus U$ và $X \setminus V$ đóng, và chúng rời nhau vì $U \cup V = X$. Vì $X$ chuẩn tắc nên @thm:stch-c-star, phần 4, cho thấy giao của các bao đóng của chúng là bao đóng của $\varnothing$, tức là tập rỗng.
:::

## Bài tập

::: solution exr:stch-zero-g-delta
$Z(f) = f^{-1}(\{ 0 \})$ đóng, vì $\{ 0 \}$ đóng. Một điểm $x$ thuộc $Z(f)$ khi và chỉ khi $\lvert f(x) \rvert < \frac1n$ với mọi $n \ge 1$, và mỗi tập $\{ \lvert f \rvert < \frac1n \}$ là tập mở. Lấy phần bù, tập đối không điểm $X \setminus Z(f)$ là hợp của các tập đóng $\{ \lvert f \rvert \ge \frac1n \}$.
:::

::: solution exr:stch-metric-zero
Với $x, y \in X$ và $z \in F$, ta có $d(x, F) \le d(x, z) \le d(x, y) + d(y, z)$. Lấy cận dưới đúng theo $z$, ta được $d(x, F) \le d(x, y) + d(y, F)$, và do tính đối xứng, $\lvert d(x, F) - d(y, F) \rvert \le d(x, y)$. Vậy ánh xạ này liên tục. Nó bằng $0$ tại $x$ khi và chỉ khi có các điểm $z_k \in F$ với $d(x, z_k) \to 0$, nghĩa là khi $x \in \overline{F} = F$. Tập rỗng là $Z(1)$.

Nếu $A$ và $B$ rời nhau, đóng và khác rỗng thì $d(x, A) + d(x, B) > 0$ với mỗi $x$, vì nếu không thì $x \in A \cap B$. Vậy $h$ liên tục, có giá trị trong $[0, 1]$, $h = 0$ trên $A$ và $h = 1$ trên $B$. Nếu $A = \varnothing$, hãy lấy $h = 1$; nếu $B = \varnothing$, hãy lấy $h = 0$.
:::

::: solution exr:stch-compact
Ánh xạ đồng nhất là một phép nhúng có ảnh trù mật, và $X$ compact và Hausdorff. Một ánh xạ liên tục $f \colon X \to K$ là mở rộng của chính nó, và đó là mở rộng duy nhất, vì một mở rộng phải trùng với $f$ trên toàn bộ $X$. Vậy $(X, \mathrm{id})$ thỏa mãn @def:tych-stone-cech.

Cho $(K, e)$ là một compact hóa. Tập $e(X)$ compact, nên nó đóng trong không gian Hausdorff $K$, và nó trù mật, nên $e(X) = K$. Khi đó $e$ là một song ánh liên tục từ một không gian compact lên một không gian Hausdorff, nên nó là một phép đồng phôi (@thm:tcpt-homeomorphism), và điều này chỉ ra rằng $(K, e)$ tương đương với $(X, \mathrm{id})$.
:::

::: solution exr:stch-n-in-r
Cho $a \colon \mathbb{N} \to \mathbb{R}$, đặt $g(x) = a_0$ với $x \le 0$ và $g(x) = a_n + (x - n)(a_{n+1} - a_n)$ với $n \le x \le n + 1$. Các công thức trùng nhau tại các số nguyên, và mỗi điểm có một lân cận giao nhiều nhất là hai trong các mảnh đóng. Vậy $g$ liên tục, và $g = a$ trên $\mathbb{N}$. Do đó $\mathbb{N}$ nhúng C, và nói riêng, nhúng C*. Không gian $\mathbb{R}$ là không gian mêtric, nên nó là một không gian Tychonoff, và @cor:stch-closure-beta nói rằng $\overline{\mathbb{N}} \subseteq \beta \mathbb{R}$ là một compact hóa Stone-Čech của $\mathbb{N}$.
:::

::: solution exr:stch-discrete-z
Với $A \subseteq X$, hàm chỉ thị $\chi$ của $X \setminus A$ liên tục, vì $X$ rời rạc, và $Z(\chi) = A$. Vậy $\mathcal{Z}(X)$ là họ tất cả các tập con, và @def:stch-z-filter trở thành định nghĩa của một bộ lọc. Khi đó các z-bộ lọc cực đại là các bộ lọc cực đại, tức là các siêu lọc, và $p_x = \{ A : x \in A \}$ là siêu lọc chính của $x$.

Với $X = \mathbb{N}$, tập $\hat{A}$ là như nhau trong cả hai mô hình. Trong tôpô của @thm:tych-beta-n, mỗi tập $\hat{A}$ đóng, nên mỗi giao của các tập $\hat{A}$ đóng trong tôpô đó: mỗi tập đóng của z-tôpô là tập đóng trong tôpô của G1. Ngược lại, mỗi siêu lọc chứa đúng một trong hai tập $A$ và $\mathbb{N} \setminus A$, nên phần bù của $\hat{A}$ là $(\mathbb{N} \setminus A)^{\wedge}$, một tập đóng trong z-tôpô. Vậy $\hat{A}$ mở trong z-tôpô, và mỗi hợp của các tập $\hat{A}$ cũng vậy, mà các hợp này chính là các tập mở của tôpô của G1. Hai tôpô bằng nhau, và hai ánh xạ $n \mapsto p_n$ bằng nhau.
:::

::: solution exr:stch-beta-q
Ánh xạ $j$ là hợp thành của phép nhúng $\mathbb{Q} \to \mathbb{R}$ và phép nhúng $\iota \colon \mathbb{R} \to \beta \mathbb{R}$, nên nó là một phép nhúng. Vì $\iota$ liên tục nên $\iota(\mathbb{R}) = \iota(\overline{\mathbb{Q}}) \subseteq \overline{j(\mathbb{Q})}$, và $\iota(\mathbb{R})$ trù mật. Vậy $j(\mathbb{Q})$ trù mật, và $(\beta \mathbb{R}, j)$ là một compact hóa của $\mathbb{Q}$.

Hàm $f$ bị chặn. Nó liên tục trên $\mathbb{Q}$, vì $\sqrt{2} \notin \mathbb{Q}$: trên tập các số hữu tỉ $r$ với $\lvert r - q \rvert < \lvert q - \sqrt{2} \rvert$, hàm này hằng. Giả sử $g \colon \beta \mathbb{R} \to \mathbb{R}$ liên tục với $g \circ j = f$. Khi đó $g \circ \iota$ liên tục trên $\mathbb{R}$ và bằng $f$ trên $\mathbb{Q}$. Với các số hữu tỉ $q_k \uparrow \sqrt{2}$ và $r_k \downarrow \sqrt{2}$, ta được $g(\iota(\sqrt{2})) = \lim f(q_k) = 0$ và $g(\iota(\sqrt{2})) = \lim f(r_k) = 1$. Điều này sai. Vậy $j(\mathbb{Q})$ không nhúng C* trong $\beta \mathbb{R}$, và theo @prop:stch-c-star-criterion, $(\beta \mathbb{R}, j)$ không phải là một compact hóa Stone-Čech của $\mathbb{Q}$. Theo @prop:stch-order, phần 2, $(\beta \mathbb{Q}, \iota) \ge (\beta \mathbb{R}, j)$, và hai compact hóa này không tương đương, vì $(\beta \mathbb{R}, j)$ không phải là một compact hóa Stone-Čech của $\mathbb{Q}$.
:::

::: solution exr:stch-wallman-n
Trong một không gian rời rạc, mỗi tập đều đóng. Vậy một bộ lọc đóng là một bộ lọc, một siêu lọc đóng là một siêu lọc, $w \mathbb{N}$ là tập $\beta \mathbb{N}$ các siêu lọc, và $F^w = \{ p : F \in p \} = \hat{F}$. Ngoài ra $\iota(n) = \{ F : n \in F \}$ là siêu lọc chính của $n$. Các tập đóng của $w \mathbb{N}$ là các giao của những tập $\hat{F}$. Như trong lời giải của @exr:stch-discrete-z, đây chính là các tập đóng của tôpô của @thm:tych-beta-n, vì phần bù của $\hat{F}$ là $(\mathbb{N} \setminus F)^{\wedge}$.
:::

::: solution exr:stch-countable-discrete
1. Vì $P_n$ vô hạn nên $P_n$ cùng các tập đối hữu hạn có tính chất giao hữu hạn. Vậy chúng nằm trong một siêu lọc (@thm:club-ultrafilter-exists), siêu lọc này tự do và chứa $P_n$. Do đó $\hat{P}_n \cap \mathbb{N}^*$ khác rỗng. Các tập $\hat{P}_n$ rời nhau, vì một siêu lọc không chứa hai tập rời nhau, nên các điểm $d_n$ đôi một khác nhau. Mỗi tập $\hat{P}_n$ mở và chỉ giao $D$ tại $d_n$, nên $D$ rời rạc.

2. Vì $d_n$ cô lập trong $D$ và các tập $\hat{A}$ tạo thành một cơ sở nên có $A_n \subseteq \mathbb{N}$ với $\hat{A}_n \cap D = \{ d_n \}$: vậy $A_n \in d_n$, và $A_n \notin d_m$ với $m \ne n$. Đặt $B_n = A_n \setminus (A_1 \cup \dots \cup A_{n-1})$. Với $k < n$ ta có $A_k \notin d_n$, nên $\mathbb{N} \setminus A_k \in d_n$, và $B_n \in d_n$. Với $k < n$, tập $B_n$ không giao $A_k \supseteq B_k$, nên các tập $B_n$ rời nhau.

Cho $g \colon D \to [a, b]$ là một hàm; hàm này liên tục, vì $D$ rời rạc. Định nghĩa $h \colon \mathbb{N} \to [a, b]$ bởi $h(m) = g(d_n)$ với $m \in B_n$, và $h(m) = a$ khi $m$ không thuộc tập $B_n$ nào. Cho $\bar{h} \colon \beta \mathbb{N} \to [a, b]$ là mở rộng liên tục của nó (@thm:tych-beta-n). Mỗi lân cận cơ sở $\hat{C}$ của $d_n$ có $C \cap B_n \in d_n$, nên $C \cap B_n$ khác rỗng, và $\hat{C}$ chứa một điểm của $B_n$. Vậy $d_n$ thuộc bao đóng của $B_n$. Tập đóng $\bar{h}^{-1}(g(d_n))$ chứa $B_n$, nên nó chứa $d_n$: $\bar{h}(d_n) = g(d_n)$. Do đó thu hẹp của $\bar{h}$ về $\overline{D}$ mở rộng $g$, và $D$ nhúng C* trong $\overline{D}$.

Tập $\overline{D}$ đóng trong $\beta \mathbb{N}$, nên nó compact và Hausdorff. Ánh xạ $e(n) = d_n$ là một song ánh từ không gian rời rạc $\mathbb{N}$ lên không gian rời rạc $D$, nên nó là một phép nhúng, và ảnh của nó trù mật trong $\overline{D}$. Theo @prop:stch-c-star-criterion, $(\overline{D}, e)$ là một compact hóa Stone-Čech của $\mathbb{N}$.

3. Theo @thm:tych-stone-cech, $\overline{D}$ đồng phôi với $\beta \mathbb{N}$. Vì $\mathbb{N}^*$ đóng (@thm:stch-beta-n-size, phần 3) và chứa $D$ nên nó chứa $\overline{D}$.
:::

::: solution exr:stch-independent-kappa
Cho $[\kappa]^n$ là tập các tập con của $\kappa$ có $n$ phần tử. Mỗi tập như vậy là tập giá trị của một ánh xạ $n \to \kappa$, nên $\lvert [\kappa]^n \rvert \le \kappa^n = \kappa$ với $n \ge 1$, theo định lý Hessenberg $\kappa \cdot \kappa = \kappa$ (@thm:crd-hessenberg) và quy nạp. Theo cận của một hợp (@thm:crd-union-bound), tập các tập con hữu hạn có nhiều nhất $\aleph_0 \cdot \kappa = \kappa$ phần tử, và các tập một phần tử cho thấy nó có ít nhất $\kappa$ phần tử.

Cho $P_\kappa$ là tập các cặp $(F, \mathcal{A})$, với $F$ là một tập con hữu hạn của $\kappa$ và $\mathcal{A}$ là một họ các tập con của $F$. Với mỗi $F$ có hữu hạn họ $\mathcal{A}$, nên $\lvert P_\kappa \rvert = \kappa$. Với $A \subseteq \kappa$, đặt $X_A = \{ (F, \mathcal{A}) \in P_\kappa : A \cap F \in \mathcal{A} \}$. Chứng minh của @thm:stch-beta-n-size, phần 1, đúng nguyên văn. Với các tập đôi một khác nhau $A_1, \dots, A_n, B_1, \dots, B_m$, chọn một tập hữu hạn $F_0$ chứa một điểm của mỗi hiệu đối xứng. Với mỗi tập hữu hạn $F \supseteq F_0$, cặp $(F, \{ A_1 \cap F, \dots, A_n \cap F \})$ thuộc mỗi tập $X_{A_i}$ và không thuộc tập $X_{B_j}$ nào, và có vô hạn tập $F$ như vậy. Vậy $2^\kappa$ tập $X_A$ đôi một khác nhau và tạo thành một họ độc lập trên $P_\kappa$, và một song ánh chuyển họ này sang $\kappa$.

Với mỗi $\varphi \colon \mathcal{P}(\kappa) \to \{ 0, 1 \}$, các tập $X_A$ với $\varphi(A) = 1$ và các tập $P_\kappa \setminus X_A$ với $\varphi(A) = 0$ có tính chất giao hữu hạn, nên chúng nằm trong một siêu lọc $u_\varphi$ (@thm:club-ultrafilter-exists). Các ánh xạ khác nhau cho các siêu lọc khác nhau, như trong phần 2 của định lý. Vậy có ít nhất $2^{2^\kappa}$ siêu lọc. Mỗi siêu lọc là một tập con của $\mathcal{P}(\kappa)$, nên có nhiều nhất $2^{2^\kappa}$ siêu lọc, và định lý Schröder-Bernstein cho đẳng thức.
:::

::: solution exr:stch-first-countable
Giả sử $V_1, V_2, \dots$ tạo thành một cơ sở lân cận tại $p \in \mathbb{N}^*$. Mỗi $V_n$ chứa một tập cơ sở $\hat{C}_n$ với $C_n \in p$. Đặt $A_n = C_1 \cap \dots \cap C_n$. Khi đó $A_n \in p$ và $\hat{A}_n \subseteq V_n$, nên các tập giảm dần $\hat{A}_n$ cũng tạo thành một cơ sở tại $p$. Mỗi $A_n$ vô hạn, vì $p$ tự do. Chọn các số $a_1 < a_2 < \cdots$ với $a_n \in A_n$. Với mỗi $k$ và mỗi $n \ge k$, ta có $a_n \in A_n \subseteq A_k$, nên $a_n \in \hat{A}_k$. Do đó dãy $(a_n)$ hội tụ về $p$. Dãy này không là hằng kể từ một chỉ số nào đó, trái với @prop:stch-no-sequences.

Tại một điểm $n \in \mathbb{N}$, tập $\{ n \}$ mở, nên $\beta \mathbb{N}$ đếm được thứ nhất tại một điểm khi và chỉ khi điểm đó thuộc $\mathbb{N}$.
:::

::: solution exr:stch-patterns-compute
1. `Pairs(n)` cho $2, 6, 26, 318$ cặp với $n = 0, 1, 2, 3$. Một tập $F$ có $k$ phần tử có $2^k$ tập con và $2^{2^k}$ họ $\mathcal{A}$, và có $\binom{n}{k}$ tập $F$ như vậy. Với $n = 3$, ta được $2 + 3 \cdot 4 + 3 \cdot 16 + 256 = 318$.
2. Chương trình tìm thấy $2, 4, 16, 256$ mẫu, tức là $2^{2^n}$, số lớn nhất mà $2^n$ tập cho phép. Một mẫu được cho bởi họ $\mathcal{A}$ các tập $A$ có câu trả lời là “có”. Cặp $(\{ 0, \dots, n - 1 \}, \mathcal{A})$ cho mẫu đó, vì $A \cap F = A$ với các tập $A$ này.
3. `Witness` trả về $F_0 = \{ 0, 1 \}$ và $\mathcal{A} = \{ \{ 0 \}, \{ 1 \} \}$ (trong mã, `Pair{F: 3, Fam: 6}`), với `ok` bằng true. Kiểm tra bằng tay: các điểm nhỏ nhất của các hiệu đối xứng $A \triangle B = \{ 0, 1 \}$, $A \triangle C = \{ 1 \}$ và $B \triangle C = \{ 0 \}$ là $0, 1, 0$. Các vết của $A$ và $B$ trên $F_0$ là $\{ 0 \}$ và $\{ 1 \}$, chúng thuộc $\mathcal{A}$, còn vết $\{ 0, 1 \}$ của $C$ thì không.
4. Cho $Y_1, \dots, Y_m$ độc lập trên một tập hữu hạn $S$. Với mỗi $\varepsilon \in \{ 0, 1 \}^m$, cho $S_\varepsilon$ là giao của các tập $Y_i$ với $\varepsilon_i = 1$ và các tập $S \setminus Y_i$ với $\varepsilon_i = 0$. Các tập $S_\varepsilon$ này, có $2^m$ tập, khác rỗng và rời nhau, nên $\lvert S \rvert \ge 2^m$. Trên $S = \{ 0, \dots, 2^m - 1 \}$, các tập $Y_i = \{ s : \text{chữ số nhị phân thứ } i \text{ của } s \text{ là } 1 \}$ độc lập, và mỗi $S_\varepsilon$ chỉ có một điểm. Vậy $2^m$ là lực lượng nhỏ nhất. Với $n = 3$ ta có $m = 8$, và lực lượng nhỏ nhất là $256$. Theo phần 2, chỉ riêng $256$ cặp với $F = \{ 0, 1, 2 \}$ đã cho đủ mọi mẫu, và $62$ cặp còn lại không thêm mẫu nào.
:::

::: solution exr:stch-two-components
Đặt $P = [1, \infty)$ và $N = (-\infty, -1]$. Bao đóng của một hợp hữu hạn là hợp của các bao đóng, và $[-1, 1]$ compact, nên đóng trong $\beta \mathbb{R}$. Vậy $\beta \mathbb{R} = \overline{N} \cup [-1, 1] \cup \overline{P}$. Ngoài ra $\overline{P} \cap \mathbb{R}$ là bao đóng của $P$ trong $\mathbb{R}$, tức là $P$, và tương tự $\overline{N} \cap \mathbb{R} = N$. Vậy $\mathbb{R}^*$ là hợp của $\overline{P} \setminus P = \overline{P} \cap \mathbb{R}^*$ và $\overline{N} \setminus N = \overline{N} \cap \mathbb{R}^*$. Hai tập này đóng trong $\mathbb{R}^*$, và chúng rời nhau theo @thm:stch-c-star, phần 4, vì $P$ và $N$ là hai tập đóng rời nhau của không gian chuẩn tắc $\mathbb{R}$. Vậy mỗi tập vừa mở vừa đóng trong $\mathbb{R}^*$.

Theo @cor:stch-closure-beta, $\overline{P}$ là một compact hóa Stone-Čech của $P$. Ánh xạ $t \mapsto t + 1$ là một phép đồng phôi từ $H$ lên $P$, nên, như trong lời giải câu hỏi thứ ba của phần tự kiểm tra ở Mục 3.6, $\overline{P}$ là một compact hóa Stone-Čech của $H$. Theo @thm:tych-stone-cech, có một phép đồng phôi từ $\beta H$ lên $\overline{P}$ ánh xạ $H$ lên $P$, nên nó ánh xạ $H^*$ lên $\overline{P} \setminus P$. Tương tự, với $t \mapsto -1 - t$, tập $\overline{N} \setminus N$ là một bản sao của $H^*$. Theo @prop:stch-half-line, cả hai tập đều liên thông và khác rỗng.

Một thành phần liên thông giao $\overline{P} \setminus P$ thì chứa tập liên thông này, và nằm trong tập đó, vì tập đó vừa mở vừa đóng trong $\mathbb{R}^*$. Điều tương tự đúng với $\overline{N} \setminus N$. Vậy hai tập này là các thành phần liên thông.
:::

::: solution exr:stch-connected
1. Nếu $X$ liên thông thì $\iota(X)$ liên thông, và bao đóng $\beta X$ của nó cũng vậy (@thm:tcon-closure). Ngược lại, cho $X = U \cup V$ với $U, V$ rời nhau, mở và khác rỗng. Hàm chỉ thị $\chi$ của $U$ liên tục, vì nghịch ảnh của mỗi tập là một trong các tập $\varnothing, U, V, X$. Mở rộng $\bar{\chi} \colon \beta X \to [0, 1]$ của nó liên tục và nhận giá trị trong $\{ 0, 1 \}$ trên tập trù mật $\iota(X)$, nên $\bar{\chi}(\beta X) \subseteq \overline{\{ 0, 1 \}} = \{ 0, 1 \}$. Cả hai giá trị đều được nhận. Vậy $\bar{\chi}^{-1}(0)$ và $\bar{\chi}^{-1}(1)$ rời nhau, đóng, khác rỗng và phủ $\beta X$, nên $\beta X$ không liên thông.
2. Tập $e(X)$ liên thông, và $K$ là bao đóng của nó.
3. Cho $X = (0, 1) \cup (1, 2)$ và $K = [0, 2]$ với phép bao hàm. Khi đó $K$ liên thông còn $X$ thì không. Hàm chỉ thị của $(0, 1)$ bị chặn và liên tục trên $X$, nhưng nó không có mở rộng liên tục lên $K$: tại $1$, nó sẽ phải nhận cả giá trị $1$ và giá trị $0$. Phần 1 cần mở rộng này, và mở rộng đó có trong $\beta X$ nhưng không có trong $K$.
:::

::: solution exr:stch-no-g-delta
Cho $p \in G$. Các tập $\hat{C} \cap \mathbb{N}^*$ tạo thành một cơ sở của $\mathbb{N}^*$, nên có các tập $C_n \in p$ với $\hat{C}_n \cap \mathbb{N}^* \subseteq U_n$. Đặt $A_n = C_1 \cap \dots \cap C_n$. Khi đó $A_n \in p$, $A_1 \supseteq A_2 \supseteq \cdots$, $\hat{A}_n \cap \mathbb{N}^* \subseteq U_n$, và mỗi $A_n$ vô hạn, vì $p$ tự do. Chọn $b_1 < b_2 < \cdots$ với $b_n \in A_n$, và đặt $B = \{ b_1, b_2, \dots \}$. Với $k \ge n$ ta có $b_k \in A_k \subseteq A_n$, nên $B \setminus A_n \subseteq \{ b_1, \dots, b_{n-1} \}$ hữu hạn.

Cho $q \in \hat{B} \cap \mathbb{N}^*$. Siêu lọc này tự do, nên nó chứa $B$ bớt đi một tập hữu hạn, và do đó $B \cap A_n \in q$ và $A_n \in q$. Vậy $\hat{B} \cap \mathbb{N}^* \subseteq \hat{A}_n \cap \mathbb{N}^* \subseteq U_n$ với mỗi $n$, và tập mở $\hat{B} \cap \mathbb{N}^*$ của $\mathbb{N}^*$ nằm trong $G$. Tách $B$ thành hai tập vô hạn rời nhau $B_1 = \{ b_2, b_4, \dots \}$ và $B_2 = \{ b_1, b_3, \dots \}$. Mỗi $B_i$ nằm trong một siêu lọc tự do $q_i$, như trong lời giải câu hỏi thứ nhất của phần tự kiểm tra ở Mục 3.6, và $q_1 \ne q_2$, vì $B_1 \cap B_2 = \varnothing$. Cả hai đều thuộc $\hat{B} \cap \mathbb{N}^*$.

Nếu $\{ p \}$ là một tập $G_\delta$ của $\mathbb{N}^*$ thì $G = \{ p \}$ sẽ chứa hai điểm. Nếu $\{ p \} = \bigcap_n V_n$ với $V_n$ mở trong $\beta \mathbb{N}$ thì $\{ p \} = \bigcap_n (V_n \cap \mathbb{N}^*)$ là một tập $G_\delta$ của $\mathbb{N}^*$. Cả hai điều đều sai.
:::

::: solution exr:stch-sine-fibres
Cố định $r$ và đặt $s = \arcsin r \in [-\frac{\pi}{2}, \frac{\pi}{2}]$. Đặt $t_k = s + 2 \pi (k + 1)$ với $k \in \mathbb{N}$. Khi đó $t_k \in H$, $\sin t_k = r$, và $T = \{ t_k \}$ đóng và rời rạc trong $H$, vì mỗi khoảng bị chặn chỉ chứa hữu hạn điểm $t_k$. Không gian $H$ là không gian mêtric, nên nó chuẩn tắc, và theo @cor:stch-closure-beta, $\overline{T}$ là một compact hóa Stone-Čech của $T$. Ánh xạ $k \mapsto t_k$ là một phép đồng phôi từ $\mathbb{N}$ lên $T$, nên $\overline{T}$ là một compact hóa Stone-Čech của $\mathbb{N}$. Theo @thm:tych-stone-cech, có một phép đồng phôi từ $\beta \mathbb{N}$ lên $\overline{T}$ ánh xạ $\mathbb{N}$ lên $T$ và $\mathbb{N}^*$ lên $\overline{T} \setminus T$. Vì $T$ đóng trong $H$ nên $\overline{T} \cap H = T$, và do đó $\overline{T} \setminus T = \overline{T} \cap H^*$ đóng trong $H^*$. Tập đóng $\bar{f}^{-1}(r)$ chứa $T$, nên nó chứa $\overline{T}$. Vậy $\overline{T} \setminus T$ là một bản sao đóng của $\mathbb{N}^*$ nằm trong $\bar{f}^{-1}(r) \cap H^*$.

Các thớ $\bar{f}^{-1}(r) \cap H^*$, $r \in [-1, 1]$, là $\mathfrak{c}$ tập đóng rời nhau có hợp là $H^*$. Mỗi thớ chứa một bản sao của $\mathbb{N}^*$, nên nó có ít nhất $2^{\mathfrak{c}}$ điểm (@thm:stch-beta-n-size), và nhiều nhất $\lvert H^* \rvert = 2^{\mathfrak{c}}$ điểm (@prop:stch-half-line).
:::

::: solution exr:stch-extend-lean
Bổ đề `stoneCechExtend_stoneCechUnit` nói rằng `stoneCechExtend hg (stoneCechUnit x) = g x`. Chúng tôi chưa chạy chứng minh này.

```lean
import Mathlib

example (M : ℝ) (a : ℕ → Set.Icc (-M) M) (n : ℕ) :
    stoneCechExtend (continuous_of_discreteTopology (f := a)) (stoneCechUnit n) = a n :=
  stoneCechExtend_stoneCechUnit _ n
```
:::
