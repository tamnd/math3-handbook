---
title: "Tích và ε-ánh xạ"
source: content/G27-dimension-and-continua/04-covering-dimension/07-covd-epsilon-maps.md
source_hash: "89113258"
translator: agent
reviewed_by: ""
---

Các vách ngăn chặn chiều của một tích các không gian compact, và do đó chặn chiều của khối lập phương. Sau đó ta thấy một compactum có chiều không quá $n$ chính là một không gian có các ánh xạ với thớ nhỏ vào các đa diện có chiều không quá $n$.

## Tích của các không gian compact

Tích của hai phủ có cấp $1$ có thể có cấp $3$ (@fig:covd-product). Đây là lý do vì sao chứng minh dưới đây làm việc với các vách ngăn chứ không với tích của các phủ.

::: figure fig:covd-product {fig=g27-covd-product width=0.9}
(a) Ba khoảng phủ $[0, 1]$ với cấp $1$. (b) Các tích của chúng phủ hình vuông bởi chín hộp. Điểm được đánh dấu nằm trong bốn hộp, nên phủ có cấp $3$, chứ không phải $1 + 1 = 2$.
:::

::: proposition prop:covd-product (Tích của các không gian compact) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ và $Y$ là các không gian Hausdorff compact với $\dim X \le n$ và $\dim Y \le m$, trong đó $n, m \ge 0$. Khi đó $\dim (X \times Y) \le n + m$. Đặc biệt, điều này đúng với các compactum.
:::

::: proof
Tích là compact (@thm:tcpt-finite-product) và Hausdorff, nên nó chuẩn tắc (@thm:sax-compact-normal), và $X$ và $Y$ cũng chuẩn tắc. Cho $k = n + m + 1$, và cho $(A_1, B_1), \dots, (A_k, B_k)$ là các cặp tập đóng rời nhau của $X \times Y$. Theo @thm:covd-partitions, chỉ cần tìm các vách ngăn $L_i$ giữa $A_i$ và $B_i$ có giao rỗng.

Cố định $i$ và một điểm $(x, y) \in A_i$. Tập mở $(X \times Y) \setminus B_i$ chứa $(x, y)$, nên nó chứa một hộp $G_0 \times H_0$ với $G_0 \ni x$ và $H_0 \ni y$ mở. Các không gian Hausdorff compact là chính quy, nên phần 1 của @prop:sax-regular-nbhd cho các tập mở $G' \ni x$ và $H' \ni y$ với $\overline{G'} \subseteq G_0$ và $\overline{H'} \subseteq H_0$. Tập $A_i$ compact (@thm:tcpt-closed-subset), nên hữu hạn hộp $G' \times H'$ phủ nó. Ta viết các hộp đó là $G'_{ij} \times H'_{ij}$ với $j = 1, \dots, k_i$, và viết $G_{ij} \times H_{ij}$ cho các hộp $G_0 \times H_0$ chứa bao đóng của chúng.

Áp dụng @lem:covd-boundaries trong $X$ cho họ hữu hạn các cặp $\overline{G'_{ij}} \subseteq G_{ij}$, lấy trên mọi $i$ và $j$. Bổ đề cho các tập mở $P_{ij}$ với $\overline{G'_{ij}} \subseteq P_{ij} \subseteq \overline{P_{ij}} \subseteq G_{ij}$, sao cho không có điểm nào của $X$ nằm trong nhiều hơn $n$ tập $\operatorname{Fr} P_{ij}$. Tương tự, $Y$ có các tập mở $Q_{ij}$ với $\overline{H'_{ij}} \subseteq Q_{ij} \subseteq \overline{Q_{ij}} \subseteq H_{ij}$, và không có điểm nào của $Y$ nằm trong nhiều hơn $m$ tập $\operatorname{Fr} Q_{ij}$. Đặt
$$ W_i = \bigcup_{j=1}^{k_i} P_{ij} \times Q_{ij}, \qquad L_i = \operatorname{Fr} W_i . $$
Tập $W_i$ mở và chứa $A_i$. Theo @prop:spq-product-closure, $\overline{W_i} = \bigcup_j \overline{P_{ij}} \times \overline{Q_{ij}}$, và tập này nằm trong $\bigcup_j G_{ij} \times H_{ij}$, nên nó không gặp $B_i$. Vậy $L_i$ là một vách ngăn giữa $A_i$ và $B_i$.

Bao đóng của một hợp hữu hạn là hợp của các bao đóng, nên $\operatorname{Fr} W_i \subseteq \bigcup_j \operatorname{Fr}(P_{ij} \times Q_{ij})$. Ngoài ra
$$ \operatorname{Fr}(P \times Q) = (\overline{P} \times \overline{Q}) \setminus (P \times Q) \subseteq (\operatorname{Fr} P \times Y) \cup (X \times \operatorname{Fr} Q) . $$
Giả sử $(x, y) \in L_1 \cap \dots \cap L_k$. Với mỗi $i$, chọn $j(i)$ với $(x, y) \in \operatorname{Fr}(P_{i j(i)} \times Q_{i j(i)})$. Cho $I_1$ là tập các $i$ có $x \in \operatorname{Fr} P_{i j(i)}$, và $I_2$ là tập các $i$ còn lại; với các $i$ này, $y \in \operatorname{Fr} Q_{i j(i)}$. Các tập $\operatorname{Fr} P_{i j(i)}$ với $i \in I_1$ có các chỉ số khác nhau và chứa $x$, nên $\lvert I_1 \rvert \le n$. Tương tự, $\lvert I_2 \rvert \le m$. Khi đó $k = \lvert I_1 \rvert + \lvert I_2 \rvert \le n + m$, điều này sai. Vậy $L_1 \cap \dots \cap L_k = \varnothing$.
:::

Chứng minh dùng tính compact hai lần: cho tính chuẩn tắc của $X \times Y$, và cho hữu hạn hộp phủ $A_i$. Nó không dùng mêtric. Engelking chứng minh định lý theo cùng cách [@engelking1978, Theorem 3.2.13].

::: corollary cor:covd-cube (Khối lập phương) {lean="none: Mathlib has no covering dimension; not yet tied"}
Với mỗi $m \ge 1$, ta có $\dim [0, 1]^m \le m$.
:::

::: proof
Quy nạp theo $m$. Với $m = 1$, đây là @ex:covd-interval. Nếu $\dim [0, 1]^{m-1} \le m - 1$ thì $[0, 1]^m = [0, 1]^{m-1} \times [0, 1]$ là một tích của các compactum, và @prop:covd-product cho $\dim [0, 1]^m \le (m - 1) + 1$.
:::

Chương về các không gian Euclid chứng minh đẳng thức $\dim [0, 1]^m = m$.

Khi không có tính compact, bất đẳng thức của @prop:covd-product có thể sai ngay cả khi tích chuẩn tắc. Engelking dẫn một ví dụ của Wage: một không gian chuẩn tắc $Z$ có bình phương chuẩn tắc, và với nó bất đẳng thức sai khi $X = Y = Z$. Sau đó ông phát biểu định lý về tích sau đây, kèm một nhận xét rằng các chứng minh như vậy là khó [@engelking1978, Section 3.2]. Cho $X$ và $Y$ là các không gian chuẩn tắc, không đồng thời rỗng. Khi đó $\dim (X \times Y) \le \dim X + \dim Y$ khi một trong các điều sau đúng:

1. $X \times Y$ chuẩn tắc và một trong hai nhân tử là compact;
2. $X \times Y$ chuẩn tắc, một trong hai nhân tử khả mêtric và nhân tử kia là paracompact đếm được.

Engelking ghi công định lý này cho Filippov, và phần 2 cũng được Pasynkov công bố. Ta không chứng minh nó.

## Đa diện

Một *đa diện có chiều không quá $n$* là không gian $\lvert K \rvert$ của một phức đơn hình hữu hạn $K$ mà mỗi đơn hình của nó có không quá $n + 1$ đỉnh (@def:pcpt-space). Với một phức hữu hạn, tôpô mêtric và tôpô yếu trùng nhau (@sec:pcpt-nerves). Vậy $\lvert K \rvert$ là một compactum, vì nó là một hợp hữu hạn của các đơn hình đóng, mỗi đơn hình đều compact.

::: lemma lem:covd-polyhedron (Đa diện) {lean="none: Mathlib has no covering dimension; not yet tied"}
Cho $K$ là một phức đơn hình hữu hạn mà mỗi đơn hình của nó có không quá $n + 1$ đỉnh, $n \ge 0$. Khi đó $\dim \lvert K \rvert \le n$.
:::

::: proof
Cho $\sigma = \{ v_0, \dots, v_p \}$ là một đơn hình, nên $p \le n$. Ánh xạ $t \mapsto (t_{v_1}, \dots, t_{v_p})$ là một song ánh liên tục từ đơn hình đóng $\lvert \sigma \rvert$ lên $D_p = \{ u \in [0, 1]^p : u_1 + \dots + u_p \le 1 \}$, vì $t_{v_0} = 1 - \sum_{l \ge 1} t_{v_l}$. Không gian $\lvert \sigma \rvert$ compact và $D_p$ Hausdorff, nên ánh xạ này là một phép đồng phôi (@thm:tcpt-homeomorphism). Tập $D_p$ đóng trong $[0, 1]^p$, nên $\dim \lvert \sigma \rvert \le p \le n$ theo @cor:covd-cube và @prop:covd-closed. Với $p = 0$, $\lvert \sigma \rvert$ là một điểm, có chiều $0$.

Mỗi $\lvert \sigma \rvert$ compact, nên nó đóng trong không gian mêtric $\lvert K \rvert$, và không gian này chuẩn tắc (@thm:sax-metric-normal). Không gian $\lvert K \rvert$ là hợp của hữu hạn tập $\lvert \sigma \rvert$, nên @thm:covd-countable-sum cho $\dim \lvert K \rvert \le n$.
:::

## ε-ánh xạ

::: definition def:covd-epsilon-map (ε-ánh xạ) {lean="none: Mathlib has no ε-map; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $(X, d)$ là một không gian mêtric, $Y$ là một không gian và $\varepsilon > 0$. Một ánh xạ liên tục $f \colon X \to Y$ là một **ε-ánh xạ** khi $\operatorname{diam} f^{-1}(y) < \varepsilon$ với mỗi $y \in Y$.
:::

Một ε-ánh xạ có thể dán các điểm lại với nhau, nhưng chỉ dán các điểm gần nhau hơn $\varepsilon$. Một phép đồng phôi lên ảnh của nó là một ε-ánh xạ với mỗi $\varepsilon > 0$.

::: example ex:covd-band (Một dải trên một đường răng cưa)
Cho $g \colon [0, 4] \to \mathbb{R}$ là đường răng cưa $g(s) = \min_{k \in \mathbb{Z}} \lvert s - 2k \rvert$, cho $w > 0$, và cho $X = \{ (s, u) : 0 \le s \le 4, \ \lvert u - g(s) \rvert \le w \}$, một dải quanh đồ thị $\Gamma$ của $g$. Ánh xạ $f(s, u) = (s, g(s))$ đưa $X$ lên $\Gamma$ (@fig:covd-epsilon-map), và các thớ của nó là các đoạn thẳng đứng có độ dài $2 w$. Vậy $f$ là một ε-ánh xạ với mỗi $\varepsilon > 2 w$. Đồ thị $\Gamma$ đồng phôi với $[0, 4]$, một đa diện có chiều $1$. Như vậy, một dải mỏng có các ε-ánh xạ vào một đa diện có chiều $1$ với mỗi $\varepsilon > 2 w$. Với $\varepsilon > 0$ đủ nhỏ, dải không có các ánh xạ như vậy. Dải có chiều $2$, như chương về các không gian Euclid chứng minh, nên theo @thm:covd-epsilon-maps, có một $\varepsilon > 0$ mà không có ánh xạ như vậy.
:::

::: figure fig:covd-epsilon-map {fig=g27-covd-epsilon-map width=0.9}
(a) Một dải $X$ có độ rộng $2 w$ quanh một đồ thị răng cưa $\Gamma$. (b) Phép chiếu thẳng đứng $f \colon X \to \Gamma$. Mỗi thớ là một đoạn thẳng đứng có độ dài $2 w$, nên $f$ là một ε-ánh xạ với $\varepsilon > 2 w$.
:::

::: theorem thm:covd-epsilon-maps (Định lý về ε-ánh xạ) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Cho $X$ là một compactum và $n \ge 0$. Khi đó $\dim X \le n$ khi và chỉ khi với mỗi $\varepsilon > 0$ có một ε-ánh xạ từ $X$ vào một đa diện có chiều không quá $n$.
:::

::: proof
Cho $\dim X \le n$ và $\varepsilon > 0$. Nếu $X = \varnothing$ thì ánh xạ rỗng vào một điểm là đủ. Trái lại, vì $X$ compact, có hữu hạn hình cầu $B(z, \varepsilon/3)$ phủ $X$. Cho $\mathcal{V} = (V_1, \dots, V_r)$ là một phủ mịn hơn mở hữu hạn có cấp không quá $n$, với các phần tử khác rỗng. Thần kinh $N(\mathcal{V})$ của nó hữu hạn, và một đơn hình $\sigma$ có $\bigcap_{s \in \sigma} V_s \ne \varnothing$, nên nó có không quá $n + 1$ đỉnh. Cho $(\varphi_s)$ là một phân hoạch đơn vị phụ thuộc $\mathcal{V}$ (@thm:ury-partition), và $\varphi \colon X \to \lvert N(\mathcal{V}) \rvert$ là ánh xạ chính tắc (@def:pcpt-canonical), liên tục theo phần 1 của @thm:pcpt-nerve-map. Cho $\varphi(x) = \varphi(x') = t$. Có một $t_s > 0$, vì các tọa độ có tổng bằng $1$. Theo phần 3 của @thm:pcpt-nerve-map, $x$ và $x'$ nằm trong $V_s$, và $V_s$ nằm trong một hình cầu bán kính $\varepsilon/3$, nên $d(x, x') < 2\varepsilon/3$. Do đó $\operatorname{diam} \varphi^{-1}(t) \le 2\varepsilon/3 < \varepsilon$.

Ngược lại, giả sử điều kiện đúng, và cho $(U_1, \dots, U_k)$ là một phủ mở hữu hạn của $X$. Một compactum thì compact dãy, nên phủ có một số Lebesgue $\lambda > 0$ (@thm:cpt-lebesgue-number): mỗi hình cầu $B(x, \lambda)$ nằm trong một $U_i$ nào đó. Cho $f \colon X \to P$ là một λ-ánh xạ vào một đa diện $P$ có chiều không quá $n$. Vì $X$ compact và $P$ Hausdorff, $f$ là một ánh xạ đóng (@thm:tcpt-homeomorphism). Vậy $Y = f(X)$ đóng trong $P$, và các tập $O_i = Y \setminus f(X \setminus U_i)$ mở trong $Y$.

Các tập $O_i$ phủ $Y$. Cho $y \in Y$ và $x \in f^{-1}(y)$. Thớ $f^{-1}(y)$ có đường kính nhỏ hơn $\lambda$, nên nó nằm trong $B(x, \lambda)$, và do đó nằm trong một $U_i$ nào đó. Khi đó $y \notin f(X \setminus U_i)$, nên $y \in O_i$. Ngoài ra $f^{-1}(O_i) \subseteq U_i$, vì một điểm $x \notin U_i$ có $f(x) \in f(X \setminus U_i)$.

Theo @lem:covd-polyhedron và @prop:covd-closed, $\dim Y \le n$. Vậy $(O_i)$ có một phủ mịn hơn mở hữu hạn $(W_1, \dots, W_r)$ trong $Y$ có cấp không quá $n$. Các tập $f^{-1}(W_j)$ mở, chúng phủ $X$, và mỗi tập nằm trong một $f^{-1}(O_i) \subseteq U_i$ nào đó. Nếu $x \in f^{-1}(W_j)$ với mỗi $j$ trong một tập $T$ thì $f(x) \in W_j$ với $j \in T$, nên $\lvert T \rvert \le n + 1$. Vậy $\dim X \le n$.
:::

::: remark rem:covd-epsilon-where (Các giả thiết được dùng ở đâu)
Mêtric cho các đường kính một ý nghĩa. Tính compact được dùng ba lần. Phủ con hữu hạn bởi các hình cầu làm cho thần kinh là một phức hữu hạn, và số Lebesgue biến các thớ nhỏ thành một phủ mịn hơn. Tính đóng của ánh xạ làm cho các tập $O_i$ mở. Với các không gian chuẩn tắc, Engelking chứng minh một dạng dùng các phủ thay cho $\varepsilon$ [@engelking1978, Theorem 3.2.11]. Dạng đó nói rằng $\dim X \le n$ khi và chỉ khi với mỗi phủ mở hữu hạn $\mathcal{U}$, có một ánh xạ $f$ vào một đa diện có chiều không quá $n$ với một tính chất: mỗi điểm của đa diện có một lân cận mà nghịch ảnh của nó nằm trong một phần tử của $\mathcal{U}$.
:::

::: check chk:covd-epsilon-maps
1. Một ánh xạ hằng từ $[0, 1]$ vào một điểm có phải là một ε-ánh xạ không? Với những $\varepsilon$ nào?
2. Vì sao nửa đầu của chứng minh của @thm:covd-epsilon-maps dùng các hình cầu bán kính $\varepsilon/3$ chứ không phải $\varepsilon$?
3. Trong @fig:covd-product, hãy nêu một điểm nằm trong bốn trong chín hộp.
:::
